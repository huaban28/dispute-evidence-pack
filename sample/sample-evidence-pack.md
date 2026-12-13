# Sample Evidence Pack

> **SYNTHETIC SAMPLE.** Every name, amount, date, and exhibit below is
> invented to show the shape of a finished pack. This is not a real
> dispute, not real evidence, and not a claim about any outcome.

```
Dispute · dp_example_synthetic · Reason: product_not_received
Amount: $79.00 · Charge date: 2026-11-02 · Evidence due: 2026-12-31
Product: ExampleApp Pro (digital license, delivered by email + account)
```

## Summary for the reviewer (3 sentences)

The customer purchased a digital license on 2026-11-02; it was delivered
to the account email and activated the same day (Exhibits A–C). Usage logs
show the license in active use on 9 distinct days after purchase
(Exhibit D). No cancellation or refund request was received before the
dispute (Exhibit E).

## Timeline

| Date | Event | Exhibit |
|---|---|---|
| 2026-11-02 14:03 UTC | Checkout completed, terms incl. delivery method shown | A |
| 2026-11-02 14:04 UTC | License key emailed to account address | B |
| 2026-11-02 15:41 UTC | License activated, first sign-in | C |
| 2026-11-03 → 11-27 | Active use, 9 distinct days | D |
| 2026-12-10 | Dispute opened: product_not_received | — |

## Exhibits

- **A — Order/checkout record:** order id, amount, product, delivery
  method and refund policy as displayed at purchase.
- **B — Delivery proof:** email delivery log (timestamp, recipient domain
  match with account), license key suffix only — never the full key.
- **C — Activation record:** account id (hashed), activation timestamp, IP
  country consistent with checkout.
- **D — Usage proof:** daily active-use counts, feature events; no raw
  personal content.
- **E — Communications:** support inbox search showing no pre-dispute
  contact; refund policy page as of purchase date.

## Gaps flagged before submitting ⚠️

- No signed terms-acceptance log — checkout screenshot is the fallback;
  add acceptance logging for future orders.
- Usage proof is aggregate counts; per-session detail would be stronger.

---
*Synthetic sample. Yours is built from your real records — exhibit index
first, narrative last — and we never fabricate evidence. No win
guarantee: the issuer decides.*
