"""The excuse texted to the boss after waking up two hours late:
the alarm clock unionized overnight.
"""

import os

LINE = (
    "Sorry boss, my alarm clock unionized overnight and negotiated "
    "a two-hour lie-in without consulting me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # 15 words, under the 25-word limit


if __name__ == "__main__":
    main()
