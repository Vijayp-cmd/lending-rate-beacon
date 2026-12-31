#!/usr/bin/env python3
"""Minimal MCP stdio server (JSON-RPC). Tools: get_rate_snapshot, ops_impact_brief, explain_pressure_chain.
Reads beacon.json beside this file; run beacon_pull.py first for fresh data. No API key."""
import json, sys, pathlib
HERE = pathlib.Path(__file__).parent
def load(): return json.loads((HERE/"beacon.json").read_text())
TOOLS=[{"name":"get_rate_snapshot","description":"Latest lending rate snapshot with as-of dates and sources","inputSchema":{"type":"object","properties":{}}},
{"name":"ops_impact_brief","description":"Operations impact brief from latest snapshot","inputSchema":{"type":"object","properties":{}}},
{"name":"explain_pressure_chain","description":"CPI to yields to spread to ops chain, no prediction","inputSchema":{"type":"object","properties":{}}}]
def call(name):
    d=load(); s=d["series"]
    if name=="get_rate_snapshot": return json.dumps(d,indent=2)
    if name=="ops_impact_brief":
        return (f"30Y {s['MORTGAGE30US']['value']:.2f}% as of {s['MORTGAGE30US']['as_of']}; 10Y {s['DGS10']['value']:.2f}% as of {s['DGS10']['as_of']}; "
                f"spread {d['spread_bps']} bps. Ops: lock volatility, renegotiation, fallout while spread wide; Treasury relief does not reach borrowers until spread compresses. Delayed public data, not lock advice.")
    return "Chain: CPI/core PCE (sticky current inflation) -> policy expectations -> 2Y/10Y + real yield -> breakeven (expected inflation, contained near 2% is not hot) -> mortgage-Treasury spread -> borrower rate -> lock/fallout/capacity. Signal, not prediction."
for line in sys.stdin:
    if not line.strip(): continue
    m=json.loads(line); mid=m.get("id"); method=m.get("method")
    if method=="initialize": result={"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"serverInfo":{"name":"lending-rate-beacon","version":"0.1"}}
    elif method=="tools/list": result={"tools":TOOLS}
    elif method=="tools/call": result={"content":[{"type":"text","text":call(m["params"]["name"])}]}
    elif method=="ping": result={}
    else: continue
    if mid is not None: print(json.dumps({"jsonrpc":"2.0","id":mid,"result":result}),flush=True)
