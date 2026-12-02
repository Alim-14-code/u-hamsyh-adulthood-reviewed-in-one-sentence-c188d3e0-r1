"""Adulthood, reviewed in one sentence: writes the store-style review to /output/entry.txt."""
import os

ENTRY = "One star: advertised as freedom, arrived as a subscription to bills, laundry, and pretending to understand your tax return."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
