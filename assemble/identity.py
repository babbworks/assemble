"""Lab ingress claims, deliberately separate from authentication and grants."""
from dataclasses import dataclass
from .bridge import label


@dataclass(frozen=True)
class Ingress:
    claimant: str
    recorder: str
    operator_stance: str
    sector_profile: str
    scope_pin: str
    authenticated_principal: str | None = None
    authentication_evidence: str | None = None

    def __post_init__(self):
        for name in ("claimant", "recorder", "operator_stance", "sector_profile", "scope_pin"):
            label(getattr(self, name), name)
        if self.authenticated_principal is not None or self.authentication_evidence is not None:
            raise ValueError("lab ingress cannot assert authentication; verifier integration is unmapped")

    def describe(self):
        return {"claimant": self.claimant, "recorder": self.recorder,
                "operator_stance": self.operator_stance, "sector_profile": self.sector_profile,
                "scope_pin": self.scope_pin, "authenticated_principal": None,
                "authentication": "label-only", "authority": "none"}
