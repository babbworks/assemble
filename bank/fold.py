"""The question bank, folded from the board's records. Nothing is stored.

Wording never changes: a revision is a new question linked to the old one."""
import difflib
import re

from core.journal import genesis

BRIDGE = "bridge/bank-{}/1"
ACTIONS = ("add", "answer_kind", "revise", "retire", "group", "regroup")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}
ANSWERS = ("text", "number", "datetime", "choice", "thing", "file")
NEAR, WEAK = 0.90, 0.70


def normal(text):
    return " ".join(re.sub(r"[^\w ]", " ", text.lower()).split())


def answer_fields(record):
    """The kind of answer a record sets, or nothing."""
    answer = record.get("answer")
    if answer not in ANSWERS:
        return {"answer": None, "choices": None, "thing_kind": None}
    return {"answer": answer,
            "choices": record.get("choices") if answer == "choice" else None,
            "thing_kind": record.get("thing_kind")
            if answer == "thing" else None}


class Bank:
    def __init__(self, records):
        self.records = records  # the retry check reads them
        self.owner, self.members, self.kinds = genesis(records)
        self.questions, self.groups = {}, {}
        self.closed = None
        for rec in records:
            try:
                self._fold(rec)
            except (TypeError, ValueError, KeyError, AttributeError):
                pass  # one bad record must not stop the board being read

    def current(self, ident):
        item = self.questions.get(ident)
        return item is not None and item["state"] in ("draft", "ready")

    def _fold(self, rec):
        env, act = rec["env"], rec["act"]
        action = BRIDGES.get((env.get("bridge") or {}).get("id"))
        data = act.get("data") or {}
        record = data.get("bank") or (data.get("kernel") or {}).get("bank")
        if action is None or env.get("principal") != self.owner \
                or act.get("kind") != "act" or not isinstance(record, dict):
            return
        digest = rec["digest"]
        if action in ("add", "revise"):
            text = act["roles"]["m"]["value"]
            old = record.get("replaces")
            if not isinstance(text, str) \
                    or record.get("answer") not in (None, *ANSWERS) \
                    or (action == "revise" and not self.current(old)):
                return
            said = self.questions[old] if action == "revise" else record
            kind = answer_fields(said)
            self.questions[digest] = {
                "id": digest, "text": text, **kind,
                "sensitivity": str(said.get("sensitivity") or "private"),
                "state": "ready" if kind["answer"] else "draft",
                "replaces": old if action == "revise" else None,
                "replaced_by": None}
            if action == "revise":
                self.questions[old].update(state="replaced",
                                           replaced_by=digest)
        elif action in ("answer_kind", "retire"):
            ident = record.get("question")
            if not self.current(ident):
                return
            if action == "retire":
                self.questions[ident]["state"] = "retired"
            elif answer_fields(record)["answer"]:
                self.questions[ident].update(answer_fields(record),
                                             state="ready")
        else:
            members = record.get("questions")
            if not isinstance(members, list) \
                    or not all(self.current(m) for m in members):
                return
            if action == "group":
                self.groups[digest] = {"id": digest, "name": record["name"],
                                       "questions": members}
            else:
                self.groups[record["group"]]["questions"] = members

    def duplicates(self):
        """Current questions worded alike. Reported only; nothing is merged."""
        asked = [(q["id"], normal(q["text"]))
                 for q in self.questions.values() if self.current(q["id"])]
        found = []
        for i, (a, first) in enumerate(asked):
            for b, second in asked[i + 1:]:
                ratio = difflib.SequenceMatcher(None, first, second).ratio()
                level = "same" if first == second else \
                    "near" if ratio >= NEAR else \
                    "weak" if ratio >= WEAK else None
                if level:
                    found.append({"a": a, "b": b, "level": level,
                                  "ratio": round(ratio, 2)})
        return found
