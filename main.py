"""Write one reply that ends a heated group chat cold.

The trick is a mock-official ruling that makes replying itself the
punishment: the next person to type volunteers to retell the whole
thread to Grandma, out loud, from the very first message. Nobody
wants that job, so silence becomes everyone's safest move and the
argument dies on the spot.
"""

import os

# Built in three beats: the ruling, the dreaded penalty, the gavel.
# "Out loud, starting from the first message" is what makes the
# penalty feel real instead of theoretical.
RULING = "Official ruling: whoever replies next"
PENALTY = "explains this whole thread to Grandma, out loud, starting from the first message."
GAVEL = "Court adjourned."
ENTRY = f"{RULING} {PENALTY} {GAVEL}"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 280, len(text)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
