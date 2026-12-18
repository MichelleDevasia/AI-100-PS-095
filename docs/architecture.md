# Command processing and account history

## Data flow

```mermaid
flowchart TD
    A[Command file and input files] --> B[Parse and validate]
    B --> C[Registration and dated ownership]
    B --> D[Expenses and readings]
    C --> E[Monthly allocation]
    D --> E
    E --> F[Bill calculation]
    F --> G[Flat ledger]
    B --> H[Payments and advances]
    H --> G
    G --> I[Escalation and resale decisions]
    I -->|New fees and events| G
    G --> J[Reports]
    D --> J
```

## Records and interfaces

| Module | Inputs | Result |
|---|---|---|
| registration | Owner ID and name, flat ID, tower, floor, area, bedrooms, meter, covered/open slots | Flat register with dated owner, occupancy, resident count and complaint history |
| allocation | Month, flat snapshots, shortage flag, itemized expense totals, consecutive meter readings | Per-flat shares with numerator, denominator and source reference |
| billing | Shares, effective rates, annual collection, occupancy and credits | Dated bill, line items, rounding adjustment and amount due |
| payments | Timestamped receipt, open items and prepaid schedule | Interest posting, receipt splits and unused credit |
| escalation | Unpaid monthly items and prior events | Dated status changes, amenity flags and legal fee postings |
| settlement | Flat account, transfer and certificate timestamps | Settlement quote, certificate decision and ownership history |
| reports | Ledger, expense records and reporting period | Printable statements and event history |

Use a stable flat ID across transfers. Each ledger entry records its effective time, flat, kind, amount, source and linked bill or payment. Keep prior owner references on historical bills. Store currency as Decimal constructed from strings.

## Processing sequence

1. Parse commands in the entry point. Validate references and effective dates before posting. Report file and row for invalid records. Do not silently overwrite a bill for the same flat and month.
2. Build the month snapshot from dated declarations and monthly inputs. Determine eligible sets once per expense. Report a nonzero expense with no eligible flats for review.
3. Generate charges and apply credits. Keep the prior balance separate so an unpaid item never becomes a second principal posting.
4. Accrue interest through each applicable event once. Apply receipts, recalculate status and record transitions. Evaluate transfers and certificates at their actual timestamps.
5. Render reports from recorded entries. Reprinting must leave balances unchanged.

## Week 2 decisions

Confirm command syntax, event ordering for tied timestamps, treatment of missing readings, mid-month occupancy changes, annual collection period and rounding of shared remainders. Confirm whether lift expenses are tower-specific. Keep security and housekeeping as society expenses pending any explicit recharge rule.
