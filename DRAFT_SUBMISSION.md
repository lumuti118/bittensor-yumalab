# DRAFT — HackQuest submission (do not submit without Bos approval)

**Project name:** YumaLab
**Track:** Track 2 — Developer Tools & Infrastructure
**One-liner:** Offline incentive-mechanism lab for Bittensor subnets: simulate
consensus, detect weight-copying, and stress-test copying/collusion/whale
scenarios for $0 — no wallet, no TAO, no network.

## Project overview
Subnet teams discover incentive failures after mainnet, when they are
expensive: validators copying weights, one whale dominating consensus,
colluders pumping a miner, honest miners clipped to zero and deregistered.
YumaLab is a zero-dependency Python tool (stdlib only, Python ≥3.10) that
takes a metagraph-like JSON snapshot and produces: (1) stake-weighted clipped
consensus simulation (Yuma-inspired, kappa configurable) with simulated miner
shares; (2) a weight-copying review queue (cosine similarity + stake
asymmetry); (3) stake concentration metrics (HHI, Gini, top-validator share);
(4) deregistration-risk miners; (5) stress scenarios — honest / copycat /
collusion / whale; (6) JSON + self-contained HTML reports for proposals/CI.

## Repository & prototype
- Repo: [TODO: public GitHub URL after push — local repo ready]
- Setup: `bash scripts/demo.sh` (tests + analysis + scenario, ~seconds).
  No install step; zero dependencies.
- Prototype status: working CLI (`analyze`, `scenario`), 7 passing unit
  tests, bundled synthetic sample with a planted copycat that the tool flags
  (validator 5 copying validator 0, cosine 1.0, severity high).
- Disclosure: new code built during the hackathon window; AI-assisted
  development; sample data synthetic and labelled; simulator is a documented
  approximation, not bit-exact subtensor.

## Demo video
[TODO: record 2-3 min walkthrough — script in DRAFT_PITCH.md; upload unlisted
YouTube/Loom and paste link here]

## Pitch
See DRAFT_PITCH.md (problem, utility, mechanism soundness, DX/interop,
go-to-market, roadmap).

## Remaining before submit (checklist)
- [ ] Bos approval to push public repo (GitHub lumuti118) + submit on HackQuest
- [ ] Push repo, verify README renders, add repo URL above
- [ ] Record + upload demo video, add link above
- [ ] Register team on HackQuest (1-5 members), select Track 2
- [ ] Submit Checkpoint-2 prototype ASAP (window ~14-22 Dec 2026)
- [ ] Final submission before 12 Jan 2027 22:59 WIB (safe deadline)
- [ ] Wallet address + KYC only if/when prize payout is announced
