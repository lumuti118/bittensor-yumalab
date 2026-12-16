"""Self-contained HTML report (no JS, no external assets) from an analysis dict."""
import html, json

def render_html(a: dict, title: str = "YumaLab report") -> str:
    rows = "".join(
        f"<tr><td>{i}</td><td>{s:.4%}</td><td><div class='bar' style='width:{max(1,s*100):.1f}%'></div></td></tr>"
        for i, s in enumerate(a["consensus"]["miner_shares"]))
    alerts = "".join(f"<li>{html.escape(x)}</li>" for x in a["alerts"]) or "<li>No alerts.</li>"
    copies = "".join(
        f"<tr><td>{c['suspected_copier']}</td><td>{c['copied_from']}</td><td>{c['cosine']}</td><td>{c['severity']}</td></tr>"
        for c in a["weight_copying_suspects"]) or "<tr><td colspan=4>None above threshold.</td></tr>"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{html.escape(title)}</title><style>
body{{font-family:system-ui,sans-serif;max-width:860px;margin:2rem auto;padding:0 1rem;line-height:1.5}}
.bar{{height:14px;background:#4f7cff;border-radius:3px}}table{{border-collapse:collapse;width:100%}}
td,th{{border-bottom:1px solid #ddd;padding:.4rem;text-align:left}}code{{background:#f2f2f2;padding:.1rem .3rem}}
</style></head><body><h1>{html.escape(title)}</h1>
<p>Subnet <code>{a['netuid']}</code> · block <code>{a['block']}</code> · source <code>{html.escape(str(a['source']))}</code><br>
{a['validators']} validators · {a['miners']} miners · total stake {a['total_stake']} ·
stake HHI {a['stake_hhi']} · Gini {a['stake_gini']} · top validator {a['top_validator_share']:.1%}</p>
<h2>Alerts</h2><ul>{alerts}</ul>
<h2>Consensus miner shares (simulated, kappa={a['consensus']['kappa']})</h2>
<table><tr><th>Miner idx</th><th>Share</th><th></th></tr>{rows}</table>
<h2>Weight-copying review queue</h2>
<table><tr><th>Suspected copier</th><th>Copied from</th><th>Cosine</th><th>Severity</th></tr>{copies}</table>
<p><small>YumaLab is an offline design/testing approximation, not subtensor itself.
Cosine similarity is a review signal, not proof of copying.</small></p>
<details><summary>Raw JSON</summary><pre>{html.escape(json.dumps(a, indent=2))}</pre></details>
</body></html>"""
