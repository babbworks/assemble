import sys,pathlib,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"provider"))
from genero import *
SRC="sha256:"+"a"*64
RULES=[{"id":"r-claude","version":1,"match":{},"lane":"claude"},{"id":"r-gh","version":1,"match":{},"lane":"github"}]
class T(unittest.TestCase):
    def setUp(self):
        self.log=MemoryLog(); self.log.seed(SRC); self.gh=FakeGitHubAdapter()
        self.svc=Genero(self.log,RULES,{"github":self.gh})
        self.body={"principal":"morgen","request_key":"k1","source_digest":SRC,"lane":"claude","sensitivity":"internal"}
    def test_route_loop(self):
        r=self.svc.route(self.body); self.assertEqual(r["status"],"accepted")
        self.assertEqual(self.svc.route(self.body),r)
        rd=r["act_digest"]
        self.assertEqual(self.svc.submit_return({"principal":"claude","request_key":"r1","route_digest":rd})["status"],"accepted")
        self.assertEqual(self.svc.review({"principal":"morgen","request_key":"v1","route_digest":rd})["status"],"accepted")
        self.assertEqual(self.svc.join({"principal":"morgen","request_key":"j1","route_digest":rd})["status"],"accepted")
        self.assertEqual(self.svc.list_routes()[0]["state"],"joined")
    def test_negatives(self):
        self.assertEqual(self.svc.route({**self.body,"lane":"nobody"})["rule"],"undeclared-lane")
        self.assertEqual(self.svc.route({**self.body,"request_key":"k2","source_digest":"sha256:"+"b"*64})["rule"],"ghost-source")
        self.assertEqual(self.svc.route({**self.body,"request_key":"k3","lane":"github","sensitivity":"private"})["rule"],"sensitivity")
        self.assertEqual(self.svc.route({**self.body,"request_key":"k4","lane":"github","sensitivity":None})["rule"],"sensitivity")
        svc=Genero(self.log,[],{})
        self.assertEqual(svc.route(self.body)["rule"],"no-routing-rule")
        self.svc.route(self.body)
        self.assertEqual(self.svc.route({**self.body,"lane":"codex"})["rule"],"idempotency-conflict")
        self.assertEqual(self.svc.github_event({"principal":"morgen","request_key":"e1","route_digest":"sha256:"+"c"*64,"event":"pr_opened"})["rule"],"ghost-route")
    def test_github_dryrun_reconcile(self):
        r=self.svc.route({**self.body,"lane":"github","sensitivity":"public","title":"work"})
        self.assertEqual(r["external_id"],"issue-1")
        self.assertEqual(self.svc.route({**self.body,"lane":"github","sensitivity":"public","title":"work"}),r)
        self.assertEqual(len(self.gh.issues),1)
        rec=self.svc.reconcile({"request_key":"k1","lane":"github"})
        self.assertEqual(rec["external"]["external_id"],"issue-1")
    def test_adapter_failure_unknown(self):
        class Boom:
            def dispatch(self,b): raise OSError("down")
            def lookup(self,k): return None
        svc=Genero(self.log,RULES,{"github":Boom()})
        r=svc.route({**self.body,"lane":"github","sensitivity":"public"})
        self.assertEqual(r["status"],"unknown")
if __name__=="__main__": unittest.main()
