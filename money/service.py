"""Money service: entries in the log, journals worked out from them."""
import re
from datetime import date

from core.service import Service
from money.fold import ACTIONS, Money
from money.phrases import PHRASES

MAX_AMOUNT = 10 ** 15
MAX_NOTE, MAX_ACCOUNT = 800, 60
FIELDS = {
    "currency": ({"code"}, set()),
    "enter": ({"phrase", "amount", "date", "note"},
              {"party", "first_account", "second_account"}),
    "reverse": ({"entry", "reason"}, set()),
    "journal": (set(), {"start", "end"}),
}
ROUTES = {f"/api/money/{action}": action for action in FIELDS}
PARTIES = ("company", "customer", "person")


class MoneyService(Service):
    name, act_kind, actions, fields, state = \
        "money", "money", ACTIONS, FIELDS, Money

    def line(self, op, value, limit):
        value = value.strip() if isinstance(value, str) else ""
        if not value or not value.isprintable() \
                or len(value.encode()) > limit:
            self.refuse(op, "text",
                        f"one line of 1 to {limit} bytes is needed")
        return value

    def day(self, op, value):
        try:
            if len(value) == 10:
                date.fromisoformat(value)
                return value
        except (TypeError, ValueError):
            pass
        self.refuse(op, "date", "dates are YYYY-MM-DD")

    def plan(self, op, action, state, body):
        return getattr(self, "plan_" + action)(op, state, body)

    def plan_currency(self, op, state, body):
        code = body["code"]
        if not isinstance(code, str) or not re.fullmatch("[A-Z]{3}", code):
            self.refuse(op, "currency", "a currency is three capital letters")

        def check():
            if state.entries:
                self.refuse(op, "currency", "money is already entered; use a "
                            "new board for another currency")
        return code, [], {"code": code}, check

    def plan_enter(self, op, state, body):
        phrase, amount = body["phrase"], body["amount"]
        if not isinstance(phrase, str) or phrase not in PHRASES:
            self.refuse(op, "phrase", "choose one of the account phrases")
        if type(amount) is not int or not 0 < amount <= MAX_AMOUNT:
            self.refuse(op, "amount",
                        "an amount is a whole number of cents above zero")
        data = {"phrase": phrase, "amount": amount,
                "date": self.day(op, body["date"])}
        for name in ("first_account", "second_account"):
            if body.get(name):
                data[name] = self.line(op, body[name], MAX_ACCOUNT)
        cites, party = [], body.get("party")
        if party is not None:
            if not isinstance(party, str) or party not in state.things or \
                    state.things[party]["kind"] not in PARTIES:
                self.refuse(op, "party", "a party is a company, customer or "
                            "person on record")
            data["party"] = party
            cites = [state.things[party]["created"]]

        def check():
            if not state.currency:
                self.refuse(op, "currency", "choose the board's currency first")
        return self.line(op, body["note"], MAX_NOTE), cites, data, check

    def plan_reverse(self, op, state, body):
        entry = body["entry"]
        if not isinstance(entry, str) or entry not in state.entries:
            self.refuse(op, "entry", "no such entry")

        def check():
            if not state.reversible(entry):
                self.refuse(op, "reversed",
                            "an entry is reversed once; a reversal is not")
        return (self.line(op, body["reason"], MAX_NOTE), [entry],
                {"entry": entry}, check)

    def read(self, op, action, state, body):
        days = {k: self.day(op, body[k])
                for k in ("start", "end") if body.get(k)}
        return {"status": "read", "operation": op, **state.journal(**days)}


def route(path, body, call):
    return MoneyService(call).route(ROUTES[path], body)
