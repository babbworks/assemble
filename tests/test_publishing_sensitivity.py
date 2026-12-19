"""Sensitivity assertor verification for Publishing (privacy rule).

Lowering classification (private -> internal -> public) counts only
from an authorized assertor (board owner, source author, explicit
sensitivity grant holder, or configured authorized assertor) on an
identity-verified record. Label-only / claimed-unverified assertions
never lower, whoever they label themselves. Raising (more private)
counts from anyone: restrict-only, never reveals. Missing or
unverified-only classification folds to private, and private never
publishes.

The fake Writer below is a labelled synthetic seam: records are
hand-built in the Writer's record shape (envelope + optional
identity_verification, which the real Writer writes only after
checking a signed Bonjour claim). It judges nothing.
"""
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "provider"))
from publishing import PublishingFiling, LocalFolderAdapter  # noqa: E402
from writer_log import WriterLog  # noqa: E402

SRC = "sha256:" + "a" * 64
OWNER = "morgen"
AUTHOR = "alice"


def record(digest, principal, act, facets=None, verified=False,
           claimed=False):
    env = {"principal": principal, "recorder": principal,
           "board": "babb-work", "facets": facets or {}, "act": act}
    if claimed:
        env["identity"] = {"principal": principal, "operator": principal}
    rec = {"act_digest": digest, "envelope": env}
    if verified:
        rec["identity_verification"] = {"status": "verified",
                                        "operator": principal}
    return rec


def genesis(owner=OWNER):
    return record("sha256:" + "0" * 64, owner,
                  {"kind": "genesis",
                   "data": {"kernel": {"owner": owner, "units": {}}}})


def source(sensitivity="private", author=AUTHOR, verified=True):
    facets = {} if sensitivity is None else {"sensitivity": sensitivity}
    act = {"kind": "act", "c": 74, "s": author, "o": "babb-work",
           "data": {"kernel": {}, "bridge": {"note": {"text": "hello"}}}}
    return record(SRC, author, act, facets=facets, verified=verified)


def facet(value, principal, verified=False, claimed=False, n=1):
    act = {"kind": "act", "c": 74, "stratum": "reported",
           "s": SRC, "o": "babb-work", "k": "facet-assertion",
           "data": {"kernel": {"facet_assertion": {
               "target_digest": SRC, "facet": "sensitivity",
               "value": value}}}}
    return record("sha256:" + format(n, "064x"), principal, act,
                  verified=verified, claimed=claimed)


def grant(holder, actions, expiry="OPEN"):
    act = {"kind": "grant", "c": 12,
           "data": {"kernel": {"holder": holder, "actions": actions,
                               "scope": {"boundary": "babb-work",
                                         "kind": "OPEN",
                                         "expiry": expiry}}}}
    return record("sha256:" + "9" * 64, OWNER, act)


class FakeWriter:
    """Synthetic Writer seam: fixed records, accepts appends."""

    def __init__(self, records):
        self._records = records
        self.submitted = []

    def board(self, name=None):
        records = self._records

        class Board:
            def acts(self):
                return records

            def verify(self):
                return {"ok": True}
        return Board()

    def submit(self, env):
        self.submitted.append(env)
        return {"status": "accepted", "position": len(self._records) + 1,
                "act_digest": "sha256:" + "f" * 64,
                "request_key": env["request_key"]}

    class cas:
        @staticmethod
        def get(digest):
            return b""

        @staticmethod
        def put(data):
            return "sha256:" + "e" * 64


class SensitivityFold(unittest.TestCase):
    def log(self, records, **kw):
        return WriterLog(FakeWriter(records), **kw)

    def test_missing_and_unverified_only_are_private(self):
        # No sensitivity facet anywhere: missing = private.
        log = self.log([genesis(), source(sensitivity=None)])
        self.assertEqual(log.sensitivity_of(SRC), "private")
        # Unverified-only public claim (label-only author): private.
        log = self.log([genesis(), source("public", verified=False)])
        self.assertEqual(log.sensitivity_of(SRC), "private")
        # Ghost source is distinct: None, refused as ghost upstream.
        self.assertIsNone(log.sensitivity_of("sha256:" + "b" * 64))

    def test_unverified_lowering_ignored_whoever_it_labels(self):
        for principal, claimed in ((OWNER, False), (AUTHOR, False),
                                   (OWNER, True), ("mallory", True)):
            log = self.log([genesis(), source("private"),
                            facet("public", principal, claimed=claimed)])
            self.assertEqual(log.sensitivity_of(SRC), "private",
                             (principal, claimed))

    def test_verified_owner_and_author_lowering_works(self):
        log = self.log([genesis(), source("private"),
                        facet("internal", OWNER, verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "internal")
        log = self.log([genesis(), source("private"),
                        facet("public", AUTHOR, verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "public")
        # Verified author baseline at capture also counts.
        log = self.log([genesis(), source("public", verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "public")

    def test_verified_stranger_cannot_lower(self):
        log = self.log([genesis(), source("private"),
                        facet("public", "mallory", verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "private")

    def test_explicit_and_grant_assertors_must_be_verified(self):
        # Configured authorized assertor: verified lowers, label-only
        # does not.
        log = self.log([genesis(), source("private"),
                        facet("public", "carol", verified=True)],
                       authorized_assertors=["carol"])
        self.assertEqual(log.sensitivity_of(SRC), "public")
        log = self.log([genesis(), source("private"),
                        facet("public", "carol")],
                       authorized_assertors=["carol"])
        self.assertEqual(log.sensitivity_of(SRC), "private")
        # Per-call parameter works the same.
        log = self.log([genesis(), source("private"),
                        facet("internal", "carol", verified=True)])
        self.assertEqual(
            log.sensitivity_of(SRC, authorized_assertors=["carol"]),
            "internal")
        # Grant explicitly naming sensitivity authorizes its holder.
        log = self.log([genesis(), grant("carol", ["sensitivity"]),
                        source("private"),
                        facet("public", "carol", verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "public")
        # Broad note/post grants do not name this authority.
        log = self.log([genesis(), grant("carol", ["note", "post"]),
                        source("private"),
                        facet("public", "carol", verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "private")
        # Non-OPEN expiry grants are not counted in this seam.
        log = self.log([genesis(),
                        grant("carol", ["sensitivity"], expiry="2027-01-01"),
                        source("private"),
                        facet("public", "carol", verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "private")

    def test_raising_counts_from_anyone_then_owner_can_relower(self):
        # Label-only stranger raises public -> private: restrict-only,
        # accepted (fail-closed; worst case blocks a publish).
        log = self.log([genesis(), source("public"),
                        facet("private", "mallory")])
        self.assertEqual(log.sensitivity_of(SRC), "private")
        # Verified owner re-lowering afterwards recovers.
        log = self.log([genesis(), source("public"),
                        facet("private", "mallory"),
                        facet("internal", OWNER, verified=True, n=2)])
        self.assertEqual(log.sensitivity_of(SRC), "internal")
        # Undeclared values never change classification.
        log = self.log([genesis(), source("private"),
                        facet("publc", OWNER, verified=True)])
        self.assertEqual(log.sensitivity_of(SRC), "private")


class PublishGate(unittest.TestCase):
    def svc(self, records, tmp, **kw):
        log = WriterLog(FakeWriter(records))
        return PublishingFiling(
            log, {"local-folder": LocalFolderAdapter(tmp),
                  "site": LocalFolderAdapter(tmp)}, **kw)

    def body(self, **kw):
        return {"principal": OWNER, "request_key": "k1",
                "source_digest": SRC, "destination": "local-folder",
                "title": "n", **kw}

    def test_unverified_lowering_publish_refused_before_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            svc = self.svc([genesis(), source("private"),
                            facet("public", OWNER)], tmp)
            r = svc.publish(self.body())
            self.assertEqual((r["status"], r["rule"]),
                             ("refused", "sensitivity"))
            self.assertEqual(list(pathlib.Path(tmp).glob("*.md")), [])

    def test_verified_owner_lowering_publishes_internal_not_public(self):
        records = [genesis(), source("private"),
                   facet("internal", OWNER, verified=True)]
        with tempfile.TemporaryDirectory() as tmp:
            svc = self.svc(records, tmp)
            r = svc.publish(self.body(destination="site"))
            self.assertEqual(r["rule"], "sensitivity")  # internal -/-> public
            r = svc.publish(self.body(request_key="k2"))
            self.assertEqual(r["status"], "accepted", r)

    def test_caller_supplied_sensitivity_never_lowers_fold(self):
        with tempfile.TemporaryDirectory() as tmp:
            svc = self.svc([genesis(), source("private")], tmp)
            # Explicit argument and body field both fail to declassify.
            self.assertEqual(
                svc.publish(self.body(), b"hello", "public")["rule"],
                "sensitivity")
            self.assertEqual(
                svc.publish(self.body(request_key="k2",
                                      sensitivity="public"))["rule"],
                "sensitivity")
            self.assertEqual(list(pathlib.Path(tmp).glob("*.md")), [])
        with tempfile.TemporaryDirectory() as tmp:
            # Caller-supplied value may raise: public fold + private
            # request value refuses.
            svc = self.svc([genesis(), source("public")], tmp)
            self.assertEqual(
                svc.publish(self.body(), b"hello", "private")["rule"],
                "sensitivity")


if __name__ == "__main__":
    unittest.main()
