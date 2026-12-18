# PS-095 design and business rule register

The association needs a reproducible monthly account for each flat. A committee member should be able to trace a bill line back to a rate, a meter reading or a share of an expense, then follow every payment through to resale.

## Rule index

| ID | Decision | Design owner |
|---|---|---|
| BR-01 | Maintenance and full-month vacancy | Maxine |
| BR-02 | Sinking fund and tenant surcharge | Maxine |
| BR-03 | Metered, per-head and tanker water | Maxine |
| BR-04 | Electricity and generator diesel | Maxine |
| BR-05 | Lift AMC eligibility | Maxine |
| BR-06 | Parking entitlements and complaints | Melwin |
| BR-07 | Both GST thresholds and taxable base | Melwin |
| BR-08 | Due dates, daily interest and payment order | Melwin |
| BR-09 | Defaulter states, suspension and legal fees | Melwin |
| BR-10 | Twelve-month maintenance advance | Michelle |
| BR-11 | Resale liability and certificate decision | Michelle |
| BR-12 | Rounding, small bills and surplus credit | Michelle |

Read the detailed rules for [registration and allocation](business_rules/registration_allocation.md), [billing and collections](business_rules/billing_payments.md) and [settlement and reporting](business_rules/settlement_reporting.md).

## Worked monthly allocation

Assume three flats, no parking complaints and no GST. The common electricity expense is Rs 600, diesel Rs 300, lift AMC Rs 400 and a shortage requires a Rs 600 tanker. A and B are occupied. C is vacant throughout the month.

| Flat | Area (sq ft) | Floor | Electricity | Diesel | Lift | Tanker |
|---|---:|---:|---:|---:|---:|---:|
| A, owner | 1,000 | 0 | 200 | 100 | 0 | 300 |
| B, tenant | 1,200 | 1 | 240 | 120 | 200 | 300 |
| C, vacant | 800 | 2 | 160 | 80 | 200 | 0 |
| Total | 3,000 | | 600 | 300 | 400 | 600 |

B uses 40% of the area basis and half of each eligible flat count. With two unmetered residents and no parking, B owes Rs 4,200 maintenance + 600 sinking fund + 420 tenant charge + 300 water + 860 shared costs = **Rs 6,380**. C owes Rs 1,400 maintenance and the full Rs 400 sinking fund before shared costs.

## Verification strategy

Convert the eight named scenarios in `tests/` into executable assertions as modules arrive. Add reconciliation checks for allocated expenses, receipt splits and balances before and after transfers. Exercise 60 flats across two towers, 12 months, 500 payments and three transfers. Compare every line and total for the eight visible months, using the same rules for the four hidden months.

Week 2 samples must establish file layouts, ordering, date conventions and exact output formatting. Keep fixture-specific values out of the calculation logic. Mid-month AGM proration and solar credits are deferred.
