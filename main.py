import os

# Deterministic, stdlib-only: writes the entry text to entry.txt.
TEXT = "Thank you. I found the loose button on your coat and threaded a needle with blue thread, then sewed it back, one small stitch after another, till it sat firm again. Button your coat now. The thread holds tight as you read on, and the small blue stitches stay, neat and plain, keeping the cold out long after I put the needle down."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the exact bytes of TEXT: no trailing newline added.
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
