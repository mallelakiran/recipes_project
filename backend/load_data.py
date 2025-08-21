import json, math, re
from database import SessionLocal, engine, Base
from models import Recipe

def clean_num(value):
    """Convert numbers safely, replacing NaN/None/empty with None"""
    if value is None:
        return None
    if isinstance(value, float):
        if math.isnan(value):  # catch NaN
            return None
        return int(value) if value.is_integer() else float(value)
    if isinstance(value, str):
        v = value.strip().lower()
        if v in ["nan", "none", "", "null"]:
            return None
        if v.isdigit():
            return int(v)
        try:
            return float(v)
        except ValueError:
            return None
    if isinstance(value, int):
        return value
    return None

def clean_str(value):
    """Convert strings safely, replacing NaN/null with None"""
    if not value or str(value).strip().lower() in ["nan", "none", "null", ""]:
        return None
    return str(value).strip()

def extract_calories(nutrients):
    if not isinstance(nutrients, dict):
        return None
    cal = nutrients.get("calories")
    if not cal or not isinstance(cal, str):
        return None
    m = re.search(r"(\d+)", cal)
    return int(m.group(1)) if m else None

def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        with open("US_recipes.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        for _, r in (data.items() if isinstance(data, dict) else enumerate(data)):
            nutrients = r.get("nutrients")

            recipe = Recipe(
                cuisine=clean_str(r.get("cuisine")),
                title=clean_str(r.get("title")),
                rating=clean_num(r.get("rating")),
                prep_time=clean_num(r.get("prep_time")),
                cook_time=clean_num(r.get("cook_time")),
                total_time=clean_num(r.get("total_time")),
                description=clean_str(r.get("description")),
                nutrients=nutrients if isinstance(nutrients, dict) else None,
                serves=clean_str(r.get("serves")),
                calories=extract_calories(nutrients) if isinstance(nutrients, dict) else None,
            )

            db.add(recipe)

        db.commit()
        print("✅ Data load complete (cleaned NaN/null values).")

    finally:
        db.close()

if __name__ == "__main__":
    run()
