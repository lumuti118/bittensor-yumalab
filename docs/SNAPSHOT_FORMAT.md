# Snapshot format

```json
{
  "netuid": 999, "block": 0, "source": "synthetic-sample",
  "miners":     [{"uid": 0, "hotkey": "5...", "immune": true}],
  "validators": [{"uid": 0, "hotkey": "5...", "stake": 4200.0,
                  "weights": [0.3, 0.2, "... one weight per miner, same order ..."]}]
}
```

Rules enforced on load: every validator's `weights` length equals the miner
count; stake is non-negative. Weights need not sum to 1.

## Exporting a real snapshot (sketch, not shipped in v0.1)

With the Bittensor SDK on any machine (read-only, no wallet needed for a
metagraph sync): sync the metagraph for your netuid, then dump validator
stake + `W` rows and miner uids/immunity into the shape above. YumaLab itself
never touches the network or a key — the export step is yours, so the tool
stays safe to run in CI on untrusted snapshots.
