# Beacon setup — today checklist (Vijay steps only, one line each)


Your steps:
1. Telegram: create channel (name: Lending Rate Beacon), create bot via @BotFather, add bot as channel admin. Keep token private, never paste in chat.
3. GitHub: create repo `lending-rate-beacon`, push this folder.
5. GitHub Actions tab -> Lending Rate Beacon -> Run workflow. Confirm Telegram post + phone alert arrive.
6. Claude Desktop: add MCP config from README, restart, ask "get_rate_snapshot".
7. Post LinkedIn launch draft (LINKEDIN-LAUNCH.md) only after step 5 passes.

Fail rule: if pull fails, beacon.md says STALE/MISSING and nothing publishes. Never post stale as live.

- Slack optional: create Slack app -> Incoming Webhooks -> add webhook to channel -> GitHub secret SLACK_WEBHOOK_URL; script skips if secret absent
