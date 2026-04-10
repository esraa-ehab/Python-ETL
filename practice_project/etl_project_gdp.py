import pandas as pd
import requests
from bs4 import BeautifulSoup
from datetime import datetime


def extract(url):
    html_page = requests.get(url).text
    data = BeautifulSoup(html_page, "html.parser")

    tables = data.find_all("tbody")
    rows = tables[2].find_all("tr")
    countries_list = []

    for row in rows:
        col = row.find_all("td")
        if len(col) != 0:
            if col[0].find("a") is not None and "_" not in col[2]:
                country_dict={
                    'country': col[0].a.contents[0].text.strip(),
                    'gdp_usd_millions': col[2].contents[0].text.strip()
                }
                countries_list.append(country_dict)

    df = pd.DataFrame(countries_list)
    return df

def transform(df):
    df["country"] = df['country'].astype(str)
    df['gdp_usd_millions'] = round((df["gdp_usd_millions"]
                            .str.replace(",", "")
                            .replace("—", None)
                            .pipe(pd.to_numeric))/1000, 2)
    df = df.rename(columns= {"gdp_usd_millions":"gdp_usd_billions"})
    return df


def load_to_csv(df, path):
    df.to_csv(path)

def load_to_db(df, conn, table_name):
    df.to_sql(table_name, conn, if_exists='replace', index=False)

def log(message):
    now = datetime.now()
    timestamp = now.strftime('%Y-%h-%d-%H:%M:%S')
    with open("log_file.txt", 'a') as f:
        f.write(timestamp + "," + message + "\n")

def run_query(query_statement, sql_connection):
    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)