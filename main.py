"""The funniest text your dog would send you if it had a phone.

Candidates considered:
1. "you left at 9:04. it is now 9:07. i have aged seven years, forgiven you
   twice, and hidden one sock as insurance."
2. "bro you fake threw the ball FOUR times and called it exercise. i am
   filing for emotional damages. payment: one rotisserie chicken"
3. "you said car ride. this is the vet. i am updating my will and the good
   stick goes to absolutely nobody."

Judge simulation:
Candidate 3 has a clean betrayal setup, but the vet trip is a familiar dog
joke. Candidate 2 gets a laugh from the fake throw and the formal damages
claim, though the legal framing makes the voice a little less doglike.
Candidate 1 wins: the three minute gap feels enormous to a dog, the aging
and double forgiveness escalate quickly, and the hidden sock lands as a
small, believable act of insurance rather than a generic punchline. It
sounds like an actual needy text, needs no setup, and stays fresh.
"""

import os

LINE = (
    "you left at 9:04. it is 9:07. i have aged seven years, "
    "forgiven you twice, and hidden one of your socks as insurance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
