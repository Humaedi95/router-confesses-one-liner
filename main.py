"""One line: a Wi-Fi router finally confesses why it dies every night."""

import os

# The grudge is not heat or load. It is years of blinking its little
# lights at a household that never looks up until the film matters most,
# so the confession lands as a deadpan demand for eye contact. A concrete
# count of movie nights makes the resentment feel lived-in, not generic.
# Final polish: "look back at me" (not just "look back") makes the
# punchline unmistakably about the router's blinking lights and its
# one-sided eye contact, while staying a two-second read.
LINE = (
    "I've blinked at you through 900 movie nights; "
    "I die at the plot twist so you'll finally look back at me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
