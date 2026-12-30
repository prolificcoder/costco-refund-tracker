# Costco refund tracker

A Claude skill that finds Costco items you bought just before they went on sale, so you can ask for the difference back at the returns counter.

> **You need a paid Claude plan (Pro or higher) for the full tracker and phone alerts.** Free covers only a manual check in a chat. Pro was $20 a month, or $200 a year, in December 2026: see [current pricing](https://claude.com/pricing).

## What you lose without a paid plan

| | Free | Pro or higher |
|---|---|---|
| Upload a receipt in a chat and check it against the current sale | Yes, within Free usage limits | Yes |
| Private tracker page that saves your receipts | No | Yes |
| Automatic sale check twice a week | No | Yes |
| Phone alerts when there is money to claim | No | Yes |
| Reminder before a claim runs out | No | Yes |

On Free, keep your receipts and remember to check them yourself whenever a new sale starts.

If you stop paying, expect the automatic checks and alerts to stop. Claude's help pages don't say what happens to receipts saved on the page, so copy what you need first.

## Install the skill

1. Download `costco-refund-tracker.zip` from the [latest release](../../releases/latest).
2. On claude.ai, open Settings > Capabilities and turn on code execution and file creation.
3. Go to [claude.ai/plugins](https://claude.ai/plugins), choose Add, then Upload plugin, and pick the ZIP. If your sidebar says Customize instead, go to Customize > Skills, click +, and upload it there.
4. Check that the skill is switched on.

In Claude Code, copy the `costco-refund-tracker` folder into `~/.claude/skills/` instead.

**On Free, stop here.** Upload a receipt in a chat and ask, "Is anything on this on sale now?"

## Set up the tracker and alerts (paid plan)

You need a computer once, for setup. After that the checks run in Claude's cloud, so the computer can be off.

**On your computer**

1. Install the skill in Claude Code, signed in to your Claude account.
2. Ask: "Set up the Costco refund tracker with phone alerts." Claude creates your private page and the scheduled check, and gives you the page link.
3. In Claude Code, run `/config` and turn on "Push when Claude decides".
4. Let the check load new sales. At [claude.ai/code/routines](https://claude.ai/code/routines), open the task and choose Edit. Click the cloud environment name, then its settings icon. Under Network access choose Limited, add `www.costcoinsider.com` to Allowed domains, keep "Allow package managers" checked, and save. If you skip this, you'll need to add photos of each new sale yourself.

**On your phone**

1. Install the Claude app and sign in with the **same account** as on your computer.
2. Allow notifications for Claude. On iPhone, check that a Focus mode isn't hiding them. On Android, exempt Claude from battery optimization.
3. Open your tracker link in the phone's **web browser**, signed in to claude.ai, and bookmark it. Use the browser to add receipts: Claude's help pages list saved data and photo reading inside pages for web and desktop, not the phone app.

Then ask Claude to send a test alert, so you know it reaches your phone.

## Good to know

- Costco says requests must generally be made within 30 days of purchase, while the sale is running, and it can say no. See [Costco's policy](https://customerservice.costco.com/app/answers/detail/a_id/628).
- The included sale list covers December 21, 2026 to January 18, 2027. Later sales are loaded from [Costco Insider](https://www.costcoinsider.com/category/coupons/) or your own photos of the savings book.
- The refund calculation has been tested with made-up receipts. Reading real receipt photos has not been fully tested, so check the item numbers and amounts before you go.

This is an unofficial project. It is not affiliated with or endorsed by Costco, Costco Insider or Anthropic.
