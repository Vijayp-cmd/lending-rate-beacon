# Lending Rate Beacon

Signal, not prediction. Tracks CPI/core PCE -> policy expectations -> yields/real yield/breakeven -> mortgage-Treasury spread -> operations impact (locks, fallout, renegotiation, capacity).

## Run
```bash
python3 beacon_pull.py        # pulls 14 FRED series direct, writes beacon.json + beacon.md
python3 post_telegram.py --dry-run
python3 rate_tracker_mcp.py   # MCP stdio server for Claude Desktop
```
No API key. Python 3 stdlib only (curl fallback if urllib blocked by proxy).

## MCP (Claude Desktop config)
```json
{"mcpServers":{"lending-rate-beacon":{"command":"python3","args":["/absolute/path/rate_tracker_mcp.py"]}}}
```
Tools: get_rate_snapshot, ops_impact_brief, explain_pressure_chain.

## Automation

## Disclaimer
Public data, delayed, mixed as-of dates shown on every post. Not live, not a prediction, not lock advice. Sources: FRED series MORTGAGE30US/MORTGAGE15US (Freddie Mac PMMS), DGS10/DGS2/DFII10/T10YIE, CPIAUCSL/CPILFESL (BLS), PCEPILFE (BEA), SOFR, DPRIME, DFEDTARU, UNRATE, ICSA. Exact raw CSV URLs in beacon.md.

- Slack optional: create Slack app -> Incoming Webhooks -> add webhook to channel -> GitHub secret SLACK_WEBHOOK_URL; script skips if secret absent
