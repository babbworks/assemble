"""Question bank service: reusable questions and named groups of them."""
from bank.fold import ACTIONS, ANSWERS, Bank
from core.service import Service
from records.service import KINDS

MAX_TEXT, MAX_CHOICE, MAX_CHOICES, MAX_MEMBERS = 800, 200, 40, 40
SENSITIVITY = ("public", "internal", "private")
ANSWER = {"choices", "thing_kind"}
FIELDS = {  # action -> (required, optional)
    "add": ({"text"}, {"answer", "sensitivity"} | ANSWER),
    "answer_kind": ({"question", "answer"}, ANSWER),
    "revise": ({"question", "text"}, set()),
    "retire": ({"question", "reason"}, set()),
    "group": ({"name", "questions"}, set()),
    "regroup": ({"group", "questions"}, set()),
    "list": (set(), {"all"}),
    "get": ({"question"}, set()),
    "groups": (set(), set()),
    "duplicates": (set(), set()),
}
ROUTES = {f"/api/bank/{action}": action for action in FIELDS}


class Questions(Service):
    name, act_kind, actions, fields, state = \
        "bank", "bank", ACTIONS, FIELDS, Bank

    def words(self, op, value, limit=MAX_TEXT, rule="text"):
        text = value.strip() if isinstance(value, str) else ""
        if not text or len(text.encode()) > limit:
            self.refuse(op, rule, f"1 to {limit} bytes of text are needed")
        return text

    def answer(self, op, body):
        answer = body.get("answer")
        if answer is None:
            if ANSWER & set(body):
                self.refuse(op, "answer", "say the kind of answer first")
            return {}
        if answer not in ANSWERS:
            self.refuse(op, "answer", f"answers are {list(ANSWERS)}")
        data = {"answer": answer}
        if answer == "choice":
            choices = body.get("choices")
            if not isinstance(choices, list) \
                    or not 1 <= len(choices) <= MAX_CHOICES:
                self.refuse(op, "choices", f"1 to {MAX_CHOICES} choices")
            data["choices"] = [self.words(op, c, MAX_CHOICE, "choices")
                               for c in choices]
        if answer == "thing":
            if body.get("thing_kind") not in KINDS:
                self.refuse(op, "thing-kind", f"kinds are {list(KINDS)}")
            data["thing_kind"] = body["thing_kind"]
        return data

    def current(self, op, bank, ident):
        if not bank.current(ident):
            self.refuse(op, "not-current",
                        "no such question, or it was retired or replaced")
        return bank.questions[ident]

    def members(self, op, bank, value):
        if not isinstance(value, list) or not 1 <= len(value) <= MAX_MEMBERS \
                or not all(isinstance(m, str) and bank.current(m)
                           for m in value) \
                or len(set(value)) != len(value):
            self.refuse(op, "member", "current questions, each once")
        return value

    def plan(self, op, action, bank, body):
        cites, data, text = [], {}, None
        if action == "add":
            text = self.words(op, body["text"])
            sensitivity = body.get("sensitivity") or "private"
            if sensitivity not in SENSITIVITY:
                self.refuse(op, "sensitivity", f"one of {list(SENSITIVITY)}")
            data = {**self.answer(op, body), "sensitivity": sensitivity}

            def check():
                pass
        elif action == "revise":
            text, cites = self.words(op, body["text"]), [body["question"]]
            data = {"replaces": body["question"]}

            def check():
                self.current(op, bank, body["question"])
        elif action in ("answer_kind", "retire"):
            cites = [body["question"]]
            data = {"question": body["question"]}
            if action == "retire":
                text = self.words(op, body["reason"], rule="reason")
            else:
                data.update(self.answer(op, body))
                text = f"answer is {data['answer']}"

            def check():
                self.current(op, bank, body["question"])
        else:
            members = body["questions"]
            data = {"questions": members}
            if action == "group":
                text = self.words(op, body["name"], rule="name")
                data["name"] = text
            else:
                text, data["group"] = "regroup", body["group"]

            def check():
                if action == "regroup" and body["group"] not in bank.groups:
                    self.refuse(op, "group", "no such group")
                self.members(op, bank, members)
        # a citation must be a digest; anything else is refused by check()
        cites = [c for c in cites if c in bank.questions]
        return text, cites, data, check

    def result(self, action, bank, body, main, data):
        if action in ("add", "revise"):
            return {"question": main["act_digest"]}
        if action == "group":
            return {"group": main["act_digest"]}
        return {}

    def read(self, op, action, bank, body):
        done = {"status": "read", "operation": op, "board": body["board"]}
        if action == "get":
            if body["question"] not in bank.questions:
                self.refuse(op, "not-current", "no such question")
            return {**done, "item": bank.questions[body["question"]]}
        if action == "groups":
            return {**done, "items": [
                {**g, "stale": [m for m in g["questions"]
                                if not bank.current(m)]}
                for g in bank.groups.values()]}
        if action == "duplicates":
            return {**done, "items": bank.duplicates()}
        return {**done, "items": [
            q for q in bank.questions.values()
            if body.get("all") or bank.current(q["id"])]}


def route(path, body, call):
    return Questions(call).route(ROUTES[path], body)
