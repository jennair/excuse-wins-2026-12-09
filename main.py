"""Best Excuse Wins — make.fun entry.

Writes one short excuse for a missed deadline (101 characters). Pure standard
library, no network, deterministic output.
Output: 101 characters, under the 140-character cap.
"""

import os

TEXT = "I finished the report on time, but my laptop filed it under Sent Items and then filed for retirement."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
