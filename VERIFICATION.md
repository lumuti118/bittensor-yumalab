# Verification notes (checked 16 Dec 2026, WIB)

Official source: HackQuest hackathon page
https://www.hackquest.io/hackathons/2026-Bittensor-Global-Hackathon
(crawled same day). Federation events page + TAO Daily used for cross-check.

## Confirmed from HackQuest page
- Track 2: Tools and Infrastructure — SDKs/kits, testing frameworks
  (simulate network conditions, stress-test miners/validators), monitoring &
  analytics (subnet health, emissions, rankings, consensus anomalies),
  testnet explorers/debugging, deployment automation, docs/AI assistants,
  performance evaluation. YumaLab = testing framework + consensus analytics.
- Deliverables (all tracks): project overview & track selection; open-source
  GitHub repo with setup instructions + technical docs; functional prototype;
  demo video / live walkthrough; short pitch deck or written summary with
  go-to-market. Testnet deployment + NetUID is Track 1 only.
- Eligibility: worldwide, 18+, team 1-5, one team/project per participant.
- Pre-existing projects only with disclosure; judges score new work only.
- Payout: on-chain USDC within 30 days of winner announcement, subject to
  standard KYC/sanctions verification; recipient supplies wallet address.
  => No KYC/wallet needed to build or submit; KYC only at payout. Fits $0 rule.
- Prize split Track 2 ($3,000 = $1,500 / $1,000 + 5 x $100 community):
  corroborated by TAO Daily + multiple listings; the HackQuest page text
  fetched did not render the per-track prize table, so treat split as
  corroborated-but-not-on-page-verified.

## Deadline conflict — use the safe date
- HackQuest page header: 27 Nov 2026 – 19 Jan 2027; rosters lock
  19 Jan 2027 23:59 (UTC+8).
- Federation / TAO Daily / listings: runs to 12 Jan 2027; final submission
  11-12 Jan 2027 23:59 (UTC+8); rewards announced 19 Jan 2027 (which likely
  explains the HackQuest header date).
- DECISION: submit by 12 Jan 2027 22:59 WIB (= 23:59 UTC+8). Do not rely on 19 Jan.

## Checkpoints / late entry
- Checkpoint 1 (proposal): ~1-6 Dec 2026 (one listing: 30 Nov-9 Dec) — passed.
- Checkpoint 2 (working prototype): ~14-22 Dec 2026 (one listing: 13-22 Dec)
  — OPEN NOW (16 Dec). Holiday break ~23 Dec-3 Jan.
- No explicit late-entry ban or checkpoint-miss penalty found in sources
  checked; registration listed as closing 12 Jan. Not guaranteed — submit the
  Checkpoint-2 prototype ASAP and ask organizers in Discord if CP1 was missed.

## Judging criteria (two versions — prepare for both)
- HackQuest page overall criteria: market relevance 15%, incentive mechanism
  30%, suitability for Bittensor 10%, technical execution 25%, scalability/
  sustainability 10%, go-to-market 10% — with a note to check the Judging page
  for per-track criteria.
- Track-2-specific criteria reported by listings: problem relevance 10%,
  practical utility 25%, technical execution 25%, originality 10%, developer
  experience 15%, interoperability 15%.
- Pitch therefore covers: utility + DX + interop AND incentive-mechanism
  soundness + go-to-market.

## Competition seen (differentiation)
Several Track 2 subnet-health dashboards / cost observatories already public.
YumaLab deliberately avoids another dashboard: it is an offline
incentive-mechanism simulator + weight-copying/concentration analytics
(testing-framework category), zero-dependency, keyless.
