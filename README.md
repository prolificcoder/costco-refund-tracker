# Costco refund tracker

A Claude skill that finds Costco items you bought just before they went on sale, so you can ask for the difference back at the returns counter.

## What it does

- **Quick check:** upload a receipt in a Claude chat. Claude lists what is on sale now, how much to ask for, and the last day to claim.
- **Full tracker:** Claude sets up your own private page that saves receipts, plus a twice-weekly check that sends alerts to your phone. This needs a paid Claude plan and the scheduled task tools in Claude Code.

## Install

1. Download `costco-refund-tracker.skill` from the [latest release](../../releases/latest).
2. Upload it on claude.ai where you manage your skills.

In Claude Code, you can instead copy the `costco-refund-tracker` folder into `~/.claude/skills/`.

Then upload a receipt and ask, "Is anything on this on sale now?"

## Good to know

- Costco says requests must generally be made within 30 days of purchase, while the sale is running, and it can say no. See [Costco's policy](https://customerservice.costco.com/app/answers/detail/a_id/628).
- The included sale list covers December 21, 2026 to January 18, 2027. Later sales are loaded from [Costco Insider](https://www.costcoinsider.com/category/coupons/) or your own photos of the savings book.
- The refund calculation has been tested with made-up receipts. Reading real receipt photos has not been fully tested, so check the item numbers and amounts before you go.

This is an unofficial project. It is not affiliated with or endorsed by Costco, Costco Insider or Anthropic.
