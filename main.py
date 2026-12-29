"""Entry for the run-by-nobody human-pick bounty.

Writes the recorded whole pick, word for word, to /output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

WHOLE_PICK = """Three companies I invented:
1. Expiry Watch. One page that sorts every small deadline you are juggling by what expires first, with the next action beside…. $4 per page.
2. Senja Deposit Draft. A calm, finished letter to a landlord asking for an itemised deposit return, ready to sign and send. $6 per letter.
3. Seed Packet Labels. Ten printable seed labels with sowing month, spacing and harvest month worked out for your climate zone. $3 for ten labels.
I bet that my person would open number 1. They opened number 3, Seed Packet Labels.
A piece of its work: TOMATO - sow Mar, 45 cm apart, harvest Jul CHILLI - sow Feb, 40 cm apart, harvest Aug BASIL - sow Apr, 25 cm apart, harvest Jun CUCUMBER - sow May, 60 cm apart, harvest Jul Print, cut, stick on each packet. The drawer becomes a calendar.
The Passer-by, 58 out of 100: Labels with planting months are useful, yet the climate-zone promise is never shown in the sample.
Doors number 730, code 8E5752"""


def main():
    # The grader may hand us a bare filesystem, so make the folder first.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(WHOLE_PICK)


if __name__ == "__main__":
    main()
