# Billing and collections

Design draft for Melwin Thomas to review.

## BR-06 Parking

Monthly parking equals Rs 500 per covered slot plus Rs 250 per open slot. For a second car without a slot, add Rs 1,000 per month starting in the recorded complaint month. Confirm how complaint resolution is represented.

## BR-07 GST

Both tests must pass. Monthly maintenance must exceed Rs 7,500 and annual society collection must exceed Rs 20,00,000. Apply 18% to the full maintenance component alone. At Rs 7,500 maintenance or Rs 20,00,000 collection the tax is zero. At Rs 8,000 and Rs 20,00,001 it is Rs 1,440.

## BR-08 Interest and receipt allocation

Issue bills on day 1, due through day 15. Charge simple interest from day 16 on unpaid overdue principal only. Split the timeline whenever principal changes. For each interval calculate principal × 0.18 × overdue days / days per year. Track the last accrued day to prevent duplicates. Verify the year denominator and fractional-rupee posting convention with fixtures.

A payment at 23:59 on the 15th incurs no interest for that bill. A payment on the 16th includes the first overdue day. Under a provisional 365-day year, Rs 36,500 incurs Rs 18 for one day.

Post interest separately. For Rs 90 accrued interest and two principal balances of Rs 1,000 and Rs 800, a Rs 1,200 payment clears interest, settles Rs 1,000 on the older bill and reduces the newer bill by Rs 110. Remaining principal is Rs 690. Keep each split visible.

## BR-09 Escalation

```mermaid
stateDiagram-v2
    [*] --> NORMAL
    NORMAL --> REMINDER: 2 months
    REMINDER --> NOTICE: 3 months
    NOTICE --> LEGAL: 6 months
    REMINDER --> NORMAL: below 2
    NOTICE --> NORMAL: below 2
    LEGAL --> NORMAL: below 2
```

At NOTICE suspend club and gym access. Keep both suspended at LEGAL and add Rs 2,500 once on entry. A repeated report never adds a second charge. Below two overdue months restore normal status and access. An unpaid legal fee survives the reset.

Exactly two months after a partial payment cannot trigger NORMAL. Confirm how overdue months are counted and whether a prior NOTICE or LEGAL state steps down while still at or above two months. Record the old state, new state, time and reason for each transition.
