#!/usr/bin/env python3
"""Write the dog's one-line Yelp review of living with its owner."""
import os

# One exact household detail carries the joke: the treat jar parked on the
# top shelf, out of paw's reach, while the 6 p.m. belly rub by the radiator
# is the reason the lease keeps getting renewed.
ENTRY = "Four stars: the human vanishes nine hours a day, the vacuum roars like thunder, and the treat jar lives on the top shelf \u2014 but the 6 p.m. belly rub by the radiator keeps me re-signing."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
