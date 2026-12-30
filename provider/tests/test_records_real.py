"""Records service against the real Stream Writer."""
import hashlib
import json
import os
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import support  # noqa: E402
from provider import handle  # noqa: E402
sys.path.append(str(HERE.parent.parent))
from core import identity  # noqa: E402
from records.service import Records as Service  # noqa: E402

ROOT = os.environ.get("STREAM_REPO")


@unittest.skipUnless(ROOT, "needs STREAM_REPO")
class Records(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = support.RealWriter(pathlib.Path(ROOT)).start()

    @classmethod
    def tearDownClass(cls):
        cls.w.stop()

    def setUp(self):
        self.board = "rec-" + hashlib.sha256(self.id().encode()).hexdigest()[:8]
        r = self.w.call("/api/writer/provision",
                        {"board": self.board, "owner": "morgen"})
        self.assertEqual(r["status"], "accepted", r)
        self.n = 0

    def req(self, operation, **body):
        body.setdefault("board", self.board)
        body.setdefault("viewer_envelope",
                        self.w.viewer_envelope(body["board"]))
        if operation not in ("list", "get"):
            self.n += 1
            body.setdefault("request_key", f"k{self.n}")
            body.setdefault("principal", "morgen")
            body.setdefault("declare_kinds", True)
        return handle({"path": "/api/records/" + operation, "body": body},
                      backend=self.w.call)

    def create(self, name, kind="customer", **kw):
        r = self.req("create", kind=kind, name=name, **kw)
        self.assertEqual(r["status"], "accepted", r)
        return r["thing"]

    def things(self, **kw):
        kw.setdefault("board", self.board)
        r = self.req("list", **kw)
        self.assertEqual(r["status"], "read", r)
        return {t["id"]: t for t in r["items"]}

    def test_a_created_thing_is_listed_under_the_id_of_its_record(self):
        r = self.req("create", kind="customer", name="Orchard Cafe")
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(r["thing"], r["act"]["act_digest"])
        item = self.things()[r["thing"]]
        self.assertEqual((item["kind"], item["name"], item["aliases"]),
                         ("customer", "Orchard Cafe", []))

    def test_the_same_name_twice_gives_two_ids(self):
        self.assertNotEqual(self.create("Ada"), self.create("Ada"))
        self.assertEqual(len(self.things()), 2)

    def test_a_retry_writes_nothing_and_answers_the_same_id(self):
        a = self.create("Ada", request_key="once")
        n = len(self.w.log(self.board))
        self.assertEqual(self.create("Ada", request_key="once"), a)
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_renaming_and_aliases_keep_the_id(self):
        a = self.create("Orchard")
        self.assertEqual(self.req("rename", thing=a,
                                  name="Orchard Cafe")["status"], "accepted")
        self.req("alias", thing=a, name="the cafe")
        item = self.things()[a]
        self.assertEqual((item["name"], item["aliases"]),
                         ("Orchard Cafe", ["the cafe"]))

    def test_same_as_joins_two_and_can_be_withdrawn(self):
        a, b = self.create("Orchard Cafe"), self.create("Orchard Caffe")
        joined = self.req("same", thing=b, into=a)
        self.assertEqual(joined["status"], "accepted", joined)
        items = self.things()
        self.assertEqual(list(items), [a])
        self.assertEqual(items[a]["aliases"], ["Orchard Caffe"])
        self.assertEqual(items[a]["merged"], [b])
        # the old id still answers
        self.assertEqual(self.req("get", thing=b)["item"]["id"], a)
        r = self.req("unsame", same=joined["act"]["act_digest"])
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(sorted(self.things()), sorted([a, b]))

    def test_a_loop_of_same_as_is_refused(self):
        a, b = self.create("One"), self.create("Two")
        self.req("same", thing=b, into=a)
        r = self.req("same", thing=a, into=b)
        self.assertEqual((r["status"], r["rule"]),
                         ("refused", "records.same-loop"), r)

    def test_a_device_record_fixes_the_id_before_the_station_sees_it(self):
        origin = {"device": "tqt-1", "counter": 7, "kind": "place",
                  "name": "New place"}
        want = "sha256:" + hashlib.sha256(json.dumps(
            origin, sort_keys=True, separators=(",", ":"),
            ensure_ascii=False).encode()).hexdigest()
        self.assertEqual(self.create("New place", kind="place",
                                     origin=origin), want)
        again = self.req("create", kind="place", name="New place",
                         origin=origin, request_key="second-delivery")
        self.assertEqual((again["status"], again["rule"]),
                         ("refused", "records.already-recorded"), again)

    def test_refusals(self):
        a = self.create("Ada")
        for body, rule in (
                (dict(operation="create", kind="starship", name="x"),
                 "records.kind-unknown"),
                (dict(operation="create", kind="customer", name="  "),
                 "records.name"),
                (dict(operation="rename", thing="sha256:" + "0" * 64,
                      name="x"), "records.thing-unknown"),
                (dict(operation="rename", thing=a, name="x",
                      principal="mallory"), "records.not-owner")):
            n = len(self.w.log(self.board))
            r = self.req(body.pop("operation"), **body)
            self.assertEqual((r["status"], r.get("rule")), ("refused", rule), r)
            self.assertEqual(len(self.w.log(self.board)), n)

    def test_a_name_holding_a_line_separator_reads_back(self):
        import tempfile, shutil
        where = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, where, True)
        os.environ["ASSEMBLE_VIEW_DIR"] = where
        self.addCleanup(os.environ.pop, "ASSEMBLE_VIEW_DIR", None)
        a = self.create("North\u2028Yard", kind="place")
        for _ in range(2):
            self.assertEqual(self.things()[a]["name"], "North\u2028Yard")
        self.create("After")
        self.assertEqual(len(self.things()), 2)

    def paired(self, secret=bytes([3]) * 32):
        device = self.create("tqt", kind="device")
        person = self.create("Ada", kind="person")
        r = self.req("pair", thing=device, holder=person,
                     public_key=identity.public_key_hex(secret))
        self.assertEqual(r["status"], "accepted", r)
        return device, person, r["act"]["act_digest"], secret

    def device_create(self, device, secret, counter, name, **kw):
        origin = {"device": device, "counter": counter, "kind": "place",
                  "name": name}
        return self.req("create", kind="place", name=name, origin=origin,
                        signature=identity.sign_record(secret, origin), **kw)

    def test_a_signed_device_record_is_proven_to_its_holder(self):
        device, person, pairing, secret = self.paired()
        r = self.device_create(device, secret, 1, "Yard")
        self.assertEqual(r["status"], "accepted", r)
        item = self.req("get", thing=r["thing"])["item"]
        self.assertEqual((item["signed_by"], item["holder"], item["proven"]),
                         (pairing, person, True))

    def test_an_unsigned_record_is_kept_but_not_proven(self):
        a = self.create("Yard", kind="place")
        item = self.req("get", thing=a)["item"]
        self.assertEqual((item["signed_by"], item["proven"]), (None, False))

    def test_a_wrong_or_revoked_signature_writes_nothing(self):
        device, _person, pairing, secret = self.paired()
        n = len(self.w.log(self.board))
        r = self.device_create(device, bytes([4]) * 32, 1, "Yard")
        self.assertEqual(r.get("rule"), "records.signature", r)
        self.assertEqual(len(self.w.log(self.board)), n)
        self.assertEqual(self.req("unpair", pairing=pairing,
                                  last_counter=1)["status"], "accepted")
        # work done before the revocation still counts, later work does not
        self.assertEqual(self.device_create(device, secret, 1,
                                            "Old")["status"], "accepted")
        self.assertEqual(self.device_create(device, secret, 2,
                                            "New").get("rule"),
                         "records.signature")

    def test_a_signed_record_cannot_carry_a_different_name_or_kind(self):
        device, _person, _pairing, secret = self.paired()
        origin = {"device": device, "counter": 1, "kind": "place",
                  "name": "Yard"}
        signature = identity.sign_record(secret, origin)
        n = len(self.w.log(self.board))
        for kind, name in (("place", "Somewhere else"), ("customer", "Yard")):
            r = self.req("create", kind=kind, name=name, origin=origin,
                         signature=signature)
            self.assertEqual(r.get("rule"), "records.origin-mismatch", r)
        self.assertEqual(len(self.w.log(self.board)), n)

    def test_a_counter_cannot_be_used_twice(self):
        device, _person, pairing, secret = self.paired()
        self.assertEqual(self.device_create(device, secret, 1,
                                            "Yard")["status"], "accepted")
        self.req("unpair", pairing=pairing, last_counter=5)
        r = self.device_create(device, secret, 1, "Forged later")
        self.assertEqual(r.get("rule"), "records.counter-used", r)

    def test_unpair_without_a_counter_accepts_nothing_more(self):
        device, _person, pairing, secret = self.paired()
        self.assertEqual(self.req("unpair",
                                  pairing=pairing)["status"], "accepted")
        r = self.device_create(device, secret, 0, "Yard")
        self.assertEqual(r.get("rule"), "records.signature", r)

    def test_a_false_signature_written_straight_to_the_log_is_not_believed(self):
        device, _person, _pairing, _secret = self.paired()
        origin = {"device": device, "counter": 1, "kind": "place",
                  "name": "Fake"}
        env = Service(None).envelope(
            "records.create", "create",
            {"principal": "morgen", "board": self.board}, "raw", "Fake", [],
            {"kind": "place", "origin": origin, "signature": "ab" * 64})
        self.assertEqual(self.w.call("/api/writer/submit",
                                     {"envelope": env})["status"], "accepted")
        item = [t for t in self.things().values() if t["name"] == "Fake"][0]
        self.assertEqual((item["signed_by"], item["holder"], item["proven"]),
                         (None, None, False))

    def raw(self, action, data, text="x"):
        """An act written straight to the log, past the service's checks."""
        self.n += 1
        env = Service(None).envelope(
            f"records.{action}", action,
            {"principal": "morgen", "board": self.board}, f"raw{self.n}",
            text, [], data)
        r = self.w.call("/api/writer/submit", {"envelope": env})
        self.assertEqual(r["status"], "accepted", r)

    def test_a_key_is_paired_once_and_revocation_is_final(self):
        device, person, pairing, secret = self.paired()
        public = identity.public_key_hex(secret)
        again = dict(thing=device, holder=person, public_key=public)
        self.assertEqual(self.req("pair", **again).get("rule"),
                         "records.pairing")
        self.raw("pair", dict(again))  # nor does the log make it so
        self.req("unpair", pairing=pairing)
        self.assertEqual(self.device_create(device, secret, 1, "Yard")
                         .get("rule"), "records.signature")
        self.assertEqual(self.req("pair", **again).get("rule"),
                         "records.pairing")

    def test_a_key_belongs_to_one_device_only(self):
        _device, person, _pairing, secret = self.paired()
        other = self.create("second", kind="device")
        r = self.req("pair", thing=other, holder=person,
                     public_key=identity.public_key_hex(secret))
        self.assertEqual(r.get("rule"), "records.pairing", r)

    def test_a_new_key_leaves_earlier_work_signable_up_to_the_counter(self):
        device, person, pairing, secret = self.paired()
        self.req("unpair", pairing=pairing, last_counter=5)
        r = self.req("pair", thing=device, holder=person,
                     public_key=identity.public_key_hex(bytes([9]) * 32))
        self.assertEqual(r["status"], "accepted", r)
        for key, counter in ((secret, 5), (bytes([9]) * 32, 6)):
            r = self.device_create(device, key, counter, f"Yard {counter}")
            self.assertEqual(r["status"], "accepted", r)

    def test_a_forged_record_does_not_use_up_a_counter(self):
        device, _person, _pairing, secret = self.paired()
        origin = {"device": device, "counter": 1, "kind": "place",
                  "name": "Fake"}
        self.raw("create", {"kind": "place", "origin": origin,
                            "signature": "ab" * 64}, "Fake")
        r = self.device_create(device, secret, 1, "Yard")
        self.assertEqual(r["status"], "accepted", r)

    def test_malformed_records_in_the_log_do_not_stop_reading(self):
        device, person, _pairing, _secret = self.paired()
        origin = {"device": device, "counter": 2, "kind": "place",
                  "name": "Odd"}
        self.raw("create", {"kind": "place", "origin": origin,
                            "signature": ["not", "text"]}, "Odd")
        self.raw("pair", {"thing": person, "holder": person, "public_key": 7})
        self.raw("pair", {"thing": ["x"], "holder": person,
                          "public_key": "00" * 32})
        self.raw("create", {"kind": "place", "origin": "not a dict"}, "Odd 2")
        self.assertIn("Ada", [t["name"] for t in self.things().values()])

    def test_only_a_device_and_a_person_can_be_paired(self):
        a = self.create("Orchard Cafe")
        r = self.req("pair", thing=a, holder=a, public_key="00" * 32)
        self.assertEqual(r.get("rule"), "records.pairing", r)

    def test_a_child_board_is_opened_and_listed(self):
        child = self.board + "-crew"
        r = self.req("open_board", name=child, purpose="crew work")
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual([(t["name"], t["purpose"]) for t in
                          self.things(kind="board").values()],
                         [(child, "crew work")])
        # the child has the same owner and takes records
        self.assertEqual(self.req("create", board=child, kind="customer",
                                  name="Ada")["status"], "accepted")

    def test_replacing_a_board_closes_the_old_one(self):
        old, new = self.board + "-a", self.board + "-b"
        self.req("open_board", name=old, purpose="setup one")
        self.create("Ada", board=old)
        r = self.req("open_board", name=new, purpose="setup two",
                     replaces=old,
                     replaced_viewer_envelope=self.w.viewer_envelope(old))
        self.assertEqual(r["status"], "accepted", r)
        refused = self.req("create", board=old, kind="customer", name="Late")
        self.assertEqual((refused["status"], refused["rule"]),
                         ("refused", "records.board-closed"), refused)
        self.assertIn(new, refused["reason"])
        # still readable
        self.assertEqual(len(self.things(board=old)), 1)

    def test_a_profile_type_gathers_things_and_lets_them_go(self):
        crew = self.create("Field crew", kind="profile")
        ada = self.create("Ada", kind="person")
        r = self.req("include", profile=crew, thing=ada)
        self.assertEqual(r["status"], "accepted", r)
        self.assertEqual(self.things()[crew]["members"], [ada])
        self.assertEqual(self.req("include", profile=crew, thing=ada)
                         .get("rule"), "records.member")
        self.assertEqual(self.req("exclude", profile=crew,
                                  thing=ada)["status"], "accepted")
        self.assertEqual(self.things()[crew]["members"], [])
        self.assertEqual(self.req("include", profile=ada, thing=crew)
                         .get("rule"), "records.member")

    def test_a_device_says_who_it_is_paired_to(self):
        device, person, pairing, _secret = self.paired()
        item = self.things()[device]
        self.assertEqual((item["paired_to"], item["after_sync"],
                          item["pairing"]), (person, "keep", pairing))
        self.req("unpair", pairing=pairing)
        self.assertIsNone(self.things()[device]["paired_to"])

    def test_list_filters_by_kind(self):
        self.create("Ada", kind="person")
        self.create("Orchard Cafe")
        self.assertEqual([t["name"] for t in
                          self.things(kind="person").values()], ["Ada"])


if __name__ == "__main__":
    unittest.main()
