"""Preparation service: revise and review wording, bundle it, dispatch it.

Stream captures a question and keeps its text; this records what was made of
it. A review is of one exact wording or one exact composition.
"""
from core.service import Service
from core.submit import tagged_digest
from preparation.fold import ACTIONS, Preparation

MAX_TEXT_BYTES = 800
MAX_QUESTIONS = 40
FIELDS = {
    "revise": ({"question", "revision"}, set()),
    "review_question": ({"question", "decision"}, set()),
    "bundle": ({"purpose", "outcomes", "questions"}, {"revises"}),
    "review_bundle": ({"bundle", "decision"}, set()),
    "dispatch": ({"bundle", "agent"}, set()),
    "list": (set(), set()),
}
ROUTES = {f"/api/preparation/{action}": action for action in FIELDS}


class PreparationService(Service):
    name, act_kind, fields, state = \
        "preparation", "preparation", FIELDS, Preparation
    actions = ACTIONS + ("dispatch",)

    def __init__(self, call, dispatch=None):
        super().__init__(call)
        self.dispatch = dispatch

    def text(self, op, value):
        value = value.strip() if isinstance(value, str) else ""
        if not value or len(value.encode()) > MAX_TEXT_BYTES:
            self.refuse(op, "text",
                        f"1 to {MAX_TEXT_BYTES} bytes of text are needed")
        return value

    def known(self, op, table, ident, rule):
        if not isinstance(ident, str) or ident not in table:
            self.refuse(op, rule, f"no such {rule}")
        return table[ident]

    def decision(self, op, value):
        if value not in ("accept", "rework", "reject"):
            self.refuse(op, "decision", "decision is accept, rework or reject")
        return value

    def plan(self, op, action, state, body):
        return getattr(self, "plan_" + action)(op, state, body)

    def plan_revise(self, op, state, body):
        old = self.known(op, state.questions, body["question"], "question")
        new = self.known(op, state.questions, body["revision"], "question")

        def check():
            if old["id"] == new["id"] or new["revises"]:
                self.refuse(op, "revision", "a revision is a new question")
            if old["superseded_by"]:
                self.refuse(op, "superseded",
                            f"revise {old['superseded_by']} instead")
        data = {"question": old["id"], "revision": new["id"]}
        return "revised", [old["id"], new["id"]], data, check

    def plan_review_question(self, op, state, body):
        ident = self.known(op, state.questions, body["question"],
                           "question")["id"]
        data = {"question": ident,
                "decision": self.decision(op, body["decision"])}
        return data["decision"], [ident], data, lambda: None

    def plan_bundle(self, op, state, body):
        asked = body["questions"]
        well_formed = isinstance(asked, list) \
            and 0 < len(asked) <= MAX_QUESTIONS and all(
                isinstance(q, dict) and set(q) == {"question", "framing"}
                and isinstance(q["question"], str)
                and q["question"] in state.questions for q in asked)
        ids = [q["question"] for q in asked] if well_formed else []
        if not well_formed or len(set(ids)) != len(ids):
            self.refuse(op, "questions", "each entry is a recorded question, "
                        "once, with its framing")
        data = {"purpose": self.text(op, body["purpose"]),
                "outcomes": self.text(op, body["outcomes"]),
                "questions": [{"question": q["question"],
                               "framing": self.text(op, q["framing"])}
                              for q in asked]}
        if body.get("revises"):
            old = self.known(op, state.bundles, body["revises"], "bundle")
            data["revises"] = old["id"]
            ids = ids + [old["id"]]
        return data["purpose"], ids, data, lambda: None

    def plan_review_bundle(self, op, state, body):
        ident = self.known(op, state.bundles, body["bundle"], "bundle")["id"]
        data = {"bundle": ident,
                "decision": self.decision(op, body["decision"])}
        return data["decision"], [ident], data, lambda: None

    def run(self, action, body):
        if action == "dispatch":
            return self.send("preparation.dispatch", body)
        return super().run(action, body)

    def send(self, op, body):
        """Assign every question of a ready bundle. Safe to repeat."""
        state = self.load(op, body)
        self.authorize(op, "dispatch", state, body)
        bundle = self.known(op, state.bundles, body["bundle"], "bundle")
        if not state.bundle_view(bundle)["ready"]:
            self.refuse(op, "not-ready", "the bundle and each question in it "
                        "need acceptance, and no wording may have changed")
        made = []
        for entry in bundle["questions"]:
            key = tagged_digest(
                f"{body['request_key']}|{entry['question']}".encode())
            request = {"board": body["board"], "principal": body["principal"],
                       "request_key": "p-" + key[7:27],
                       "capture_digest": entry["question"],
                       "agent": body["agent"]}
            for name in ("viewer_envelope", "declare_kinds", "identity"):
                if body.get(name) is not None:
                    request[name] = body[name]
            one = self.dispatch(request)
            if one["status"] != "accepted":
                return {"status": "partial" if made else one["status"],
                        "operation": op, "made": made, "failed": one,
                        "rule": one.get("rule"), "reason": one.get("reason")}
            made.append(one)
        return {"status": "accepted", "operation": op, "made": made}

    def read(self, op, action, state, body):
        return {"status": "read", "operation": op,
                "questions": list(state.questions.values()),
                "bundles": [state.bundle_view(b)
                            for b in state.bundles.values()]}


def route(path, body, call, dispatch):
    return PreparationService(call, dispatch).route(ROUTES[path], body)
