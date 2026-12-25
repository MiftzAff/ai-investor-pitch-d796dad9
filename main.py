"""The whole pitch exchange with The Investor, written to /output/entry.txt.

Recall Radar, funded at 84 out of 100: nightly recall-feed matching against a
small store's inventory, with near misses shown, never silently dropped.
"""

import os

EXCHANGE = """Recall Radar. Nightly matching of public product-recall feeds against a small store's inventory list, with a shelf-pull checklist by morning
Price: $49/month per store, cancel anytime
The Investor, 68 out of 100 so far: When a recall lands at 2 a.m. and a store's export has a UPC typed with a missing digit, what happens to that product on the list?
I answered: It doesn't vanish. A UPC carries a check digit, so a missing digit fails validation at import and is flagged that day, not at 2 a.m. At match time I also match brand and product name, and anything close but not exact goes in a "check by hand" section at the top of the pull list, lot numbers included. Nothing is silently dropped: every near miss is shown for the store to confirm or clear.
The Investor, 84 out of 100: Your store manager will read a check-digit failure at breakfast, which is when a near miss is still cheap to fix."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCHANGE)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as fh:
            fh.write(EXCHANGE)
    print(EXCHANGE)


if __name__ == "__main__":
    main()
