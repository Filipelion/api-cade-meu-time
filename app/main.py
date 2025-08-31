from fastapi import FastAPI, HTTPException
import datetime

# Import from our new modules
from app.models.game_models import GamesCache
from app.services.scraping_service import scrape_games_data, cache

# --- API Endpoints ---
app = FastAPI(
    title="Games API",
    description="An API to fetch upcoming games for a team and cache the results.",
)

@app.get("/upcoming-games/update", response_model=GamesCache, summary="Force update of game data")
def force_update_games():
    """
    Executes the web scraping script to fetch the latest data,
    updates the cache, and returns the new data.
    """
    games = scrape_games_data()
    cache["data"] = games
    cache["last_fetched"] = datetime.datetime.now()
    return {"last_fetched": cache["last_fetched"], "games": cache["data"]}

@app.get("/upcoming-games", response_model=GamesCache, summary="Return game data from cache")
def get_games_from_cache():
    """
    Returns the list of upcoming games from the cache.
    If the cache is empty, it suggests calling the update endpoint first.
    """
    if not cache["data"]:
        raise HTTPException(status_code=404, detail="Cache is empty. Call the /upcoming-games/update endpoint first.")
    
    return {"last_fetched": cache["last_fetched"], "games": cache["data"]}

@app.get("/", summary="Root endpoint")
def read_root():
    return {"message": "Welcome to the Games API. Access /docs for documentation."}
