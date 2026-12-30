---
name: costco-refund-tracker
description: Finds Costco purchases from the last 30 days that have since gone on sale, so the shopper can ask for the price difference back. Reads warehouse receipts from the shopper's own signed-in costco.com account, or from photos. Use whenever someone says "check my Costco refunds", shares a Costco receipt, asks whether something they bought at Costco is on sale now, mentions a Costco price adjustment, instant savings, manufacturer discount or savings book, or wants to be told when a new Costco sale starts.
---

# Costco refund tracker

Costco often refunds the difference when something goes on sale soon after it was bought. The shopper gives the item number at the returns counter.

## 1. Get the receipts

**Best: the shopper's Costco account.** With a browser tool, open costco.com and let them sign in themselves. Never ask for, type or store their password. Then read every warehouse receipt from the last 30 days as `references/costco-site.md` describes. Only read: don't order, request refunds or change the account.

**Otherwise: photos or screenshots.** Ask for closer ones if a digit is unclear, and never guess. Type the lines into a text file in the receipt's own layout.

Run `python3 scripts/parse_receipts.py receipts.json <date>=<file> ...`. Each receipt must add up to its subtotal; if not, find the missed line before going on.

## 2. Check every item in two places

The savings book is not the full list of Costco sales. Liquid I.V. was once $8 off on costco.com and missing from the book, and checking only the book missed it. So:

1. **costco.com:** look up every item number and write `site.json`, one entry per item, including those not found (`"found": false`). Details and traps are in `references/costco-site.md`.
2. **Savings book:** `assets/sale-2026-12-21.json` covers Dec 21, 2026 to Jan 18, 2027 only. For later sales, get page images from https://www.costcoinsider.com/category/coupons/ or the shopper, and record the offers matching their item numbers in the same format. Take the dates from the page footer. When one offer has several discounts, item numbers follow the order of the products.

Run `python3 scripts/find_refunds.py receipts.json site.json <book.json>`. Use its amounts and dates rather than working them out by hand.

## 3. Report

Lead with the total and a table: item, number, bought, paid, refund, claim by. Then say:

- **Couldn't check:** how many, and which. Never fold these into "no sale". The shopper can ask about them at the counter.
- **Lower price without a dated sale:** mention briefly; a refund is less likely.
- Which items they have already claimed isn't visible, so ask.

Bring the membership card and receipt to the warehouse where it was bought, while the sale is on and within 30 days of purchase. Costco can say no, so don't promise. Policy: https://customerservice.costco.com/app/answers/detail/a_id/628

If one of your sources failed or was skipped, say the check is incomplete.

## Sale alerts (optional, paid Claude plan)

If they want to know when to check, offer one scheduled notification. A cloud task can't use their Costco sign-in, so it only says that a new sale has started. With their OK, create it with `RemoteTrigger` from `assets/sale-alert-prompt.txt`, replacing `{{TIMEZONE}}`: Monday and Thursday mornings in their time zone, tools `WebSearch`, `ToolSearch` and `PushNotification`, no repository. They may get one reminder as well as the first alert. On their phone they need the Claude app, the same account, and notifications allowed.

Suggest checking once when a sale starts and again before a big purchase turns 30 days old.

## Privacy

Receipts show where and when someone shops. Keep them in temporary files, leave out member and card numbers, and never put purchase details in a web request other than the item-number lookups on costco.com.
