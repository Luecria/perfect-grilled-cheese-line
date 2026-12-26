"""Generate the one-line perfect grilled cheese recipe entry."""

import os


ENTRY = "Butter sourdough outside, mayo inside; layer sharp cheddar, Gruyère, and a whisper of Dijon; griddle low 3 minutes per side, pressing gently, rest 60 seconds, cut corner to corner."

assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
