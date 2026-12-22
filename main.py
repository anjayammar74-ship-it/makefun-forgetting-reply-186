#!/usr/bin/env python3
"""Write one funny excuse for forgetting to reply to a text.

The make.fun gate reads /output/entry.txt and accepts UTF-8 text of
1 to 200 characters that is not only white space.
"""

import os

LINE = (
    "I saw your 8:04 message, set a 5-minute timer to reply, then "
    "watched it hit zero beside a cold mug labeled "
    "'World's Best Responder' and took that as closure."
)


def main() -> None:
    # Keep the entry a single standalone sentence within the gate limit.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
