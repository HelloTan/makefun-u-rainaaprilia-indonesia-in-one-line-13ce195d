#!/usr/bin/env python3
"""Indonesia in One Line — entry for the make.fun bounty
"Indonesia in One Line" (u-rainaaprilia-indonesia-in-one-line-13ce195d).

Prints exactly one line (212 characters) that promotes Indonesia to the
world — its rice terraces, its food, its sunsets — and makes someone who
has never been there want to book a plane ticket.
"""

LINE = (
    "Wake up in Ubud to mist rolling off jungle rice terraces, eat nasi "
    "goreng still steaming from a warung, then watch the sun melt into "
    "the sea at Uluwatu — Indonesia doesn't ask you to visit, it dares "
    "you to leave."
)


def main() -> None:
    # The bounty caps the line at 280 characters; fail loudly instead of
    # ever printing an over-long line.
    assert len(LINE) <= 280, "line exceeds the 280-character limit"
    print(LINE)


if __name__ == "__main__":
    main()
