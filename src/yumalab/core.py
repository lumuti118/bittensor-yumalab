"""YumaLab core: offline incentive-mechanism simulation & consensus analytics.

No network, no wallet, no TAO. Input is a metagraph-like JSON snapshot that a
subnet team exports themselves (or the bundled synthetic sample).
The simulator is a documented approximation for design testing -- stake-weighted
clipping inspired by Yuma Consensus -- NOT a bit-exact reimplementation of
subtensor. That honesty is deliberate: it is a pre-mainnet design tool.
"""
from __future__ import annotations
import math
from dataclasses import dataclass, field

def cosine(a: list[float], b: list[float]) -> float:
    if len(a) != len(b) or not a:
        raise ValueError("vectors must be non-empty and equal length")
    dot = sum(x*y for x, y in zip(a, b))
    na = math.sqrt(sum(x*x for x in a)); nb = math.sqrt(sum(y*y for y in b))
    return 0.0 if na == 0 or nb == 0 else dot / (na * nb)

def normalize(v: list[float]) -> list[float]:
    s = sum(max(0.0, x) for x in v)
    return [0.0]*len(v) if s == 0 else [max(0.0, x)/s for x in v]

def hhi(shares: list[float]) -> float:
    """Herfindahl-Hirschman concentration, 0..1 (1 = one holder)."""
    return sum(s*s for s in normalize(shares))

def gini(values: list[float]) -> float:
    xs = sorted(max(0.0, x) for x in values)
    n = len(xs); total = sum(xs)
    if n == 0 or total == 0: return 0.0
    return (2*sum((i+1)*x for i, x in enumerate(xs))) / (n*total) - (n+1)/n

@dataclass
class Validator:
    uid: int; stake: float; weights: list[float]; hotkey: str = ""
@dataclass
class Snapshot:
    netuid: int; miners: list[dict]; validators: list[Validator]
    block: int = 0; source: str = "synthetic-sample"
    @classmethod
    def from_dict(cls, d: dict) -> "Snapshot":
        vals = [Validator(int(v["uid"]), float(v["stake"]),
                           [float(x) for x in v["weights"]], str(v.get("hotkey","")))
                for v in d["validators"]]
        n = len(d["miners"])
        for v in vals:
            if len(v.weights) != n:
                raise ValueError(f"validator {v.uid}: {len(v.weights)} weights for {n} miners")
            if v.stake < 0: raise ValueError(f"validator {v.uid}: negative stake")
        return cls(int(d.get("netuid", 0)), list(d["miners"]), vals,
                   int(d.get("block", 0)), str(d.get("source", "user-export")))

def detect_weight_copying(snap: Snapshot, threshold: float = 0.98) -> list[dict]:
    """Flag validator pairs whose weight vectors are near-identical.

    Copying is a known Bittensor gaming pattern: a validator mirrors a large
    validator's weights instead of scoring miners itself. Cosine alone is not
    proof (honest validators can agree), so output is a review queue with the
    stake asymmetry that makes copying profitable.
    """
    out = []
    vs = snap.validators
    for i in range(len(vs)):
        for j in range(i+1, len(vs)):
            c = cosine(vs[i].weights, vs[j].weights)
            if c >= threshold:
                big, small = (vs[i], vs[j]) if vs[i].stake >= vs[j].stake else (vs[j], vs[i])
                out.append({"validator_a": vs[i].uid, "validator_b": vs[j].uid,
                            "cosine": round(c, 6),
                            "suspected_copier": small.uid, "copied_from": big.uid,
                            "stake_ratio": round(big.stake/small.stake, 2) if small.stake else None,
                            "severity": "high" if c >= 0.995 and big.stake > 3*max(small.stake,1e-9) else "review"})
    return sorted(out, key=lambda r: -r["cosine"])

def simulate_consensus(snap: Snapshot, kappa: float = 0.5) -> dict:
    """Stake-weighted clipped consensus (Yuma-inspired approximation).

    For each miner: clip every validator's weight at the stake-weighted
    kappa-quantile of weights, then rank = stake-weighted sum of clipped
    weights. Miners only rewarded by low-stake outliers get clipped down;
    broadly-agreed miners keep their rank. Returns normalized miner shares.
    """
    if not 0 < kappa <= 1: raise ValueError("kappa must be in (0,1]")
    total_stake = sum(v.stake for v in snap.validators) or 1.0
    ranks = []
    for m in range(len(snap.miners)):
        pairs = sorted((v.weights[m], v.stake) for v in snap.validators)
        cum, clip = 0.0, pairs[-1][0] if pairs else 0.0
        for w, s in pairs:
            cum += s
            if cum >= kappa * total_stake:
                clip = w; break
        ranks.append(sum(v.stake * min(v.weights[m], clip) for v in snap.validators) / total_stake)
    shares = normalize(ranks)
    return {"kappa": kappa, "miner_shares": [round(s, 6) for s in shares],
            "top_miner_uid": snap.miners[max(range(len(shares)), key=lambda i: shares[i])]["uid"] if shares else None}

def deregistration_risk(snap: Snapshot, shares: list[float]) -> list[dict]:
    """Miners with near-zero consensus share and no immunity are dereg risks."""
    out = []
    for miner, share in zip(snap.miners, shares):
        immune = bool(miner.get("immune", False))
        if share < 0.001 and not immune:
            out.append({"uid": miner["uid"], "share": share, "immune": immune,
                        "note": "near-zero consensus share, not immune"})
    return out

def analyze(snap: Snapshot, kappa: float = 0.5, threshold: float = 0.98) -> dict:
    stakes = [v.stake for v in snap.validators]
    sim = simulate_consensus(snap, kappa)
    copies = detect_weight_copying(snap, threshold)
    conc = hhi(stakes)
    alerts = []
    if conc > 0.25: alerts.append(f"stake concentration HHI={conc:.3f} (>0.25 highly concentrated)")
    if copies: alerts.append(f"{len(copies)} near-identical weight pair(s) to review for copying")
    risks = deregistration_risk(snap, sim["miner_shares"])
    if risks: alerts.append(f"{len(risks)} miner(s) at deregistration risk")
    return {"netuid": snap.netuid, "block": snap.block, "source": snap.source,
            "validators": len(snap.validators), "miners": len(snap.miners),
            "total_stake": round(sum(stakes), 4),
            "stake_hhi": round(conc, 6), "stake_gini": round(gini(stakes), 6),
            "top_validator_share": round(max(normalize(stakes), default=0), 6),
            "consensus": sim, "weight_copying_suspects": copies,
            "deregistration_risk": risks, "alerts": alerts}

def scenario(name: str, snap: Snapshot) -> Snapshot:
    """Return a mutated copy for stress tests: honest|copycat|collusion|whale."""
    import copy
    s = copy.deepcopy(snap)
    if name == "honest":
        return s
    if name == "copycat" and len(s.validators) >= 2:
        biggest = max(s.validators, key=lambda v: v.stake)
        for v in s.validators:
            if v is not biggest: v.weights = list(biggest.weights)
    elif name == "collusion" and s.miners:
        # smallest-stake half colludes to pump miner 0 (the realistic case:
        # colluders rarely hold kappa of stake, so clipping should resist them)
        colluders = sorted(s.validators, key=lambda v: v.stake)[: max(1, len(s.validators)//2)]
        for v in colluders:
            v.weights = [1.0] + [0.0]*(len(s.miners)-1)
    elif name == "whale" and s.validators:
        s.validators[0].stake = sum(v.stake for v in s.validators) * 9  # ~90% share
    else:
        raise ValueError(f"unknown scenario: {name}")
    return s
