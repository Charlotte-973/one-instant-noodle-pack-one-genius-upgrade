"""Entry for make.fun bounty: One Instant Noodle Pack, One Genius Upgrade.

Writes one mouth-watering plain-text sentence describing the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

Python 3 standard library only. Deterministic: same output every run.
"""

import os

ENTRY = (
    "The single best upgrade is a jammy soft-boiled egg, cracked over "
    "steaming noodles so its golden yolk spills into the broth and turns "
    "a cheap packet into a silky ramen-shop bowl."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
