from bs4 import BeautifulSoup
import requests
import json
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:145.0) Gecko/20100101 Firefox/145.0"
}

url = 'https://en.wikipedia.org/wiki/List_of_best-selling_video_games'

response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.content, 'html.parser')

tables= soup.find_all('table', class_='wikitable')

table = tables[0]

games = []

for row in table.find_all("tr")[1:]:
    cells = row.find_all(["th", "td"])
    if not cells:
        continue

    # Extract text, strip whitespace
    texts = [cell.get_text(strip=True).replace('\u00a0', ' ') for cell in cells]
    # If two games have the same rank, only the first will have a rank cell. Must account for that
    if len(texts) < 9:
        texts.insert(0, ' ')

    game = {'Title': texts[1], 'Sales (millions)': texts[2], 'Release Year': texts[5]}
    games.append(game)

games = json.dumps(games, indent=2)
games = json.loads(games)
df = pd.DataFrame(games)
df.to_csv('games.csv', index=False)
