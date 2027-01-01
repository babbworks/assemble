"""What the log says has been prepared. Nothing here is stored."""
from records.fold import Things

BRIDGE = "bridge/preparation-{}/1"
ACTIONS = ("revise", "review_question", "bundle", "review_bundle")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}
CAPTURE = "bridge/questions-capture/1"
BANKED = ("bridge/bank-add/1", "bridge/bank-revise/1")
RETIRED = "bridge/bank-retire/1"


class Preparation(Things):
    def __init__(self, records):
        self.questions, self.bundles = {}, {}
        super().__init__(records)

    def _fold(self, rec):
        super()._fold(rec)
        env, act = rec["env"], rec["act"]
        bridge = (env.get("bridge") or {}).get("id")
        digest = rec["digest"]
        if bridge in BANKED or bridge == RETIRED:
            data = act.get("data") or {}
            record = data.get("bank") or (data.get("kernel") or {}).get("bank")
            if env.get("principal") != self.owner \
                    or not isinstance(record, dict):
                return
            old = record.get("question" if bridge == RETIRED else "replaces")
            if isinstance(old, str) and old in self.questions:
                self.questions[old]["superseded_by"] = \
                    old if bridge == RETIRED else digest
        if bridge == CAPTURE or bridge in BANKED:
            self.questions[digest] = {"id": digest, "revises": None,
                                      "superseded_by": None, "review": None}
            return
        action = BRIDGES.get(bridge)
        data = (act.get("data") or {}).get("preparation")
        if action is None or not isinstance(data, dict) \
                or env.get("principal") != self.owner:
            return
        if action == "revise":
            old, new = data.get("question"), data.get("revision")
            if old in self.questions and new in self.questions \
                    and old != new and not self.questions[old]["superseded_by"]:
                self.questions[old]["superseded_by"] = new
                self.questions[new]["revises"] = old
        elif action == "review_question" and data.get("question") \
                in self.questions:
            self.questions[data["question"]]["review"] = data.get("decision")
        elif action == "bundle":
            self.bundles[digest] = {
                "id": digest, "purpose": data["purpose"],
                "outcomes": data["outcomes"],
                "questions": [dict(q) for q in data["questions"]],
                "revises": data.get("revises"), "review": None,
                "replaced_by": None}
            if data.get("revises") in self.bundles:
                self.bundles[data["revises"]]["replaced_by"] = digest
        elif action == "review_bundle" and data.get("bundle") in self.bundles:
            self.bundles[data["bundle"]]["review"] = data.get("decision")

    def bundle_view(self, bundle):
        asked = [self.questions[q["question"]] for q in bundle["questions"]
                 if q["question"] in self.questions]
        stale = [q["id"] for q in asked if q["superseded_by"]]
        ready = (bundle["review"] == "accept" and not stale
                 and not bundle["replaced_by"]
                 and len(asked) == len(bundle["questions"])
                 and all(q["review"] == "accept" for q in asked))
        return {**bundle, "stale": stale, "ready": ready}
