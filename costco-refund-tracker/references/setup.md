# Setting up the full tracker

Needs a paid Claude plan, the claude-artifacts tools (`publish_files`, `declare_capabilities`, `db_write_files`) and `RemoteTrigger` for the scheduled check. If the artifact tools are missing, offer the quick check instead. If only `RemoteTrigger` is missing, set up the page and explain there will be no phone alerts.

## 1. Publish the page

Read the artifact guide's `pages` topic and call `describe_capabilities`. Publish `assets/tracker.html` as `index.html`, titled "Costco refund tracker", icon "receipt". It starts private; leave it that way.

Declare these capabilities:

```json
{"db":{"rules":[
  {"path":"receipts","read":"interact","write":"interact"},
  {"path":"books","read":"interact","write":"interact"},
  {"path":"alerts","read":"interact","write":"admin"}]},
 "sample":{"images":true}}
```

`sample` lets the page ask Claude to read receipt photos. `db` stores the data. It was built on runtime contract 0.2.114; use what `describe_capabilities` says if the format has changed.

## 2. Load the current sale

Write one document at `books/<sale start date>`. If today is on or before Jan 18, 2027, use `assets/sale-2026-12-21.json` as `books/2026-12-21`. Otherwise load the current book as SKILL.md describes.

## 3. Create the scheduled check

Ask before creating it, and confirm the time and time zone. Twice a week is enough: suggest Monday and Thursday mornings.

Build the prompt: `python3 scripts/build_prompt.py <page slug> <time zone, such as America/New_York>`

Create it with `RemoteTrigger`:
- cron with the person's own zone, for example `CRON_TZ=America/New_York 12 8 * * 1,4`
- attach only the connector whose URL is `https://api.anthropic.com/v1/pages/mcp`; it needs no others and no repository
- allowed tools: Bash, Read, Write, Edit, Glob, Grep, WebFetch, ToolSearch, PushNotification, and `mcp__claude-artifacts__` db_list, db_get, db_write, db_write_files

## 4. What the person has to do

- On the computer, run `/config` in Claude Code and turn on "Push when Claude decides". The computer can be off once setup is done.
- On the phone, install the Claude app, sign in with the same account, and allow notifications. On iPhone, check Focus modes; on Android, exempt Claude from battery optimization.
- Open the page link in the phone's web browser, signed in to claude.ai, and bookmark it. Saved data and photo reading inside pages are documented for web and desktop, not the phone app.
- Allow `www.costcoinsider.com` in the network settings of the environment the task uses. It is blocked by default. Without it, new sales won't load by themselves; the task warns them, and they can add photos under "Add sale pages yourself" on the page.

## 5. Test it

Offer a test. With their OK, add a receipt clearly named "TEST (not a real purchase)" using an item number from the live sale and a purchase date shortly before the sale began, run the task, and read its log. Then delete the test receipt and its `alerts` records. The log shows that a push was requested, not that it arrived, so ask.

Finish with the page link and tell them to open it in their phone's browser and add each new receipt.
