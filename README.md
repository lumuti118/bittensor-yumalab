# YumaLab — offline incentive-mechanism lab for Bittensor subnets

**Track 2 (Developer Tools & Infrastructure), 2026 Bittensor Global Hackathon.**
Built during the hackathon window (27 Nov 2026 – 12 Jan 2027). MIT licensed.
New, open-source code; no pre-existing project. AI-assisted development disclosed.

Subnet teams usually discover incentive problems *after* mainnet, when fixing
them costs real TAO and miner trust: validators copying each other's weights,
stake so concentrated that one whale decides consensus, colluders pumping one
miner, good miners deregistering because consensus clipped them to zero.
YumaLab lets a team rehearse those failures **offline, for $0** — no wallet,
no TAO, no VPS, no network, Python standard library only.

## What it does

Given a metagraph-like JSON snapshot (validators with stake + weight vectors,
miners with uids/immunity — format in `docs/SNAPSHOT_FORMAT.md`):

1. **Consensus simulation** — stake-weighted clipping (Yuma-inspired
   approximation, kappa configurable) → simulated miner emission shares.
2. **Weight-copying review queue** — validator pairs with near-identical
   weight vectors (cosine ≥ threshold), with the stake asymmetry that makes
   copying profitable. A review signal, not proof.
3. **Concentration metrics** — stake HHI, Gini, top-validator share.
4. **Deregistration risk** — non-immune miners at near-zero consensus share.
5. **Stress scenarios** — `honest`, `copycat` (everyone mirrors the biggest
   validator), `collusion` (smallest-stake half pumps one miner), `whale`
   (one validator takes ~90% of stake). Compare miner shares before/after.
6. **Reports** — JSON for pipelines + a self-contained HTML report (no JS,
   no external assets) you can attach to a proposal or share with miners.

## Quick start (60 seconds)

```bash
bash scripts/demo.sh          # tests + analysis + collusion scenario
# or manually:
PYTHONPATH=src python3 -m yumalab analyze data/sample_metagraph.json --out report.html
PYTHONPATH=src python3 -m yumalab scenario data/sample_metagraph.json --name whale
python3 -m unittest discover -s tests -v   # with PYTHONPATH=src
```

Requires Python ≥ 3.10. Zero dependencies — nothing to install.

The bundled sample is **synthetic and labelled as such** (netuid 999), with a
planted copycat: validator 5 mirrors validator 0 exactly. Expected output:
exactly 1 copying suspect (cosine 1.0, severity `high`, stake ratio 35×),
HHI 0.280 concentration alert, top miner uid 0 at ~17.6% simulated share.

## Honest limitations

- The simulator is a **design approximation** of Yuma-style clipping, not a
  bit-exact subtensor reimplementation (no bonds/EMA/liquid-alpha dynamics).
  It answers "does my mechanism survive copying/collusion/a whale?", not
  "what exact emission lands next tempo?".
- No live-chain fetching in v0.1: you export a snapshot yourself
  (`docs/SNAPSHOT_FORMAT.md` shows the shape and an exporter sketch). This is
  deliberate — read-only, keyless, and it works on a plane.
- Cosine similarity flags *review*, never guilt: honest validators can agree.

## Roadmap

- Optional read-only Finney/testnet snapshot exporter (public RPC, no keys).
- Bond/EMA dynamics and tempo-by-tempo emission projection.
- CI-friendly `--fail-on` gates (e.g. fail a subnet PR if HHI or copying
  suspects regress) and a GitHub Action wrapper.
- Multi-snapshot diffing: copying/concentration trends over time.

## Layout

```
src/yumalab/core.py    simulation + analytics (pure stdlib)
src/yumalab/cli.py     analyze | scenario commands
src/yumalab/report.py  self-contained HTML report
data/sample_metagraph.json  synthetic demo snapshot (planted copycat)
tests/test_core.py     7 unit tests
scripts/demo.sh        one-command demo
docs/SNAPSHOT_FORMAT.md
```
