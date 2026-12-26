import os
from pathlib import Path

ENTRY = 'Simmer 1L chicken stock 15 min with ginger, garlic, kombu; whisk in 3 tbsp miso, 1 tbsp soy, 1 tsp sesame oil, boil fresh ramen 90 sec, finish 30 sec in broth, top 6½-min egg, scallions, chili oil.'
LIMIT = 200
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
