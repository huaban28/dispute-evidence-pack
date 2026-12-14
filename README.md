# Dispute Evidence Pack

**A chargeback is won on evidence assembled before the deadline — not on a
paragraph written the night before.**

When a Stripe dispute lands, the clock is already running and the evidence
that matters (order record, delivery/usage proof, customer communications,
refund policy shown at checkout) is scattered across your dashboard, logs,
and inbox. Services that assemble it for you typically charge a percentage
of what they recover. This pack is the fixed-price alternative: reason-code
checklists, an evidence index, and a completeness checker, so one won
dispute pays for it many times over.

## Free sample in this repo

- [`sample/sample-evidence-pack.md`](sample/sample-evidence-pack.md) — a
  complete pack for a **synthetic** dispute, labeled as such. See exactly
  what the finished artifact looks like.
- [`templates/checklist-by-reason.md`](templates/checklist-by-reason.md) —
  what to gather for the common reason categories (fraudulent, product not
  received, duplicate, subscription canceled, credit not processed).
- [`templates/evidence-index.csv`](templates/evidence-index.csv) +
  [`templates/timeline.md`](templates/timeline.md) — index every exhibit
  and pin the chronology.
- [`src/check_pack.py`](src/check_pack.py) — zero-dependency completeness
  checker. It flags missing exhibit types and computes days left to your
  deadline:

```bash
git clone https://github.com/huaban28/dispute-evidence-pack.git
cd dispute-evidence-pack
python3 src/check_pack.py sample/evidence-index.csv --reason product_not_received --deadline 2026-12-31
python3 -m unittest discover -s tests
```

## Paid hypothesis — $49 one-time (not for sale yet)

We are validating before building. If it ships, the paid pack adds:

- Generator that builds the pack from a Stripe dispute export + your logs,
  instead of you filling templates by hand.
- Per-reason-code exhibit templates with worked examples (including
  compelling-evidence formats where card networks define them).
- Deadline calendar/reminders per open dispute.
- A pre-submit gap report: which required exhibit types are still missing.

**Validation gate:** shown to 15 Stripe sellers; we build only if ≥3 ask
for the checkout/beta link and ≥5 name a specific dispute it would have
helped with. Open an issue if that's you — honest "my AI already does
this" answers are useful too.

## Honest boundaries

- **No win guarantee.** The issuer decides. This makes your real evidence
  complete, indexed, and on time; it cannot promise an outcome.
- **Never fabricate evidence.** The sample is synthetic and labeled.
  Submitting invented exhibits can get your account closed.
- **Not legal advice.** Reason-code rules change; verify current
  requirements in your Stripe dashboard / card-network docs before filing.
- Synthetic/local only in this repo: no real customer data, no API keys,
  nothing leaves your machine.

## Who made this

Petalworks — indie makers of PocketDesk and SolarDesk, selling software
online and assembling our own dispute evidence the hard way.

## License

MIT — see [LICENSE](LICENSE). Templates and checker are free to use for
your own disputes, commercial or not.

---
By Petalworks. Not affiliated with Stripe, Visa, or Mastercard.


## Waitlist

Want launch/update news? [Join the waitlist](https://petalworks.pages.dev/waitlist/?product=other&source=github-dispute-evidence-pack) — one welcome email, then only real news. No spam, unsubscribe anytime.
