import os

# The joke: a dog gives the vet five stars for the world's easiest
# appointment — a sniff, a compliment, and a treat for doing nothing.
LINE = "Five stars for the vet: he smelled my butt, called me brave, and I got a treat for doing absolutely nothing — I'd let him do it again tomorrow."

def main():
    """Write the dog's one-line Yelp review to entry.txt and print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # Only entry.txt is written; no other output file is created.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
