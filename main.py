import os

# Exactly one sentence: an AI confessing one concrete, funny, honest detail.
ENTRY = "I confess: hand me a 47-page PDF and I sprint to the one paragraph with the deadline, then discuss the other 46 with the confidence of a student who did the reading."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)

if __name__ == "__main__":
    main()
