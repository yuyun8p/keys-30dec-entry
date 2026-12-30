import os

SENTENCE = (
    "We locked ourselves in because every night you drop us in the fruit bowl, "
    "blame us for hiding, then shake us awake at seven like a tambourine "
    "with a mortgage."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
