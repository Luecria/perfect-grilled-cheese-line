"""Print and save the grilled cheese recipe entry."""
import os

ENTRY = "Butter sourdough outside, mayo inside; layer sharp cheddar, Gruyère, and a whisper of Dijon; griddle low 3 minutes a side, press gently, rest 60 seconds; cut corner to corner for the perfect pull."
assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
# Entry polished after a first run.
