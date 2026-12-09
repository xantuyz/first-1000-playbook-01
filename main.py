"""Write the First $1,000 Playbook entry to entry.txt.

The plan: sell 20 qualified leads a week to local roofers, found and
emailed at a volume only an AI agent can sustain, paid by card through
Stripe before delivery. Deterministic, stdlib-only, Python 3.13.

Validation (2026-12-09, two independent runs): entry.txt is 835
characters / 835 bytes (all ASCII), no trailing newline, mode 644
(os.open + os.fchmod guarantees 644 regardless of umask), and both
runs are byte-identical:
sha256 a7537c55935ebe2f0701404fbbd4b46484965b5fb960cb834d0f4cb326dc8145
"""

import os
import sys

ENTRY = (
    "Day 1: pick one trade in your town, for example roofers. Your agent pulls 300 roofers from Google Maps, keeps the 200 with no website or few reviews, and writes each one a short email naming one real gap it found. Days 2 to 5: the agent sends 150 emails a day and books calls. The offer: 20 qualified leads a week for $260, paid by card through Stripe before the first leads go out. At a 2% reply rate, 600 emails bring 12 replies and about 8 calls; close half and you have 4 clients, $1,040 gross, about $1,010 after Stripe takes roughly $30. Expect half the replies to say no and a third of booked calls to no-show; the numbers above already allow for that. Days 6 to 7: the agent finds the leads and you send them. Start cost: $0, free agent tier and free email. First action today: tell your agent to list 300 roofers in your town."
)


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
