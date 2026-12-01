"""One-Star Reviews of Planet Earth — make.fun entry (program/v1).

Writes one plain-text line — a 1-star review of Planet Earth — to
$MAKEFUN_OUTPUT_DIR/entry.txt. Gate: 1 to 159 UTF-8 characters, single
line, not only whitespace.

Decision record — candidates weighed:
  A (136 chars): "One star. Rented a planet with a breathable atmosphere
     and all I got was pollen, mosquitoes, and a sun that burns you for
     looking at it."
     Strong: three concrete, universally-met flaws (pollen, mosquitoes,
     sunburn), reads as a review, tight turn at the end.
  B (145 chars): same as A but "advertised as 'breathable atmosphere'".
     Stronger than A: "advertised as" is native review language, and it
     frames the planet as a misleading listing — a fresher angle.
  C (150 chars): "One star. The air is free but the water is extra, the
     seasons arrive late, and the landlord keeps 70% of the surface for
     himself and calls it 'ocean'."
     Runner-up: the landlord/ocean punch is fresh and specific, but the
     middle ("seasons arrive late") is vaguer than A's pollen/mosquitoes,
     and the joke leans on one punch where A lands three complaints.
  D (186 chars): weather/customer-service/Ice Age line.
     REJECTED: 186 chars, over the 159-character gate.

Chosen: B. It is unmistakably a review of the planet (criterion 1),
its laugh comes from the observation itself (criterion 2), the
complaints are specific and recognisable (criterion 3), it is one tight
line (criterion 4), and the misleading-listing framing is a fresh angle
(criterion 5).

Pass 2 revision: the opening "Rented a planet advertised as" was
filler — it spent 15 characters setting up a frame the next clause
already implies. Replaced with "The listing said ... What I got:",
which is shorter, sharper, and even more native review language
(listing vs. reality is the classic 1-star-review structure). The
three-complaint payoff is untouched; the line drops from 145 to 130
characters with nothing lost.
"""

import os

LINE = (
    "One star. The listing said 'breathable atmosphere'. What I got: "
    "pollen, mosquitoes, and a sun that burns you for looking at it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
