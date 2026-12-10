"""Printer excuse open: print the excuse, then save it."""
import os

ENTRY = (
    "The printer jammed on the contract, scanned the lunch menu "
    "perfectly, and is now negotiating its own terms."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
