#!/usr/bin/env python3
"""Post beacon.md Telegram draft to channel. Env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID (@channel or numeric). Dry-run if --dry-run."""
import os, sys, json, urllib.request, pathlib
text = pathlib.Path(__file__).with_name("beacon.md").read_text()
draft = text.split("## Telegram Daily Beacon (draft)")[1].split("## X")[0].replace("> ","").strip()
draft += "\n\nPublic delayed data (FRED/Freddie Mac/BLS/BEA), as-of dates shown. Signal, not prediction, not lock advice."
if "--dry-run" in sys.argv or not os.getenv("TELEGRAM_BOT_TOKEN"):
    print(draft); print("\n[dry-run: no token or --dry-run]"); raise SystemExit(0)
data = json.dumps({"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": draft}).encode()
req = urllib.request.Request(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage", data=data, headers={"Content-Type":"application/json"})
print(urllib.request.urlopen(req, timeout=20).read().decode())
