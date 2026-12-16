# YumaLab — pitch draft (Track 2, Tools & Infrastructure)

## Problem (relevance)
Every subnet is an incentive mechanism, and incentive mechanisms fail in
predictable ways: weight-copying validators free-ride on real scoring, stake
concentrates until one whale *is* consensus, colluders pump one miner, honest
miners get clipped to zero and deregister. Today teams mostly learn this on
mainnet, with real TAO and miner trust on the line. Dashboards show what
already happened; nothing cheap lets a small team rehearse what *will* happen
under attack before launch.

## Solution (practical utility)
YumaLab: an offline, zero-dependency Python lab. Feed it a metagraph snapshot
JSON; get consensus simulation (stake-weighted clipping, configurable kappa),
a weight-copying review queue, concentration metrics (HHI/Gini), deregistration
risk, and one-command stress scenarios — copycat, collusion, whale — with JSON
and self-contained HTML reports. Runs anywhere Python does, in CI, on a plane,
for $0. No wallet, no keys, no network: safe on untrusted snapshots.

## Why Bittensor / mechanism soundness
The tool is *about* Bittensor's core bet — that distributed competition plus
well-designed incentives beats centralized scoring. It helps subnet designers
verify that bet for their own mechanism: does clipping actually resist a
small-stake collusion ring? (In our sample: miner-0 share rises 17.6% → 24.9%
under collusion, 23.7% under full copycat — measurable, tunable via kappa.)
Does one validator hold decisive stake? (HHI alert at 0.280.) Is someone
copying instead of scoring? (Planted copycat flagged at cosine 1.0, 35× stake
asymmetry.) Honest limits stated up front: approximation, not subtensor;
cosine is a review signal, not proof.

## Developer experience & interoperability
Zero dependencies, no install, one-command demo (`bash scripts/demo.sh`),
7 unit tests, documented snapshot format any exporter can target, JSON output
for pipelines, HTML report with no JS/external assets for sharing with miners
and investors. MIT licensed.

## Go-to-market
Users: subnet teams pre-mainnet and validator operators auditing their own
subnet — reachable via Federation hubs, subnet Discords, and HackQuest
community. Free/open-source core builds adoption and trust; sustainability via
hosted multi-snapshot monitoring (copying/concentration trends + alerts) and
paid mechanism-design audits for launching subnets — the exact service the
free tool proves competence in. Roadmap: read-only public-RPC snapshot
exporter, bond/EMA dynamics, tempo projection, CI `--fail-on` gates +
GitHub Action, multi-snapshot diffing.

## Demo video script (2-3 min)
1. (0:00) Problem in one sentence; show repo, `bash scripts/demo.sh`.
2. (0:30) Tests pass; analyze sample → HHI alert + exactly one copying
   suspect (validator 5, cosine 1.0). Open HTML report.
3. (1:15) Scenarios: collusion and whale; miner-0 share / HHI move live.
4. (2:00) Honest limitations + roadmap + who it's for. End on one-liner.
