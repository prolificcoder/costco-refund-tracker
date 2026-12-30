# Reading costco.com

Written December 2026. If the page looks different, follow what is on screen.

## Receipts

Orders & Returns, then the **Warehouse** tab (`https://www.costco.com/myaccount/#/app/4900eb1f-0c10-4bd9-99c3-c59e6c1ecebf/ordersandpurchases`). It lists the last three months, with older periods in a menu. New receipts can take 24 hours to appear. **View Receipt** opens a dialog; read its text with:

```js
[...document.querySelectorAll('[role=dialog],.MuiDialog-root')].pop()?.innerText
```

Save the text to a temporary file per receipt, leaving out the member number, barcode and card lines.

## Price of an item

Open `https://www.costco.com/s?keyword=<item number>`. A match usually redirects to the product page. Allow a few seconds to load, then read:

```js
(()=>{const t=(document.querySelector('main')||document.body).innerText,g=r=>(t.match(r)||[])[0]||'';
return JSON.stringify({path:location.pathname,item:g(/Item\s+\d{3,}/),title:document.querySelector('h1')?.innerText,
warehouse:g(/Warehouse Price\s*\$\s*[\d,]+\s*\.?\s*\d*/),savings:g(/[^\n]*savings is valid[^\n]*/i),limit:g(/Limit \d+[^\n]*/i)})})()
```

Set `found` to true only when the page shows the same item number **and** the title fits the receipt name. Traps seen in practice:

- "We were not able to find a match" pages still show prices, for recommended products. Ignore them.
- A number can belong to an unrelated product. One search for a grocery item opened a kitchen sink.
- Clothing often stays on a results page with only an online price. That isn't the warehouse price: `found` is false.
- **Warehouse Price** is for the store selected at the top of the page, which may not be where the item was bought. The online price is usually higher and can't be used for a warehouse claim.

Look items up a few at a time in up to four tabs, and close the tabs you opened.
