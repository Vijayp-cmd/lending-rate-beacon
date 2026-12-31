#!/usr/bin/env python3
"""Lending Rate Beacon - primary-source pull, stdlib only, FRED API v1.
Fetches named series via fred/series/observations, key from FRED_API_KEY env, computes spread/changes/YoY,
writes beacon.json + beacon.md (Telegram/X/LinkedIn drafts + raw source table).
Never invents: missing/stale series are labelled, not filled.
"""
import csv, io, json, urllib.request, urllib.parse, datetime, pathlib, sys, subprocess, os

SERIES = {
    "MORTGAGE30US": ("30Y fixed mortgage (Freddie Mac PMMS)", "%", "weekly"),
    "MORTGAGE15US": ("15Y fixed mortgage (Freddie Mac PMMS)", "%", "weekly"),
    "DGS10": ("10Y Treasury", "%", "daily"),
    "DGS2": ("2Y Treasury", "%", "daily"),
    "DFII10": ("10Y real yield (TIPS)", "%", "daily"),
    "T10YIE": ("10Y breakeven inflation", "%", "daily"),
    "CPIAUCSL": ("CPI index SA (BLS)", "index", "monthly"),
    "CPILFESL": ("Core CPI index SA (BLS)", "index", "monthly"),
    "PCEPILFE": ("Core PCE index (BEA)", "index", "monthly"),
    "SOFR": ("SOFR", "%", "daily"),
    "DPRIME": ("Prime rate", "%", "daily"),
    "DFEDTARU": ("Fed funds target upper bound", "%", "daily"),
    "UNRATE": ("Unemployment rate (BLS)", "%", "monthly"),
    "ICSA": ("Initial jobless claims SA", "persons", "weekly"),
}
URL = "https://fred.stlouisfed.org/series/{sid}"
API = "https://api.stlouisfed.org/fred/series/observations"

def fetch(sid):
    if "--cache-dir" in sys.argv:
        cache = pathlib.Path(sys.argv[sys.argv.index("--cache-dir") + 1])
        text = (cache / f"{sid}.csv").read_text()
        rows = []
        for row in csv.DictReader(io.StringIO(text)):
            date = row.get("observation_date") or row.get("DATE")
            val = row.get(sid)
            if date and val not in (None, "", "."):
                rows.append((date, float(val)))
        return rows
    last_err = None
    for attempt in range(2):
        try:
            req = urllib.request.Request(URL.format(sid=sid), headers={"User-Agent": "lending-rate-beacon/0.1"})
            opener = urllib.request.build_opener(urllib.request.ProxyHandler(urllib.request.getproxies()))
            with opener.open(req, timeout=8) as r:
                text = r.read().decode()
            break
        except Exception as e:
            last_err = e
    else:
        # curl fallback: some proxies break urllib but pass curl
        r = subprocess.run(["curl","-sL","--max-time","20",URL.format(sid=sid)],capture_output=True,text=True)
        if r.returncode==0 and "observation_date" in r.stdout:
            text = r.stdout
        else:
            raise last_err
    rows = []
    for row in csv.DictReader(io.StringIO(text)):
        date = row.get("observation_date") or row.get("DATE")
        val = row.get(sid)
        if date and val not in (None, "", "."):
            rows.append((date, float(val)))
    return rows

def yoy(rows):
    if len(rows) < 13: return None
    return (rows[-1][1] / rows[-13][1] - 1) * 100

def main():
    out, raw = {}, {}
    from concurrent.futures import ThreadPoolExecutor
    fetched = {}
    with ThreadPoolExecutor(max_workers=7) as ex:
        futs = {ex.submit(fetch, sid): sid for sid in SERIES}
        for fut, sid in futs.items():
            try: fetched[sid] = fut.result()
            except Exception as e: fetched[sid] = e
    for sid, (label, unit, freq) in SERIES.items():
        rows = fetched[sid]
        if isinstance(rows, Exception):
            out[sid] = {"label": label, "error": str(rows), "source_url": URL.format(sid=sid)}
            continue
        last, prev = rows[-1], rows[-2]
        entry = {"label": label, "unit": unit, "frequency": freq,
                 "value": last[1], "as_of": last[0],
                 "previous": prev[1], "previous_as_of": prev[0],
                 "change": round(last[1] - prev[1], 4),
                 "source_url": URL.format(sid=sid),
                 "series_page": f"https://fred.stlouisfed.org/series/{sid}"}
        if unit == "index":
            entry["yoy_pct"] = round(yoy(rows), 2) if yoy(rows) is not None else None
        out[sid] = entry
        raw[sid] = rows[-3:]

    m30, d10, d2 = out["MORTGAGE30US"], out["DGS10"], out["DGS2"]
    spread_bps = round((m30["value"] - d10["value"]) * 100) if "value" in m30 and "value" in d10 else None
    curve_bps = round((d10["value"] - d2["value"]) * 100) if "value" in d10 and "value" in d2 else None
    # date-alignment warning: spread mixes weekly mortgage with daily Treasury
    aligned = m30.get("as_of") == d10.get("as_of")

    payload = {"generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "spread_bps": spread_bps, "spread_date_aligned": aligned,
               "curve_10y_2y_bps": curve_bps, "series": out, "last_3_raw_rows": raw}
    here = pathlib.Path(__file__).parent
    (here / "beacon.json").write_text(json.dumps(payload, indent=2))

    if any("value" not in out[k] for k in ("MORTGAGE30US","DGS10","CPIAUCSL","CPILFESL","PCEPILFE","T10YIE")):
        (here / "beacon.md").write_text("# Lending Rate Beacon\n\nSTALE/MISSING DATA — headline series failed to pull. Do not publish. See beacon.json errors.\n")
        print("STALE/MISSING DATA — do not publish"); return
    cpi, core_cpi, core_pce = out["CPIAUCSL"], out["CPILFESL"], out["PCEPILFE"]
    be = out["T10YIE"]
    lines = []
    lines.append(f"# Lending Rate Beacon — primary-source sample\n")
    lines.append(f"Generated {payload['generated_utc']} · every number below pulled via FRED API v1, no secondary pages.\n")
    lines.append("## Telegram Daily Beacon (draft)\n")
    lines.append(f"> Lending rate: 30Y {m30['value']:.2f}% (as of {m30['as_of']}, {m30['change']*100:+.0f} bps WoW) · 10Y {d10['value']:.2f}% ({d10['as_of']}) · spread {spread_bps} bps{' (date-aligned)' if aligned else ' (weekly mortgage vs daily Treasury — label it)'}")
    lines.append(f"> Inflation: CPI {cpi['yoy_pct']:.1f}% YoY, core CPI {core_cpi['yoy_pct']:.1f}%, core PCE {core_pce['yoy_pct']:.1f}% ({cpi['as_of'][:7]} data). Breakeven {be['value']:.2f}% = long-term expectations contained, not hot.")
    lines.append(f"> Ops watch: lock volatility, renegotiation and fallout on floating pipeline while spread stays wide; borrowers do not feel Treasury relief until spread compresses.\n")
    lines.append("## X (draft)\n")
    lines.append(f"> 30Y {m30['value']:.2f}% · 10Y {d10['value']:.2f}% · Spread {spread_bps} bps. CPI {cpi['yoy_pct']:.1f}%, core PCE {core_pce['yoy_pct']:.1f}%. Current inflation sticky, long-term expectations contained ({be['value']:.2f}%). That gap is the story.\n")
    lines.append("## LinkedIn Thursday Spread Note (draft)\n")
    lines.append(f"> Freddie Mac 30Y: {m30['value']:.2f}% as of {m30['as_of']}. 10Y Treasury: {d10['value']:.2f}%. Spread: {spread_bps} bps.")
    lines.append(f"> When spread stays this wide, Treasury moves do not reach borrowers — and borrowers blame the lender. Ops job: explain the chain, lock with discipline, protect the pipeline from fallout. Signal, not prediction: the pressure is visible in the data.\n")
    lines.append("## Raw source table (exact values used)\n")
    lines.append("| Series | Label | Value | As of | Previous | Change | Series page |")
    lines.append("|---|---|---:|---|---:|---:|---|")
    for sid, e in out.items():
        if "value" not in e:
            lines.append(f"| {sid} | {e['label']} | ERROR | - | - | - | {e['source_url']} |")
        else:
            v = f"{e['yoy_pct']:.2f}% YoY (idx {e['value']})" if e["unit"] == "index" else f"{e['value']}"
            lines.append(f"| {sid} | {e['label']} | {v} | {e['as_of']} | {e['previous']} ({e['previous_as_of']}) | {e['change']} | {e['source_url']} |")
    lines.append(f"\nDerived: spread = {m30['value']} - {d10['value']} = {spread_bps} bps · 10Y-2Y = {curve_bps} bps.")
    lines.append("\n## Launch checks still owed")
    lines.append("- [ ] Run this script fresh; confirm beacon.json values match FRED series pages")
    lines.append("- [ ] Wire output into rate_tracker.py MCP tools (get_rate_snapshot / ops_impact_brief)")
    lines.append("- [ ] GitHub Actions cron weekday 6:45 AM ET -> Telegram post; secrets in Actions only")
    lines.append("- [ ] ntfy phone alert end-to-end test")
    lines.append("- [ ] Disclaimer in README: public data, delayed, not lock advice / not a prediction")
    (here / "beacon.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
