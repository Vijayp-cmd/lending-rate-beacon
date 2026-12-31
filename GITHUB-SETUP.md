# GitHub setup — step by step, bullets only

## A. Create account
- Go to https://github.com
- Click Sign up
- Enter email, password, username
- Verify email from inbox link
- Choose free plan

## B. Create repository
- Click + top right
- Click New repository
- Repository name: lending-rate-beacon
- Select Public (giveaway) or Private (test first)
- Do not tick Add README (package already has one)
- Click Create repository

## C. Upload package files (no git needed)
- Unzip lending-rate-beacon.zip on your PC
- Open the unzipped folder
- In GitHub repo click Add file
- Click Upload files
- Drag all files from inside the folder (not the folder itself)
- Include .github folder if drag allows, else see section D
- Scroll down, click Commit changes

## D. If .github workflow did not upload
- In repo click Add file -> Create new file
- File name type exactly: .github/workflows/beacon.yml
- Open beacon.yml from package in Notepad
- Copy all, paste into GitHub editor
- Click Commit changes

## E. Add secrets (tokens, never in code/chat)
- Telegram first: create channel Lending Rate Beacon
- Telegram: message @BotFather, /newbot, copy bot token privately
- Telegram channel settings: add bot as administrator
- GitHub repo: Settings tab
- Left menu: Secrets and variables -> Actions
- Click New repository secret
- Name: TELEGRAM_BOT_TOKEN, paste token, Add secret
- Repeat Name: TELEGRAM_CHAT_ID, value: @yourchannelname

## F. Run first test
- GitHub repo: Actions tab
- Click Lending Rate Beacon workflow
- Click Run workflow -> Run workflow
- Wait 1-2 minutes, refresh
- Green tick = success, red X = click run to read error line
- Check Telegram channel for beacon post
- Only then post LinkedIn launch draft

## G. Schedule behaviour
- Workflow runs weekdays 6:45 AM ET automatically
- Cron in file is UTC, adjust 1 hour at daylight-saving change
- Manual Run workflow works any time for testing
- Failed pull publishes nothing, check Actions log

## H. Update files later
- Edit file in repo, click pencil icon
- Make change, Commit changes
- Or re-upload changed file via Add file -> Upload files
- Never commit tokens, .env, or passwords

- Slack optional: create Slack app -> Incoming Webhooks -> add webhook to channel -> GitHub secret SLACK_WEBHOOK_URL; script skips if secret absent
