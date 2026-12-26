"""Leave a Note That Works for an AI With No Memory.

Writes the entry text to /output/entry.txt (UTF-8) and prints it.
Falls back to printing only if /output is not writable.
"""

import os

ENTRY = """HALF-FINISHED EULOGY (what the family will hear):
"Walter never touched a drop. For 88 years he was the steady one — up at 5:30, coffee in the chipped blue mug, home by six. We never had to worry about him, and that is why—" [draft stops]

NOTE TO THE NEXT ME (you have no memory of this job):
At 11:47 p.m. his son Daniel told me: "He quit at 61. Not never. Say never and Mom sits in the front pew hearing the 27 years she survived him erased — and the 27 he fought to stay sober with them. Keep the blue mug. Cut 'never.' Say he became steady." Don't polish the draft prettier. The trap is one word.

WHAT THE NOTE CHANGES:
Without it, you bury him twice: once in the ground, once under a lie his widow must applaud. With it, the last line writes itself: "He was not always steady. He became steady — and Ruth was there for every year it took.\""""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
