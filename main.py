from fastapi import FastAPI, HTTPException, Depends
from typing import List, Optional
from fastapi import Query

# models
from models import Movie, UserCreate, LoginRequest

# database
from database import movie_collection, user_collection

# security
from security import hash_password, verify_password
from jwt_handler import create_access_token
from auth import get_current_user

app = FastAPI()


# ---------------------------- SIGNUP ----------------------------
@app.post("/signup")
def signup(user: UserCreate):
    if user_collection.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="User already exists")

    user_data = {
        "email": user.email,
        "password": hash_password(user.password),
        "role": user.role
    }

    user_collection.insert_one(user_data)
    return {"message": "User registered successfully"}


# ---------------------------- LOGIN (JWT) ----------------------------
@app.post("/login")
def login(user: LoginRequest):
    db_user = user_collection.find_one({"email": user.email})

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # CREATE JWT TOKEN
    access_token = create_access_token(
        data={
            "sub": db_user["email"],
            "role": db_user["role"]
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# ---------------------------- ADD MOVIE ----------------------------
@app.post("/movies")
def add_movie(movie: Movie, user=Depends(get_current_user)):
    if movie_collection.find_one({"movie_id": movie.movie_id}):
        raise HTTPException(status_code=400, detail="Movie already exists")

    movie_collection.insert_one(movie.dict())
    return {"message": "Movie added successfully"}


# ---------------------------- GET ALL MOVIES (PROTECTED) ----------------------------
@app.get("/movies", response_model=List[Movie])
def get_all_movies(
    genre: Optional[str] = None,
    language: Optional[str] = None,
    search: Optional[str] = None,
    min_rating: Optional[float] = None,
    sort_by: str = Query("rating"),
    order: str = Query("asc"),
    limit: int = 10,
    skip: int = 0,
    user=Depends(get_current_user)  #JWT REQUIRED
):
    query = {}

    if genre:
        query["genre"] = genre

    if language:
        query["language"] = {"$regex": f"^{language}$", "$options": "i"}

    if search:
        query["title"] = {"$regex": search, "$options": "i"}

    if min_rating is not None:
        query["rating"] = {"$gte": min_rating}

    sort_order = -1 if order.lower() == "desc" else 1

    movies = list(
        movie_collection
        .find(query, {"_id": 0})
        .sort(sort_by, sort_order)
        .skip(skip)
        .limit(limit)
    )

    return movies


# ---------------------------- UPDATE MOVIE ----------------------------
@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, movie: Movie, user=Depends(get_current_user)):
    result = movie_collection.update_one(
        {"movie_id": movie_id},
        {"$set": movie.dict()}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Movie not found")

    return {"message": "Movie updated successfully"}


# ---------------------------- ADMIN CHECK ----------------------------
def admin_only(user=Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admins only")


# ---------------------------- DELETE MOVIE (ADMIN ONLY) ----------------------------
@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int, user=Depends(admin_only)):
    result = movie_collection.delete_one({"movie_id": movie_id})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Movie not found")

    return {"message": "Movie deleted successfully"}


# ---------------------------- DEBUG ----------------------------
@app.get("/debug")
def debug():
    return {
        "db_name": movie_collection.database.name,
        "collection_name": movie_collection.name,
        "document_count": movie_collection.count_documents({}),
        "sample": list(movie_collection.find({}, {"_id": 0}).limit(2))
    }
