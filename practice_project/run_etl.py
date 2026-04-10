import sqlite3
from practice_project.etl_project_gdp import *

log("ETL process started")


log("Starting Extract Phase")
url = 'https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29'
extracted_data = extract(url)
log("Ending Extract Phase")

log("Starting Transform Phase")
transformed_data = transform(extracted_data)
log("Ending Transform Phase")

log("Starting Loading to CSV Phase")
load_to_csv(transformed_data, "countries_gdp.csv")
log("Ending Loading to CSV Phase")


conn = sqlite3.connect("countries_gdp.db")
table_name = "Countries_gdp"

log("Starting Load to Database")
load_to_db(transformed_data, conn, table_name)
log("Ending Load to Database")

log('Data loaded to Database as table. Running the query')
query_statement = f"SELECT * from {table_name} WHERE GDP_USD_billions >= 100"
run_query(query_statement, conn)
log('Process Complete.')

conn.close()
