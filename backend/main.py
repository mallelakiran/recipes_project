from fastapi import FastAPI, Query, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import SessionLocal
from models import Recipe

app = FastAPI()

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Helper function to parse filters
def parse_filter(field, value):
    if value.startswith((">=", "<=", ">", "<", "=")):
        op = value[:2] if value[:2] in [">=", "<="] else value[0]
        num = value[2:] if op in [">=", "<="] else value[1:]
        return op, float(num)
    else:
        # Default rules if user does not provide operator
        if field == "rating":
            return ">=", float(value)   # rating at least
        elif field in ["total_time", "calories"]:
            return "<=", float(value)  # within this limit
        else:
            return "=", value


@app.get("/api/recipes")
def get_recipes(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1),
    db: Session = Depends(get_db),
):
    offset = (page - 1) * limit
    total = db.query(func.count(Recipe.id)).scalar()
    recipes = (
        db.query(Recipe)
        .order_by(Recipe.rating.desc().nullslast())
        .offset(offset)
        .limit(limit)
        .all()
    )
    return {"page": page, "limit": limit, "total": total, "data": [format_recipe(r) for r in recipes]}


@app.get("/api/recipes/search")
def search_recipes(
    title: str = None,
    cuisine: str = None,
    rating: str = None,
    total_time: str = None,
    calories: str = None,
    db: Session = Depends(get_db),
):
    query = db.query(Recipe)

    if title:
        query = query.filter(Recipe.title.ilike(f"%{title}%"))
    if cuisine:
        query = query.filter(Recipe.cuisine.ilike(f"%{cuisine}%"))
    if rating:
        op, val = parse_filter("rating", rating)
        if op == ">=":
            query = query.filter(Recipe.rating >= val)
        elif op == "<=":
            query = query.filter(Recipe.rating <= val)
        elif op == ">":
            query = query.filter(Recipe.rating > val)
        elif op == "<":
            query = query.filter(Recipe.rating < val)
        elif op == "=":
            query = query.filter(Recipe.rating == val)
    if total_time:
        op, val = parse_filter("total_time", total_time)
        if op == ">=":
            query = query.filter(Recipe.total_time >= val)
        elif op == "<=":
            query = query.filter(Recipe.total_time <= val)
        elif op == ">":
            query = query.filter(Recipe.total_time > val)
        elif op == "<":
            query = query.filter(Recipe.total_time < val)
        elif op == "=":
            query = query.filter(Recipe.total_time == val)
    if calories:
        op, val = parse_filter("calories", calories)
        if op == ">=":
            query = query.filter(Recipe.calories >= val)
        elif op == "<=":
            query = query.filter(Recipe.calories <= val)
        elif op == ">":
            query = query.filter(Recipe.calories > val)
        elif op == "<":
            query = query.filter(Recipe.calories < val)
        elif op == "=":
            query = query.filter(Recipe.calories == val)

    results = query.all()
    return {"page": 1, "limit": len(results), "total": len(results), "data": [format_recipe(r) for r in results]}


# Helper to format recipes into JSON
def format_recipe(recipe: Recipe):
    return {
        "id": recipe.id,
        "title": recipe.title,
        "cuisine": recipe.cuisine,
        "rating": recipe.rating,
        "prep_time": recipe.prep_time,
        "cook_time": recipe.cook_time,
        "total_time": recipe.total_time,
        "description": recipe.description,
        "nutrients": recipe.nutrients,
        "serves": recipe.serves,
        "calories": recipe.calories,
    }
