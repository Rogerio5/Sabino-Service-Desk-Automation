"""Validate local documentation references and the synthetic CSV example."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    docs = sorted(ROOT.rglob("*.md"))
    for doc in docs:
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if not link.startswith(("https://", "http://", "#")):
                if not (doc.parent / link.split("#", 1)[0]).exists():
                    raise SystemExit(f"Broken local link: {doc.relative_to(ROOT)}: {link}")
    with (ROOT / "chamados.example.csv").open(encoding="utf-8", newline="") as f:
        records = list(csv.DictReader(f))
    if not records or not all(row["email"].endswith(".invalid") for row in records):
        raise SystemExit("Sample data must use reserved .invalid email addresses")
    print(f"DOC_LINKS=PASS ({len(docs)} Markdown files)")
    print("SYNTHETIC_CSV=PASS")

if __name__ == "__main__":
    main()
