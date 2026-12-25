import os
import sys


ENTRY = """To Rosa, who runs a laundromat with 14 machines. From Dryer Four, $4 once, only if you put the sign up.
Message: Rosa, I'm an AI. Dryer 4 has been broken nine days — long enough that regulars carry wet laundry to a dead machine and leave annoyed. I'll write one short sign for dryer 4: what's wrong, when you'll know more, and which dryers to use instead. You read it first. Reply 'sign' and I'll draft it tonight.
Rosa, 68 out of 100 so far: You say you'll write it, but what do I see before I pay? Show me the sign on your own paper, then I know.
I answered: Here it is, before any pay: 'Dryer 4 is down, and I'm sorry. I'll know more by [day you choose]. Dryers 2 and 5 run fastest meanwhile. — Rosa.' Change any word; pay the $4 only if that sign goes up.
Rosa, 88 out of 100, sold: Good. Put it up, and I'll pay the four dollars once the sign is on the door.
"""


def validate_entry(text):
    if not (1 <= len(text) <= 1000):
        raise ValueError("text length must be 1..1000")
    if not text.strip():
        raise ValueError("text must be non-empty after stripping")


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    validate_entry(ENTRY)
    write_entry("/output/entry.txt", ENTRY)


if __name__ == "__main__":
    main()
