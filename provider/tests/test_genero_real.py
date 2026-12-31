"""Genero, the router, against the real Stream Writer."""
import os
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
sys.path.append(str(HERE.parent.parent))
import support  # noqa: E402
import provider  # noqa: E402
from core.submit import canonical, tagged_digest  # noqa: E402
from device.sim import Device  # noqa: E402
from genero import core, service as genero_service  # noqa: E402
import service as dispatch  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")
READS = ("list", "reports", "get", "participants", "outbox")


class Outside:
    """A test adapter; can lose the reply after delivering."""

    def __init__(self):
        self.got, self.lose, self.slips = [], False, []

    def lookup(self, route):
        return route in self.got

    def send(self, route, slip):
        self.got.append(route)
        self.slips.append(slip)
        if self.lose:
            raise ConnectionError("reply lost")


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Router(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()
        cls.dir = tempfile.TemporaryDirectory()
        os.environ["ASSEMBLE_STATION_KEY"] = cls.dir.name + "/station.key"

    @classmethod
    def tearDownClass(cls):
        os.environ.pop("ASSEMBLE_STATION_KEY", None)
        cls.dir.cleanup()
        cls.w.stop()

    def setUp(self):
        self.board = "syn-" + tagged_digest(self.id().encode())[7:15]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0
        self.ada = self.thing("person", "Ada")
        self.cafe = self.thing("customer", "Demo Cafe")
        self.yard = self.thing("place", "Yard")
        self.tqt = self.thing("device", "tqt")
        self.device = Device(self.tqt, bytes([7]) * 32)
        self.pairing = self.ok(
            "records", "pair", thing=self.tqt, holder=self.ada,
            public_key=self.device.public_key,
            after_sync="keep")["act"]["act_digest"]

    def call(self, service, operation, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(self.board))
        if operation not in READS:
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
            body.setdefault("principal", "morgen")
            body.setdefault("declare_kinds", True)
        return provider.handle(
            {"path": f"/api/{service}/{operation}", "body": body},
            backend=self.w.call)

    def ok(self, service, operation, **body):
        r = self.call(service, operation, **body)
        self.assertIn(r["status"], ("accepted", "read"), r)
        return r

    def thing(self, kind, name):
        return self.ok("records", "create", kind=kind, name=name)["thing"]

    def include(self, thing, **more):
        return self.ok("genero", "include", thing=thing, **more)

    def job(self, text="Fix the gate", due="2026-12-31"):
        r = self.ok("jobs", "assign", instruction=text, assignee=self.ada,
                    customer=self.cafe, place=self.yard, due=due)
        return r["act"]["act_digest"]

    def routes(self):
        return self.ok("genero", "list")["routes"]

    def state_of(self, route):
        return {r["id"]: r["state"] for r in self.routes()}[route]

    def send(self):
        return self.ok("sync", "send", device=self.tqt, start="2026-12-31",
                       end="2027-01-06")

    # -- participants ---------------------------------------------------
    def test_only_named_and_included_things_take_part(self):
        job = self.job()
        r = self.call("genero", "route", kind="job", item=job, to=self.tqt)
        self.assertEqual(r["rule"], "genero.not-included", r)
        self.include(self.tqt)
        bot = self.thing("agent", "helper")
        r = self.call("genero", "include", thing=bot)
        self.assertEqual(r["rule"], "genero.inside", r)
        self.include(bot, inside=False)
        r = self.call("genero", "include", thing=self.cafe)
        self.assertEqual(r["rule"], "genero.kind", r)
        shown = {p["id"]: p for p in
                 self.ok("genero", "participants")["items"]}
        self.assertEqual(shown[bot]["code"], core.code_of(bot))
        self.assertTrue(shown[self.tqt]["included"])
        self.assertFalse(shown[self.ada]["included"])
        self.ok("genero", "exclude", thing=self.tqt)
        r = self.call("genero", "route", kind="job", item=job, to=self.tqt)
        self.assertEqual(r["rule"], "genero.not-included", r)

    def test_including_again_keeps_what_is_not_said(self):
        self.include(self.tqt, inside=False, detail="code", max_items=2)
        def settings():
            found, = [p for p in self.ok("genero", "participants")["items"]
                      if p["id"] == self.tqt]
            return (found["inside"], found["detail"], found["max_items"])
        self.include(self.tqt, max_bytes=500)
        self.assertEqual(settings(), (False, "code", 2))
        self.include(self.tqt, inside=True, detail="full", max_items=None)
        self.assertEqual(settings(), (True, "full", None))

    # -- rules and routing ----------------------------------------------
    def test_a_rule_sends_the_assignees_job_to_their_device_once(self):
        self.include(self.tqt)
        job = self.job()
        r = self.ok("genero", "run")
        self.assertEqual([u["item"] for u in r["unrouted"]], [job], r)
        rules = self.ok("genero", "rules", rules=[
            {"when": {"kind": "job"}, "to": "assignee"}])
        r = self.ok("genero", "run")
        self.assertEqual(len(r["routes"]), 1, r)
        again = self.ok("genero", "run")
        self.assertEqual(again["routes"], [], again)
        route, = self.routes()
        self.assertEqual((route["to"], route["for"], route["state"],
                          route["rules"]),
                         (self.tqt, self.ada, "routed",
                          rules["act"]["act_digest"]))

    def test_a_rule_can_match_a_profile_type(self):
        bo = self.thing("person", "Bo")
        self.include(bo)
        group = self.thing("profile", "Regular customers")
        self.ok("records", "include", profile=group, thing=self.cafe)
        job = self.job()
        self.ok("genero", "rules",
                rules=[{"when": {"kind": "job", "profile": group}, "to": bo}])
        route, = self.ok("genero", "run")["routes"]
        self.assertEqual([(r["item"], r["to"]) for r in self.routes()],
                         [(job, bo)])

    def test_rules_can_be_cleared(self):
        self.ok("genero", "rules",
                rules=[{"when": {"kind": "job"}, "to": "assignee"}])
        self.ok("genero", "rules", rules=[])
        self.assertEqual(self.ok("genero", "list")["rules"], [])
        r = self.call("genero", "rules")
        self.assertEqual(r["rule"], "genero.rules", r)

    def test_private_never_leaves_and_the_adapter_is_not_touched(self):
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False)
        job = self.job()
        r = self.call("genero", "route", kind="job", item=job, to=partner)
        self.assertEqual(r["rule"], "genero.private", r)
        self.assertEqual(self.routes(), [])
        self.ok("genero", "route", kind="job", item=job, to=partner,
                public=True)

    def test_a_lost_reply_is_unknown_then_found_not_sent_twice(self):
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False)
        route = self.ok("genero", "route", kind="note", text="Demo note",
                        to=partner, public=True)["routes"][0]
        adapter = Outside()
        adapter.lose = True
        genero_service.ADAPTERS["outside"] = adapter
        self.addCleanup(genero_service.ADAPTERS.pop, "outside")
        r = self.call("genero", "deliver", to=partner)
        self.assertEqual(r["status"], "unknown", r)
        self.assertEqual(self.state_of(route), "unknown")
        adapter.lose = False
        self.ok("genero", "deliver", to=partner)
        self.assertEqual(adapter.got, [route])
        self.assertEqual(self.state_of(route), "sent")

    def test_a_batch_tracks_each_member(self):
        second = self.thing("device", "second")
        group = self.thing("profile", "Field kit")
        for device in (self.tqt, second):
            self.ok("records", "include", profile=group, thing=device)
            self.include(device, inside=True)
        r = self.ok("genero", "route", kind="note", text="Meet at seven",
                    to=group)
        self.assertEqual(len(r["routes"]), 2, r)
        self.assertEqual({x["to"] for x in self.routes()},
                         {self.tqt, second})

    # -- what must be held back -----------------------------------------
    def capture(self, sensitivity, key):
        r = self.w.call("/api/logger/capture", {
            "board": self.board, "principal": "morgen",
            "text": "Draft " + sensitivity, "topic": "stream",
            "sensitivity": sensitivity, "request_key": key})
        return r["capture"]["act_digest"]

    def adapter(self):
        adapter = Outside()
        genero_service.ADAPTERS["outside"] = adapter
        self.addCleanup(genero_service.ADAPTERS.pop, "outside")
        return adapter

    def classify(self, target, value, by="morgen", key="f1"):
        """Append a sensitivity assertion, as a later capture or agent does."""
        env = {"request_key": key, "board": self.board, "principal": by,
               "recorder": by, "operator_stance": "operator",
               "scope_pin": {"board": self.board, "service": "dispatch"},
               "bridge": {"id": dispatch.FACET_BRIDGE}, "facets": {},
               "act": dispatch.facet_act(self.board, by, target,
                                         "sensitivity", value)}
        r = self.w.call("/api/writer/submit",
                        {"board": self.board, "envelope": env})
        self.assertEqual(r["status"], "accepted", r)

    def test_raising_a_classification_later_holds_it_in(self):
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False)
        adapter = self.adapter()
        task = self.capture("public", "c1")
        self.ok("genero", "route", kind="task", item=task, to=partner,
                public=True)
        self.classify(task, "private")
        self.ok("genero", "deliver", to=partner)
        self.assertEqual(adapter.got, [])
        self.assertEqual(self.routes()[0]["held"], "not public")

    def test_only_the_owners_word_opens_a_record(self):
        self.board += "-m"
        self.assertEqual(self.w.call("/api/writer/provision", {
            "board": self.board, "owner": "morgen",
            "members": ["claude"]})["status"], "accepted")
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False)
        record = self.thing("place", "Store")
        record = [r["act_digest"] for r in self.w.log(self.board)][-1]
        self.classify(record, "public", by="claude", key="f2")
        r = self.call("genero", "route", kind="task", item=record,
                      to=partner, public=True)
        self.assertEqual(r.get("rule"), "genero.private", r)
        self.classify(record, "public", key="f3")
        self.ok("genero", "route", kind="task", item=record, to=partner,
                public=True)

    def test_a_route_made_before_pairing_binds_to_the_first_holder(self):
        self.ok("records", "unpair", pairing=self.pairing)
        self.include(self.tqt, inside=True)
        self.ok("genero", "route", kind="note", text="Loaded early",
                to=self.tqt)
        def pair(holder, byte):
            return self.ok(
                "records", "pair", thing=self.tqt, holder=holder,
                public_key=Device(self.tqt, bytes([byte]) * 32).public_key,
                after_sync="keep")["act"]["act_digest"]
        first = pair(self.ada, 9)
        self.assertEqual(len(self.send()["payload"]["slips"]), 1)
        self.ok("records", "unpair", pairing=first)
        pair(self.thing("person", "Bo"), 10)
        self.assertEqual(self.send()["payload"]["slips"], [])

    def test_a_device_that_changes_hands_gets_nothing_meant_for_another(self):
        self.include(self.tqt)
        for_ada = self.ok("genero", "route", kind="note", text="For Ada",
                          to=self.ada)["routes"][0]
        to_tqt = self.ok("genero", "route", kind="note", text="Hers too",
                         to=self.tqt)["routes"][0]
        self.ok("records", "unpair", pairing=self.pairing)
        bo = self.thing("person", "Bo")
        self.ok("records", "pair", thing=self.tqt, holder=bo,
                public_key=Device(self.tqt, bytes([8]) * 32).public_key,
                after_sync="keep")
        out = self.send()["payload"]
        self.assertEqual(out["slips"], [], out)
        self.assertEqual({r["id"]: bool(r["held"]) for r in self.routes()},
                         {for_ada: True, to_tqt: True})
        r = self.call("genero", "ack", route=for_ada, state="received", by=bo)
        self.assertEqual(r["rule"], "genero.held", r)

    def test_marked_outside_later_holds_what_was_private(self):
        self.include(self.tqt)
        self.ok("genero", "route", kind="note", text="Private", to=self.tqt)
        self.include(self.tqt, inside=False)
        self.assertEqual(self.send()["payload"]["slips"], [])

    def test_outside_slips_keep_the_participants_detail(self):
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False, detail="code")
        adapter = self.adapter()
        self.ok("genero", "route", kind="note", text="Secret words",
                to=partner, public=True)
        self.ok("genero", "deliver", to=partner)
        self.assertNotIn("Secret words", str(adapter.slips))

    def test_a_recorded_classification_beats_the_callers_word(self):
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False)
        inside = self.capture("internal", "c1")
        r = self.call("genero", "route", kind="task", item=inside,
                      to=partner, public=True)
        self.assertEqual(r["rule"], "genero.private", r)
        self.ok("genero", "route", kind="task",
                item=self.capture("public", "c2"), to=partner, public=True)

    # -- every record a slip reads is checked ---------------------------
    def born(self, kind, name, count):
        """A thing whose id is its birth record's, not its log record's."""
        birth = {"form": "bonjour-birth/1", "kind": kind, "name": name,
                 "device": "d-0123456789abcdef", "count": count, "at": 1}
        r = self.ok("records", "create", kind=kind, name=name, origin=birth)
        return r["thing"], r["act"]["act_digest"]

    def outside_partner(self):
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False)
        return partner, self.adapter()

    def test_a_things_classification_is_found_from_its_id(self):
        partner, _ = self.outside_partner()
        group, record = self.born("profile", "Regulars", 1)
        self.classify(record, "private")
        r = self.call("genero", "route", kind="list", item=group,
                      to=partner, public=True)
        self.assertEqual(r.get("rule"), "genero.private", r)

    def test_private_names_stay_out_of_an_outside_slip(self):
        partner, adapter = self.outside_partner()
        secret, record = self.born("customer", "Quiet Holdings", 2)
        self.classify(record, "private")
        group = self.thing("profile", "Regulars")
        for member in (self.cafe, secret):
            self.ok("records", "include", profile=group, thing=member)
        job = self.ok("jobs", "assign", instruction="Deliver", assignee=self.ada,
                      customer=secret, place=self.yard,
                      due="2026-12-31")["act"]["act_digest"]
        for n, (kind, item) in enumerate((("job", job), ("list", group))):
            self.ok("genero", "route", kind=kind, item=item, to=partner,
                    public=True)
        self.ok("genero", "deliver", to=partner)
        self.assertNotIn("Quiet Holdings", str(adapter.slips))
        self.assertIn("Demo Cafe", str(adapter.slips))
        self.assertIn("Yard", str(adapter.slips))

    def test_a_private_rename_is_not_told_outside(self):
        partner, adapter = self.outside_partner()
        renamed = self.ok("records", "rename", thing=self.cafe,
                          name="Quiet Holdings")["act"]["act_digest"]
        self.classify(renamed, "private")
        job = self.job()
        # saying the same name again, unmarked, must not open it
        self.ok("records", "rename", thing=self.cafe, name="Quiet Holdings")
        self.ok("genero", "route", kind="job", item=job, to=partner,
                public=True)
        self.ok("genero", "deliver", to=partner)
        self.assertNotIn("Quiet Holdings", str(adapter.slips))
        self.assertIn("Yard", str(adapter.slips))

    def test_a_folder_is_a_real_outside_connection(self):
        out = tempfile.TemporaryDirectory()
        self.addCleanup(out.cleanup)
        os.environ["ASSEMBLE_OUTSIDE_DIR"] = out.name
        self.addCleanup(os.environ.pop, "ASSEMBLE_OUTSIDE_DIR")
        partner = self.thing("outside", "Partner")
        self.include(partner, inside=False)
        route = self.ok("genero", "route", kind="note", text="Demo note",
                        to=partner, public=True)["routes"][0]
        self.ok("genero", "deliver", to=partner)
        dropped, = pathlib.Path(out.name).rglob("*.json")
        self.assertEqual(dropped.parent.name, core.code_of(partner))
        self.assertIn("Demo note", dropped.read_text())
        self.assertEqual(dropped.stat().st_mode & 0o077, 0)
        self.assertEqual(self.state_of(route), "sent")

    def test_tracking_follows_a_routed_item(self):
        self.include(self.tqt)
        job = self.job()
        route = self.ok("genero", "route", kind="job", item=job,
                        to=self.tqt)["routes"][0]
        self.send()
        def tracked():
            r = self.w.viewer_envelope(self.board)
            out = provider.handle({"path": "/api/tracking/list", "body": {
                "board": self.board, "viewer_envelope": r}},
                backend=self.w.call)
            found, = [i for i in out["items"] if i["subject_digest"] == job]
            return found["state"]
        self.assertEqual(tracked(), "sent")
        self.ok("genero", "ack", route=route, state="accepted", by=self.tqt)
        self.assertEqual(tracked(), "accepted")

    def test_tracking_is_not_moved_or_broken_by_stray_records(self):
        self.board += "-s"
        self.assertEqual(self.w.call("/api/writer/provision", {
            "board": self.board, "owner": "morgen",
            "members": ["claude"]})["status"], "accepted")
        ada = self.thing("person", "Ada")
        self.include(ada)
        route = self.ok("genero", "route", kind="note", text="Demo",
                        to=ada)["routes"][0]

        def stray(step, record, by, key, bucket=None):
            env = {"request_key": key, "board": self.board, "principal": by,
                   "recorder": by, "operator_stance": "operator",
                   "scope_pin": {"board": self.board, "service": "dispatch"},
                   "bridge": {"id": f"bridge/genero-{step}/1"}, "facets": {},
                   "act": {"kind": "act", "c": 74, "phase": "instant",
                           "stratum": "reported", "s": by, "o": self.board,
                           "k": "genero", "src": "dispatch",
                           "m": {"type": "text", "value": "x"},
                           "data": {"kernel": {} if record is None
                                    else {"genero": record},
                                    "bridge": bucket or {},
                                    "provenance": {}}}}
            r = self.w.call("/api/writer/submit",
                            {"board": self.board, "envelope": env})
            self.assertEqual(r["status"], "accepted", r)

        stray("ack", {"route": route, "state": "accepted"}, "claude", "s1")
        stray("ack", {"route": {"not": "a digest"}}, "morgen", "s2")
        stray("route", {"item": ["no"]}, "morgen", "s3")
        stray("ack", {"route": route, "state": "accepted"}, "morgen", "s4")
        # the older record shape, forged by a member or malformed
        for key, by, subject in (("s5", "claude", route),
                                 ("s6", "morgen", ["not", "a digest"])):
            stray("route", None, by, key, {"genero": {
                "op": "genero.route", "subject_digest": subject,
                "lane": "forged"}})
        out = provider.handle({"path": "/api/tracking/list", "body": {
            "board": self.board,
            "viewer_envelope": self.w.viewer_envelope(self.board)}},
            backend=self.w.call)
        self.assertEqual(out["status"], "accepted", out)
        found, = [i for i in out["items"] if i["subject_digest"] == route]
        # the member's word and an answer to nothing sent change nothing
        self.assertEqual(found["state"], "routed", found)
        self.assertNotIn("lane", found)

    # -- delivery and answers -------------------------------------------
    def test_a_job_goes_in_the_next_send_and_the_device_answers(self):
        self.include(self.tqt)
        job = self.job()
        self.ok("genero", "rules",
                rules=[{"when": {"kind": "job"}, "to": "assignee"}])
        route, = self.ok("genero", "run")["routes"]
        out = self.send()
        self.assertEqual([s["route"] for s in out["payload"]["slips"]],
                         [route])
        self.assertEqual([j["id"] for j in out["payload"]["jobs"]], [job])
        self.assertEqual(self.state_of(route), "sent")
        self.assertEqual(out["payload"]["me"],
                         {"code": core.code_of(self.tqt), "name": "tqt"})
        self.assertEqual(out["payload"]["slips"][0]["sender"], "morgen")
        self.device.genero_ack(route, "received")
        self.device.genero_ack(route, "accepted")
        r = self.call("sync", "receive", device=self.tqt,
                      records=self.device.outbox())
        self.assertEqual(r["status"], "accepted", r)
        row, = self.routes()
        self.assertEqual((row["state"], row["proven"]), ("accepted", True))
        sent = self.device.outbox()[-1]["origin"]
        self.assertEqual((sent["form"], row["answered"]),
                         ("genero-ack/1", sent["time"]))

    def test_without_rules_sync_sends_as_before(self):
        job = self.job()
        out = self.send()["payload"]
        self.assertEqual([j["id"] for j in out["jobs"]], [job])
        self.assertNotIn("slips", out)

    def test_detail_and_capacity_are_the_stations_choice(self):
        self.include(self.tqt, detail="code", max_items=1)
        self.job("Second", due="2027-01-02")
        self.job("First", due="2026-12-31")
        self.ok("genero", "rules",
                rules=[{"when": {"kind": "job"}, "to": "assignee"}])
        self.ok("genero", "run")
        out = self.send()["payload"]
        self.assertEqual(len(out["slips"]), 1, out)
        self.assertEqual(out["slips"][0]["due"], "2026-12-31")
        self.assertEqual(out["held"], 1)
        self.assertNotIn("First", str(out))
        self.assertNotIn("Demo Cafe", str(out))

    def test_only_the_destination_answers(self):
        self.include(self.tqt)
        route = self.ok("genero", "route", kind="note", text="Call in",
                        to=self.tqt)["routes"][0]
        stranger = self.thing("person", "Bo")
        r = self.call("genero", "ack", route=route, state="received",
                      by=stranger)
        self.assertEqual(r["rule"], "genero.not-yours", r)
        self.ok("genero", "ack", route=route, state="received", by=self.tqt)
        r = self.call("genero", "ack", route=route, state="received",
                      by=self.tqt)
        self.assertEqual(r["rule"], "genero.state", r)
        self.ok("genero", "ack", route=route, state="accepted", by=self.ada)
        self.assertFalse(self.routes()[0]["proven"])

    def test_a_person_without_a_device_is_passed_on_by_hand(self):
        bo = self.thing("person", "Bo")
        self.include(bo)
        route = self.ok("genero", "route", kind="note", text="Ring the yard",
                        to=bo)["routes"][0]
        r = self.call("genero", "deliver", to=bo)
        self.assertEqual(r["rule"], "genero.by-hand", r)
        self.ok("genero", "deliver", to=bo, by_hand=True)
        self.assertEqual(self.state_of(route), "sent")

    def test_a_withdrawn_route_is_told_to_the_device(self):
        self.include(self.tqt)
        route = self.ok("genero", "route", kind="note", text="Old",
                        to=self.tqt)["routes"][0]
        self.send()
        self.ok("genero", "withdraw", route=route, reason="cancelled")
        out = self.send()["payload"]
        self.assertEqual((out["slips"], out["withdrawn"]), ([], [route]))

    def test_an_agent_task_goes_through_dispatch(self):
        claude = self.thing("agent", "claude")
        self.include(claude, inside=True)
        capture = self.w.call("/api/logger/capture", {
            "board": self.board, "principal": "morgen",
            "text": "Draft the digest", "topic": "stream",
            "sensitivity": "internal",
            "request_key": "cap1"})
        self.assertIn("capture", capture, capture)
        capture = capture["capture"]["act_digest"]
        route = self.ok("genero", "route", kind="task", item=capture,
                        to=claude)["routes"][0]
        self.ok("genero", "deliver", to=claude)
        self.assertEqual(self.state_of(route), "sent")
        self.assertIn(capture, str(self.ok("dispatch", "list")))


if __name__ == "__main__":
    unittest.main()
