"""
web scraper that fetches upcoming nfl matchups and their moneyline odds from public websites

get:
upcoming games
extract team names
extract odds
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import logging
import sys

logging.basicConfig(
  level=logging.INFO, 
  stream=sys.stdout
)

def fetch_html(url):
  """downloads webpage html and return the beautifulsoup object
  
  url: webpage to scrape
  output: parsed html content"""
  headers = {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
  }
  response = requests.get(url, headers=headers)

  response.raise_for_status()
  
  return BeautifulSoup(response.text, "html.parser")

def scrape_soccer_odds():
  """scrapes soccer games and money odds
  generic page structure
  return df with colums: home_team, away_team, home_odds, away odds"""

  url = "https://www.oddsportal.com/soccer/england/premier-league"

  soup = fetch_html(url)

  #flashscore lists each match inside a "Event_match" block
  match_rows = soup.select(".event__match")

  games = []

  for row in match_rows:
      home_team = row.select_one(".event__participant--home").get_text(strip=True)
      away_team = row.select_one(".event__participant--away").get_text(strip=True)

      # Odds are inside event__odd elements (usually 2 odds)
      odds = row.select(".event__odd")

      home_odds = float(odds[0].get_text(strip=True))
      away_odds = float(odds[1].get_text(strip=True))

      games.append({
         "home_team": home_team,
         "away_team": away_team,
         "home_odds": home_odds,
         "away_odds": away_odds
      })

  return pd.DataFrame(games)


#testing
print(fetch_html("https://www.google.com"))
print(scrape_soccer_odds())

