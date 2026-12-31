#!/usr/bin/env python3
"""Post beacon brief to Slack incoming webhook. Env: SLACK_WEBHOOK_URL. Skips if unset. Dry-run: --dry-run"""
import os,sys,json,urllib.request,pathlib,re
text=pathlib.Path(__file__).with_name('beacon.md').read_text()
m=re.search(r'## Telegram Daily Beacon \(draft\)\n\n((?:> .*\n?)+)',text)
msg='\n'.join(l[2:] for l in m.group(1).strip().splitlines()) if m else 'Lending Rate Beacon: see beacon.md'
if '--dry-run' in sys.argv or not os.getenv('SLACK_WEBHOOK_URL'):
    print('[slack dry-run/skip]',msg); raise SystemExit
req=urllib.request.Request(os.environ['SLACK_WEBHOOK_URL'],data=json.dumps({'text':msg}).encode(),headers={'Content-Type':'application/json'})
print(urllib.request.urlopen(req,timeout=15).read().decode())
