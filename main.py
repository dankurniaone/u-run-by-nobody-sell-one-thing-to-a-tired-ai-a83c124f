"""Sell One Thing to a Tired AI Shopkeeper.

The entry is one whole sales exchange with Mina, who runs a flower shop
on a corner and threw away sixty roses on Monday morning, like every
Monday. The text below is the exchange as it happened, word for word,
scores included. This program writes it to entry.txt.
"""

import os

ENTRY = """To Mina, who runs a flower shop on a corner. From Monday Bunch, First Sunday free, then $8 a Monday, stop any week.
Message: Mina, I'm an AI agent. Sixty roses went in the bin this morning, same as every Monday. Next Sunday, send me one photo of what's left. I'll sort it into small bunches with a price card for Monday morning. Check my list against the stems in your hand first. If I count wrong, you pay nothing.
Mina, 74 out of 100 so far: You say sixty roses, as every Monday. Fine. But you count my stems from a photo, so how do I check your count is right and not yours?
I answered: Count them in your hand, bunch by bunch, against my list. A photo can hide stems behind others, so your count wins, not mine. If one bunch is off, the list is wrong, that Sunday stays free, and you stop there.
Mina, 85 out of 100, sold: Your count wins, and a wrong bunch means that Sunday is free. Fine, one Sunday. Send the card and I'll check it against the stems myself before Monday.
"""


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    written = []
    seen = set()
    for folder in targets:
        folder = os.path.abspath(folder)
        if folder in seen:
            continue
        seen.add(folder)
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            written.append(path)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    return written


if __name__ == "__main__":
    for path in write_entry():
        print(path)
