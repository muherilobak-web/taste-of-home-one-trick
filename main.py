# Taste of Home: one line, one trick — Mom's potstickers, Dad's cook's tax.
import os

LINE = (
    "Mom's juicy pork-chive potstickers in a shattering golden skirt, "
    "black vinegar + chili crisp—Dad nabs shards as cook's tax for watching; "
    "1 tsp cornstarch/1/2 cup water slurry—lid on steam, off crisp"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
