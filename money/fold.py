"""What the log says about money. Journals and balances are worked out here."""
from money.phrases import PHRASES
from records.fold import Things

BRIDGE = "bridge/money-{}/1"
ACTIONS = ("currency", "enter", "reverse")
BRIDGES = {BRIDGE.format(a): a for a in ACTIONS}
# these grow on the debit side; every other category grows on the credit side
DEBIT_NORMAL = {"Asset", "Operating expense", "Non-operating expense"}


def legs(phrase, amount, first_account="", second_account="", back=False):
    """The two sides of one entry; `back` swaps them for a reversal."""
    first, first_up, second, second_up, _ = PHRASES[phrase]
    out = []
    for category, up, account in ((first, first_up, first_account),
                                  (second, second_up, second_account)):
        debit = (category in DEBIT_NORMAL) == (up != back)
        out.append({"side": "debit" if debit else "credit",
                    "category": category, "account": account,
                    "amount": amount})
    return sorted(out, key=lambda leg: leg["side"] != "debit")


class Money(Things):
    def __init__(self, records):
        self.currency, self.entries = None, {}
        super().__init__(records)

    def _fold(self, rec):
        super()._fold(rec)
        env, act = rec["env"], rec["act"]
        action = BRIDGES.get((env.get("bridge") or {}).get("id"))
        data = (act.get("data") or {}).get("money")
        if action is None or act.get("kind") != "act" or \
                not isinstance(data, dict) or \
                env.get("principal") != self.owner:
            return
        text = ((act.get("roles") or {}).get("m") or {}).get("value")
        if action == "currency":
            if not self.entries:
                self.currency = data.get("code")
        elif action == "enter":
            amount = data.get("amount")
            if data.get("phrase") in PHRASES and type(amount) is int \
                    and amount > 0 and isinstance(data.get("date"), str):
                self.entries[rec["digest"]] = {
                    "id": rec["digest"], "note": text, "reverses": None,
                    "phrase": data["phrase"], "amount": amount,
                    "date": data["date"], "party": data.get("party"),
                    "first_account": str(data.get("first_account") or ""),
                    "second_account": str(data.get("second_account") or "")}
        else:
            old = self.entries.get(data.get("entry"))
            if old and self.reversible(old["id"]):
                self.entries[rec["digest"]] = {
                    **old, "id": rec["digest"], "note": text,
                    "reverses": old["id"]}

    def reversible(self, ident):
        return self.entries[ident]["reverses"] is None and not any(
            e["reverses"] == ident for e in self.entries.values())

    def journal(self, start="", end="9999"):
        """Entries of those days in date order, and what they add up to."""
        entries, balances = [], {}
        for entry in sorted(self.entries.values(), key=lambda e: e["date"]):
            if not start <= entry["date"] <= end:
                continue
            both = legs(entry["phrase"], entry["amount"],
                        entry["first_account"], entry["second_account"],
                        entry["reverses"] is not None)
            entries.append({**entry, "legs": both,
                            "phrase_text": PHRASES[entry["phrase"]][4]})
            for leg in both:
                sign = 1 if (leg["side"] == "debit") == \
                    (leg["category"] in DEBIT_NORMAL) else -1
                key = (leg["category"], leg["account"])
                balances[key] = balances.get(key, 0) + sign * leg["amount"]
        return {"currency": self.currency, "entries": entries,
                "balances": [{"category": c, "account": a, "balance": v}
                             for (c, a), v in sorted(balances.items())]}
