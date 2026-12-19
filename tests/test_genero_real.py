import os,pathlib,sys,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"provider"))
from genero import Genero,FakeGitHubAdapter
from writer_log import WriterLog
STREAM_REPO=os.environ.get("STREAM_REPO")
RULES=[{"id":"r-claude","version":1,"match":{},"lane":"claude"},{"id":"r-gh","version":1,"match":{},"lane":"github"}]
@unittest.skipUnless(STREAM_REPO,"STREAM_REPO not set: real-Writer proof skipped")
class Real(unittest.TestCase):
    def setUp(self):
        app=pathlib.Path(STREAM_REPO)/"kernel/v0.1c/app"; sys.path.insert(0,str(app))
        import writer_boundary,gen2_adapter,provision_service,logger_service
        self.logger=logger_service; self.tmp=tempfile.TemporaryDirectory()
        ws=pathlib.Path(self.tmp.name)
        self.writer=writer_boundary.Writer(ws/".writer",gen2_adapter.judge,canonicalize=gen2_adapter.canonical_act)
        self.assertEqual(provision_service.provision(self.writer)["status"],"accepted")
        self.log=WriterLog(self.writer); self.declare=self.log.ensure_kinds()
        self.svc=Genero(self.log,RULES,{"github":FakeGitHubAdapter()})
    def note(self):
        r=self.logger.capture(self.writer,board="babb-work",principal="morgen",text="route this",topic="genero",sensitivity="internal",request_key="note1")
        self.assertEqual(r["status"],"accepted",r); return r["capture"]["act_digest"]
    def test_loop_real(self):
        self.assertTrue({"route","external-event"}<=self.log.declared_kinds())
        src=self.note()
        r=self.svc.route({"principal":"morgen","request_key":"g1","source_digest":src,"lane":"claude","sensitivity":"internal"})
        self.assertEqual(r["status"],"accepted",r)
        rd=r["act_digest"]
        for fn,key in [(self.svc.submit_return,"gr1"),(self.svc.review,"gv1"),(self.svc.join,"gj1")]:
            self.assertEqual(fn({"principal":"morgen","request_key":key,"route_digest":rd})["status"],"accepted")
        self.assertEqual(self.svc.list_routes()[0]["state"],"joined")
        self.assertTrue(self.log.verify()["ok"])
        n=len(self.log.records())
        self.assertEqual(self.svc.route({"principal":"morgen","request_key":"g1","source_digest":src,"lane":"claude","sensitivity":"internal"}),r)
        self.assertEqual(len(self.log.records()),n)
    def test_private_external_refuses_real(self):
        src=self.note()
        r=self.svc.route({"principal":"morgen","request_key":"g2","source_digest":src,"lane":"github","sensitivity":"private"})
        self.assertEqual(r["rule"],"sensitivity")
    def test_accept_facets_real(self):
        src=self.note()
        r=self.svc.route({"principal":"morgen","request_key":"ga1","source_digest":src,"lane":"claude","sensitivity":"internal","topic":"genero"})
        self.assertEqual(r["status"],"accepted",r)
        self.assertEqual({k:v["status"] for k,v in r["facets"].items()},
                         {"topic":"accepted","service":"accepted","sensitivity":"accepted"},r["facets"])
        bad=self.svc.accept({"principal":"codex","request_key":"ga2","route_digest":r["act_digest"]})
        self.assertEqual(bad["rule"],"wrong-lane-acceptance")
        ok=self.svc.accept({"principal":"claude","request_key":"ga3","route_digest":r["act_digest"]})
        self.assertEqual(ok["status"],"accepted",ok)
        self.assertTrue(self.log.verify()["ok"])

    def test_qualification_real(self):
        # Sensitivity: note is labelled internal, unverified, so the
        # fold is private; claiming public cannot route external.
        src=self.note()
        gh=FakeGitHubAdapter(); svc=Genero(self.log,RULES,{"github":gh})
        r=svc.route({"principal":"morgen","request_key":"gq0","source_digest":src,"lane":"github","sensitivity":"public"})
        self.assertEqual(r["rule"],"sensitivity",r); self.assertEqual(gh.issues,{})
        # Join completeness all(claude,codex): early joins name missing.
        r=svc.route({"principal":"morgen","request_key":"gq1","source_digest":src,"lane":"claude","sensitivity":"internal","completeness":{"mode":"all","expect":["claude","codex"]}})
        self.assertEqual(r["status"],"accepted",r); rd=r["act_digest"]
        early=svc.join({"principal":"morgen","request_key":"gjq","route_digest":rd})
        self.assertEqual(early["rule"],"join-incomplete"); self.assertEqual(early["missing"],["claude","codex"])
        self.assertEqual(svc.submit_return({"principal":"claude","request_key":"grq1","route_digest":rd})["status"],"accepted")
        self.assertEqual(svc.join({"principal":"morgen","request_key":"gjq","route_digest":rd})["missing"],["codex"])
        self.assertEqual(svc.submit_return({"principal":"codex","request_key":"grq2","route_digest":rd})["status"],"accepted")
        joined=svc.join({"principal":"morgen","request_key":"gjq","route_digest":rd})
        self.assertEqual(joined["status"],"accepted",joined)
        late=svc.submit_return({"principal":"claude","request_key":"grq3","route_digest":rd})
        self.assertTrue(late["already_joined"]); self.assertEqual(late["join_digest"],joined["act_digest"])
        again=svc.join({"principal":"morgen","request_key":"gjq2","route_digest":rd})
        self.assertEqual(again["act_digest"],joined["act_digest"]); self.assertTrue(again["duplicate"])
        self.assertEqual(svc.list_routes()[-1]["state"],"joined")
        self.assertTrue(self.log.verify()["ok"])

if __name__=="__main__": unittest.main()
