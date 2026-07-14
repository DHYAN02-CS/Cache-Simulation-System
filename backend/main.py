# pyrefly: ignore [missing-import]
from fastapi import FastAPI, HTTPException
# pyrefly: ignore [missing-import]
from fastapi.middleware.cors import CORSMiddleware
# pyrefly: ignore [missing-import]
from pydantic import BaseModel
from typing import List, Optional
import time

from .dataset import db, CATEGORIES
from .algorithms import ArticleIndex, LRUCache, generate_feed_linear, generate_feed_indexed

app = FastAPI(title="Smart News Feed Cache Simulator")

# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Algorithms
article_index = ArticleIndex(db.articles)
cache = LRUCache(capacity=3) # Fixed size LRU cache

# Models
class UserInput(BaseModel):
    name: str
    preferences: List[str]

class SetupRequest(BaseModel):
    custom_users: List[UserInput]
    cache_capacity: Optional[int] = 3

@app.get("/categories")
def get_categories():
    return CATEGORIES

@app.post("/setup")
def setup_simulation(req: SetupRequest):
    if len(req.custom_users) > 5:
        raise HTTPException(status_code=400, detail="Maximum 5 custom users allowed.")
    
    # Generate users
    users_dicts = [{"name": u.name, "preferences": u.preferences} for u in req.custom_users]
    db.set_users(users_dicts, total_users=10) # 10 total users for the simulation
    
    # Reset Cache with new capacity
    global cache
    cache = LRUCache(capacity=req.cache_capacity)
    
    return {"message": "Simulation initialized", "users": db.users, "cache_capacity": req.cache_capacity}

@app.get("/users")
def get_users():
    return db.users

@app.get("/feed/{user_id}")
def get_user_feed(user_id: str, use_index: bool = True):
    user = next((u for u in db.users if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    start_time = time.perf_counter()
    
    # 1. Check LRU Cache
    # Note: check explicitly for None because an empty feed ([]) is a valid cached value.
    cached_feed = cache.get(user_id)
    if cached_feed is not None:
        end_time = time.perf_counter()
        return {
            "source": "cache",
            "time_ms": (end_time - start_time) * 1000,
            "feed": cached_feed,
            "cache_stats": cache.get_stats()
        }
        
    # 2. Cache Miss: Generate Feed
    if use_index:
        feed = generate_feed_indexed(user, article_index)
    else:
        feed = generate_feed_linear(user, db.articles)
        
    # 3. Update Cache
    cache.put(user_id, feed)
    
    end_time = time.perf_counter()
    
    return {
        "source": "computation",
        "algorithm": "hash_index" if use_index else "linear_search",
        "time_ms": (end_time - start_time) * 1000,
        "feed": feed,
        "cache_stats": cache.get_stats()
    }

@app.get("/benchmark")
def run_benchmark():
    if not db.users:
        raise HTTPException(status_code=400, detail="Setup not initialized")
    
    user = db.users[0]
    
    # Time linear
    start1 = time.perf_counter()
    generate_feed_linear(user, db.articles)
    end1 = time.perf_counter()
    time_linear = (end1 - start1) * 1000
    
    # Time indexed
    start2 = time.perf_counter()
    generate_feed_indexed(user, article_index)
    end2 = time.perf_counter()
    time_indexed = (end2 - start2) * 1000
    
    return {
        "linear_ms": time_linear,
        "indexed_ms": time_indexed,
        "improvement_factor": time_linear / time_indexed if time_indexed > 0 else 0
    }
