"""Honest outcomes: how a service says it did not, or may not have, acted."""


class Stop(Exception):
    """Carries a finished outcome out of validation code."""

    def __init__(self, outcome):
        self.outcome = outcome


def refused(op, layer, reason, rule=None, code=None, **extra):
    return {"status": "refused", "operation": op, "layer": layer,
            "code": code, "rule": rule, "reason": reason, **extra}


def unknown(op, reason, **extra):
    return {"status": "unknown", "operation": op, "reason": reason,
            "reconcile": "retry with the same request_key; the log is "
                         "consulted before anything is submitted again",
            **extra}
