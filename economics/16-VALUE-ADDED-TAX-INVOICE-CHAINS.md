---
maxim_schema: maxim.frontmatter.v1
id: maxim:economics:value-added-tax-invoice-chains
kind: guide
module: economics
section: economics
title: "Value-Added Taxes and Invoice Chains"
status: in-review
source_custody: partial
current_path: economics/16-VALUE-ADDED-TAX-INVOICE-CHAINS.md
canonical_path: economics/16-VALUE-ADDED-TAX-INVOICE-CHAINS.md
---
# 16 — Value-Added Taxes and Invoice Chains

## The Big Picture

```
Supplier -> retailer -> final buyer
  invoice    invoice
   tax    ->  tax less eligible credit
```

A value-added tax (VAT) collects tax in stages as goods or services move through a supply chain. Under the invoice-credit method, a registered seller charges output VAT and documents it on an invoice. A registered buyer may use eligible VAT on its purchases as an input credit against the VAT it charges on its own sales. [@r3OecdVat, chapter 1]

| Stage in a simplified chain | Net payment at an illustrative 10% rate |
| --- | ---: |
| Supplier sells for 100 before tax, with no input credit | 10 |
| Retailer sells for 150 before tax and claims the 10 input credit | 5 |
| Total collected | 15 |

## Follow both invoices

The retailer pays 110 to the supplier and charges the final buyer 165. Its output VAT is 15 and its eligible input credit is 10, so it remits 5. With the first seller's 10, the authority collects 15 across the two businesses. The invoice is evidence of tax charged on a particular purchase. Credit eligibility and invoice requirements come from the applicable system. [@r3OecdVat, invoice-credit method]

The example assumes taxable supplies, an eligible credit, and no other transactions. Exemptions and restrictions on credits can change the result. The remittance calculation also answers a different question from how prices adjust and who ultimately bears the tax. [@r3OecdVat]

See also [tax incidence and the payroll tax](15-TAX-INCIDENCE-PAYROLL-TAX.md).
