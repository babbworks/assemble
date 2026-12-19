import os,pathlib,sys,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"provider"))
from genero import Genero,FakeGitHubAdapter
from writer_log import WriterLog,WriterRefused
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
    def test_partial_facet_receipt_real(self):
        src=self.note()
        submit=self.log._submit
        calls=[]
        def inject(env):
            key=env["request_key"]
            calls.append(key)
            if key.endswith(":facet:service"):
                raise WriterRefused({"status":"refused","code":"test-refusal","reason":"injected refusal"})
            if key.endswith(":facet:sensitivity"):
                raise OSError("injected transport uncertainty")
            return submit(env)
        self.log._submit=inject
        body={"principal":"morgen","request_key":"partial1","source_digest":src,"lane":"claude","sensitivity":"internal"}
        r=self.svc.route(body)
        self.assertEqual(r["status"],"partial",r)
        self.assertEqual({k:v["status"] for k,v in r["facets"].items()},
                         {"topic":"accepted","service":"refused","sensitivity":"unknown"})
        self.assertEqual(r["facets"]["service"]["code"],"test-refusal")
        self.assertTrue(self.log.has(r["act_digest"]))
        self.assertTrue(self.log.verify()["ok"])
        count=len(calls)
        self.assertEqual(self.svc.route(body),r)
        self.assertEqual(len(calls),count)

if __name__=="__main__": unittest.main()
