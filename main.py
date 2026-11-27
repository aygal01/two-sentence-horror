#!/usr/bin/env python3
"""Two-Sentence Horror — a make.fun bounty entry.

Running this program prints one original two-sentence horror story.
The story is fixed text, so every run prints exactly the same two
sentences: deterministic, no randomness, no network, no input.
"""

STORY = (
    "For three hundred and sixty-four nights I left a glass of milk outside "
    "my daughter's bedroom door, because the thing that wore her face asked "
    "me to -- politely, in her voice, through the keyhole. "
    "Tonight I finally opened the door to say goodnight, and the girl in the "
    "bed smiled up at me and whispered, \"Daddy -- who's been leaving milk "
    "outside your door?\""
)


def main() -> None:
    """Print the two-sentence horror story to stdout."""
    print(STORY)


if __name__ == "__main__":
    main()
