import pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"provider"))
from genero import Genero,MemoryLog,RecordedGitHubAdapter
from genero_routes import handle
RULES=[{"id":"r-claude","version":1,"match":{},"lane":"claude"},{"id":"r-gh","version":1,"match":{},"lane":"github"}]
class Rest(unittest.TestCase):
    def setUp(self):
        self.log=MemoryLog(); self.log.seed("sha256:src")
        self.gh=RecordedGitHubAdapter()
        self.svc=Genero(self.log,RULES,{"github":self.gh})
    def route(self,key="g1",lane="claude",sens="internal"):
        return handle({"path":"/api/genero/route","body":{"principal":"morgen","request_key":key,"source_digest":"sha256:src","lane":lane,"sensitivity":sens}},self.svc)
    def test_routes_accept_wrong_lane(self):
        r=self.route(); self.assertEqual(r["status"],"accepted",r)
        bad=handle({"path":"/api/genero/accept","body":{"principal":"codex","request_key":"a1","route_digest":r["act_digest"]}},self.svc)
        self.assertEqual(bad["rule"],"wrong-lane-acceptance")
        ok=handle({"path":"/api/genero/accept","body":{"principal":"claude","request_key":"a2","route_digest":r["act_digest"]}},self.svc)
        self.assertEqual(ok["status"],"accepted",ok)
        lst=handle({"path":"/api/genero/list","body":{}},self.svc)
        self.assertEqual(lst["routes"][0]["state"],"accepted-by-lane")
    def test_plan_unmapped_no_key(self):
        p=handle({"path":"/api/genero/route","body":{"plan":True,"principal":"morgen","request_key":"p1"}},self.svc)
        self.assertEqual(p["status"],"plan")
        self.assertEqual(handle({"path":"/api/genero/nope","body":{}},self.svc)["rule"],"unmapped-path")
        self.assertEqual(handle({"path":"/api/genero/route","body":{"principal":"morgen"}},self.svc)["rule"],"request-key-required")
    def test_github_recorded_qualification(self):
        r=self.route(key="g2",lane="github",sens="public")
        self.assertEqual(r["status"],"accepted",r); self.assertTrue(r["dry_run"])
        self.assertEqual(self.gh.calls[0][0],"create_issue_dry_run")
        bad=Genero(self.log,RULES,{"github":RecordedGitHubAdapter(recorded_create={"id":"x"})})
        r2=bad.route({"principal":"morgen","request_key":"g3","source_digest":"sha256:src","lane":"github","sensitivity":"public"})
        self.assertEqual(r2["status"],"unknown")
    def test_private_no_match(self):
        self.assertEqual(self.route(key="g4",lane="github",sens="private")["rule"],"sensitivity")
        svc=Genero(self.log,[],{})
        self.assertEqual(svc.route({"principal":"morgen","request_key":"g5","source_digest":"sha256:src","lane":"claude","sensitivity":"internal"})["rule"],"no-routing-rule")
if __name__=="__main__": unittest.main()
