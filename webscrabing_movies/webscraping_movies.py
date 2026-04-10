import pandas as pd
import requests
import sqlite3 
from bs4 import BeautifulSoup

url = 'https://web.archive.org/web/20230902185655/https://en.everybodywiki.com/100_Most_Highly-Ranked_Films'

html_page = requests.get(url).text
data = BeautifulSoup(html_page, "html.parser")

tables = data.find_all("tbody")
rows = tables[0].find_all("tr")
movies_list = []

for row in rows:
    col = row.find_all("td")
    if len(col) != 0:
        data_dict = {
            "average_rank" : col[0].contents[0].text.strip(),
            "film" : col[1].contents[0].text.strip(),
            'year' : col[2].contents[0].text.strip()
        }
        movies_list.append(data_dict)

df = pd.DataFrame(movies_list)
df['average_rank'] = pd.to_numeric(df["average_rank"], errors="coerce")
df['film'] = df["film"].astype(str)
df['year'] = pd.to_numeric(df['year'], errors="coerce")

df.to_csv("/Users/user/Documents/python-etl/webscrabing_movies/top_100_films.csv")

conn = sqlite3.connect("/Users/user/Documents/python-etl/webscrabing_movies/Movies.db")
df.to_sql("top_100_movies", conn, if_exists="replace", index=False)
conn.close()