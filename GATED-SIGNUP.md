# Gated signup — Lending Rate Beacon (personal blog)
- Goal: email + role before Telegram/Slack access, low friction, no Refactos branding

## Form fields
- First name: required, text
- Email: required, work email preferred, personal allowed flagged not blocked
- Role: required dropdown: Lending Operations / Capital Markets-Secondary / Loan Officer / Bank-Credit Union / IT-Fintech / Risk-Compliance / Servicing / Other
- Company: optional
- Location: optional city, state/country
- Channel preference: required checkboxes Telegram / Slack / Email only
- Consent: required checkbox "Email me the beacon and channel invite. Unsubscribe anytime."
- Honeypot hidden field + timestamp: spam control

## Workflow
1. Visitor submits form on personal blog
2. Double opt-in email: confirm address link, expires 48h
3. Confirmed row status=pending, Vijay notified by email
4. Vijay approves/rejects in sheet (status column)
5. Approved: send private Telegram invite link and/or Slack email invite + welcome email
6. Rejected/no-confirm 7 days: delete row
7. Unsubscribe: remove from email list, remove Telegram/Slack access manually, status=unsubscribed

## Tools, no hosting
- Form: Tally/Typeform/Google Form embedded in blog, responses to Google Sheet
- Email confirm/welcome: Buttondown/Resend/SES, SPF/DKIM/DMARC on personal domain
- Telegram: private channel, invite link only in approval email, rotate link monthly or on leak, bot posts daily brief
- Slack: invite by approved email only, guest/single-channel if plan allows
- Sheet columns: submitted_at,name,email,email_type(work/personal),role,company,location,channels,consent,confirmed_at,status,approved_at,invite_sent_at,notes

## Rules
- Never sell/share list, never add without consent, no borrower/client data in form
- Work-email flag is segmentation only, not rejection rule
- Privacy line under form: "Used only for beacon access and email. No sale, no spam, unsubscribe anytime."
- CAN-SPAM: unsubscribe link + physical/mailing address in every email

## Email templates
- Confirm subject: Confirm your Lending Rate Beacon access
- Confirm body: One click confirms [email]. Then approval and channel invite follow. Ignore if not you.
- Welcome subject: You're in — Lending Rate Beacon
- Welcome body: Telegram invite [link] / Slack invite sent to this email. Daily weekday brief, delayed public data, signal not prediction, not lock advice. Sources and attribution on blog.
