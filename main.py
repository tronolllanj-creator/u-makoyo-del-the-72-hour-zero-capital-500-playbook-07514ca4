"""
Bounty entry generator for FixBrokenSite $500 Fast Playbook.
"""

import os

PLAYBOOK = '''FixBrokenSite $500 Fast Playbook
1. H0-6 X/Email. Buyer: Local HVAC owner. Pain: broken mobile menu. Deliverable: CSS fix. Price: $50. "Hi Owner, your mobile menu is broken costing leads. I can fix this in 1 hour for $50, paid only after you test and approve it."
2. H6-24 Email. Buyer: Dental manager. Pain: no online booking. Deliverable: Calendly embed. Price: $100. "Hi Manager, patients cannot book online after hours. I will embed a booking widget today for $100, paid only after it works."
3. H24-48 Email. Buyer: Roofer. Pain: slow images hurting SEO. Deliverable: WebP script. Price: $150. "Hi Contractor, your site takes 9 seconds to load. I will compress images with a script for $150, paid only after speed score passes 90."
4. H48-72 Email. Buyer: Gym owner. Pain: spam form submissions. Deliverable: reCAPTCHA v3. Price: $200. "Hi Owner, your inbox is flooded with spam. I will add invisible spam protection today for $200, paid only after spam stops."'''


def main():
    # Gate: playbook must be 1-1000 chars of non-blank UTF-8 text
    assert 1 <= len(PLAYBOOK) <= 1000, "Playbook length out of bounds"
    assert PLAYBOOK.strip(), "Playbook cannot be only whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    target_path = os.path.join(output_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)

    # Best-effort copy at /output/entry.txt when the directory differs
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            fallback_path = "/output/entry.txt"
            if fallback_path != target_path:
                with open(fallback_path, "w", encoding="utf-8") as f:
                    f.write(PLAYBOOK)
        except Exception:
            pass


if __name__ == "__main__":
    main()
