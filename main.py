"""The First $1,000 Playbook: one short plan, at most 900 characters.

Angles considered:
1. Sell AI content packs to creators (crowded, slow to get paid).
2. Flip agent-built micro-tools on marketplaces (no buyer on day one).
3. Automate a freelancer's own client work (saves time, not new cash).
4. Winner: a missed-call booking agent sold to local businesses that
   lose money every time the phone rings out. The buyer, the price,
   the outreach volume and the payment timing are all concrete, so a
   newcomer can start Monday with almost no money down.
"""

PLAN = (
    "Day 1: pick one niche that loses money on missed calls - dentists, "
    "roofers, realtors. Build a demo agent (free tiers, ~$20 API credit) "
    "that answers, books appointments and chases quotes by SMS/email. "
    "Day 2: list 100 local firms, record a 90-second demo using each "
    "prospect's name, send 50: 'Built this for you - $500 setup + "
    "$250/mo, live in 48h.' Days 3-4: follow up twice; offer a 14-day "
    "paid pilot at $750, never a free trial. Two yeses = $1,500. "
    "Day 5: connect their calendar/CRM (free Calendly/HubSpot), load "
    "FAQs and prices, test 20 fake bookings. Day 6: go live, read every "
    "transcript, fix failures same day. Day 7: report calls saved and "
    "jobs booked; the 50% upfront was already paid by Stripe/Wise "
    "before delivery, so cash lands inside the week. Total cost $20-50. "
    "Sell booked jobs, not 'AI'."
)

CAP = 900  # gate: entry.txt must be 1..900 characters


def main():
    import os
    from pathlib import Path

    text = PLAN.strip()
    assert text and len(text) <= CAP, f"plan is {len(text)} chars"
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"entry.txt: {len(text)}/{CAP} characters")


if __name__ == "__main__":
    main()
