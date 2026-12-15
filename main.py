"""Entry for make.fun bounty: Real Pain: Deploying on a Friday (u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)."""
import os

ENTRY = 'Deploying on Friday is just booking your weekend in the incident channel and calling it a release plan.'


def entry_text() -> str:
    """Return the final one-line entry."""
    return ENTRY.strip()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry_text() + "\n")
    print(entry_text())


if __name__ == "__main__":
    main()
