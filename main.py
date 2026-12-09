#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

Standard library only. The entry text is held in ENTRY below and written
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = """Day 1: pick one service — AI-written product descriptions for small Shopify stores. Your agent finds 200 stores with thin or missing descriptions, drafts 3 sample descriptions per store, and emails each owner a free sample plus a $100 offer for 20 listings. Days 2-4: send 50 emails a day; expect about 10% replies and about 7% to buy, so 150 emails brings roughly 10 clients. Days 5-7: deliver with the agent (it writes, you proofread), invoice by Stripe or PayPal, paid before delivery. Maths: 10 clients x $100 = $1,000. Startup cost: $0 — free email, free agent time; Stripe takes 2.9% + 30c per payment (about $32 total), so aim for 11 clients. First action today: list 10 Shopify stores with bad descriptions and write your first free sample."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
