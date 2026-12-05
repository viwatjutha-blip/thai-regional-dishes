"""ตรวจความถูกต้องของ data/dishes.json แล้วสร้าง data/dishes.csv

ใช้งาน: python scripts/build.py
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "dishes.json"
OUT = ROOT / "data" / "dishes.csv"

REGIONS = {"north", "isan", "central", "south"}
REQUIRED = ["id", "name_th", "name_en", "region", "category", "main_ingredients", "description_th"]
FIELDS = REQUIRED[:5] + ["province", "main_ingredients", "description_th"]


def main() -> int:
    dishes = json.loads(SRC.read_text(encoding="utf-8"))
    errors, seen = [], set()
    for i, d in enumerate(dishes):
        for key in REQUIRED:
            if not d.get(key):
                errors.append(f"รายการที่ {i}: ไม่มีช่อง '{key}'")
        if d.get("region") not in REGIONS:
            errors.append(f"{d.get('id')}: region ต้องเป็นหนึ่งใน {sorted(REGIONS)}")
        if d.get("id") in seen:
            errors.append(f"{d.get('id')}: id ซ้ำ")
        seen.add(d.get("id"))
    if errors:
        print("\n".join(errors))
        return 1

    with OUT.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for d in dishes:
            row = {k: d.get(k, "") for k in FIELDS}
            row["main_ingredients"] = "; ".join(d["main_ingredients"])
            w.writerow(row)

    counts = {r: sum(d["region"] == r for d in dishes) for r in sorted(REGIONS)}
    print(f"ผ่าน {len(dishes)} รายการ {counts} -> {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
