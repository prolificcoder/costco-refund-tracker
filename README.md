# Costco refund tracker

A Claude skill that finds things you bought at Costco in the last 30 days that have since gone on sale, so you can ask for the difference back at the returns counter.

Sign in to Costco, say **"check my Costco refunds"**, and get a list with item numbers, amounts and claim-by dates.

## How it works

1. You sign in to costco.com yourself, in a browser Claude can use. Claude never needs your password.
2. Claude reads your warehouse receipts from the last 30 days. It only reads: it doesn't order anything or change your account.
3. It looks up every item in **two** places: costco.com and the monthly savings book. Neither has every sale.
4. You get refunds to claim now, plus a list of anything it **couldn't check**.

No browser tool? Upload photos or screenshots of your receipts instead.

## What you need

> **Checking through your Costco sign-in works best in Claude Code or another Claude app that can control a browser, on a computer. Claude Code needs a paid plan (Pro or higher).** Pro was $20 a month, or $200 a year, in December 2026: see [current pricing](https://claude.com/pricing).

| | Free | Pro or higher |
|---|---|---|
| Check receipt photos in a chat | Yes, within Free usage limits | Yes |
| Read receipts from your Costco account in Claude Code | No | Yes |
| Phone alert when a new Costco sale starts | No | Yes |

A chat without a browser may not be able to look up prices on costco.com. If so, it can only use the savings book and will miss some sales.

## Install

1. Download `costco-refund-tracker.zip` from the [latest release](../../releases/latest).
2. On claude.ai, open Settings > Capabilities and turn on code execution and file creation.
3. Go to [claude.ai/plugins](https://claude.ai/plugins), choose Add, then Upload plugin, and pick the ZIP. If your sidebar says Customize instead, go to Customize > Skills, click +, and upload it there.
4. Check that the skill is switched on.

In Claude Code, you can copy the `costco-refund-tracker` folder into `~/.claude/skills/` instead.

## Phone alerts (optional, paid plan)

**On your computer:** in Claude Code, ask "Tell me when a new Costco sale starts." Then run `/config` and turn on "Push when Claude decides". The alert runs in Claude's cloud, so your computer can be off.

**On your phone:** install the Claude app, sign in with the **same account**, and allow notifications. On iPhone, check that a Focus mode isn't hiding them. On Android, exempt Claude from battery optimization.

The alert only says that a sale has started. It can't sign in to Costco, so do the check on your computer.

## Good to know

- Costco says requests must generally be made within 30 days of purchase, while the sale is running, and it can say no. See [Costco's policy](https://customerservice.costco.com/app/answers/detail/a_id/628).
- Many fresh foods and clothes aren't on costco.com with a warehouse price, so expect a sizable "couldn't check" list. Store-only markdowns won't show up either.
- Claude can't see which refunds you've already claimed.
- The included savings book covers December 21, 2026 to January 18, 2027. Claude looks up later ones.
- Costco can change its website at any time, which may break the lookup.

This is an unofficial project. It is not affiliated with or endorsed by Costco or Anthropic.
