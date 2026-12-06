import os

ENTRY = (
    "We're delaying our biggest game again because 400,000 people "
    "pre-ordered it before we started making it, we spent that money "
    "on the trailer, and confessing gets harder every week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    staging = os.path.join(out_dir, ".entry.txt.tmp")
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(staging, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
