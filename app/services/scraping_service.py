from typing import List, Dict, Any
import datetime
import requests
from bs4 import BeautifulSoup
from fastapi import HTTPException

# Import models from the new location
from app.models.game_models import Game

# --- Cache ---
# Simple in-memory cache
cache: Dict[str, Any] = {"data": None, "last_fetched": None}

# --- Web Scraping Logic ---
def scrape_games_data() -> List[Game]:
    """
    Scrapes the website for upcoming games and returns a list of Game objects.
    """
    url = 'https://www.placardefutebol.com.br/time/sport/proximos-jogos'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Could not fetch data from external site: {e}")

    html = BeautifulSoup(response.text, 'lxml')
    
    dates = [el.text.strip().split() for el in html.select('.match__lg_card--datetime')]
    leagues = [el.text.strip() for el in html.select('.match__lg_card--league')]
    home_teams = [el.text.strip() for el in html.select('.match__lg_card--ht-name.text')]
    away_teams = [el.text.strip() for el in html.select('.match__lg_card--at-name.text')]
    home_logos = [el.select_one('img')['src'] for el in html.select('.match__lg_card--ht-logo')]
    away_logos = [el.select_one('img')['src'] for el in html.select('.match__lg_card--at-logo')]

    games_list = []
    for i in range(len(home_teams)):
        game = Game(
            date=dates[i] if i < len(dates) else [],
            league=leagues[i] if i < len(leagues) else "N/A",
            home_team=home_teams[i],
            away_team=away_teams[i],
            home_logo_url=home_logos[i] if i < len(home_logos) else "",
            away_logo_url=away_logos[i] if i < len(away_logos) else ""
        )
        games_list.append(game)
        
    return games_list
