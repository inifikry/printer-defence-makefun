"""Write the printer's one-line defence to /output/entry.txt."""
import os

LINE = (
    "I jammed because your document said final, and we both know "
    "there is a final-final coming in four minutes."
)


def main():
    # The line is 106 characters, inside the 1-200 character gate.
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
