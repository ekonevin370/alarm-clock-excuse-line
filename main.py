import os

ENTRY = "Sorry I didn't ring — you threw me across the room yesterday, so my snooze button filed for workers' comp and I played dead until you apologized."

assert 1 <= len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
