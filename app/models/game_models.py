from pydantic import BaseModel
from typing import List, Optional
import datetime

class Game(BaseModel):
    date: List[str]
    league: str
    home_team: str
    away_team: str
    home_logo_url: str
    away_logo_url: str

class GamesCache(BaseModel):
    last_fetched: Optional[datetime.datetime] = None
    games: List[Game] = []
