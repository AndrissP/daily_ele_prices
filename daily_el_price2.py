import requests
from bs4 import BeautifulSoup

tomorrow=False

url = "https://www.e-cena.lv"  # Replace with real URL
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Find all <h4> elements that contain dates and the corresponding tables
date_headers = soup.find_all("h4")
tables = soup.find_all("table", class_="table")

# Make sure we have a matching pair
# Recently, the website got messed up and started displaying an advert in between the first table splitting it in two
if len(date_headers) != len(tables)-1:
    raise ValueError("Number of date headers doesn't match number of tables!")

# Pick the last date + table
if tomorrow:
    latest_date = date_headers[-1].text.strip()
    latest_table = tables[-1]
    rows = latest_table.select("tbody tr")
else: #today
    latest_date = date_headers[0].text.strip()
    latest_table = tables[0:2]  # combine before and after advert
    rows = []
    for table in latest_table:
        rows.extend(table.select("tbody tr"))

# Extract times and prices
data = [(row.find_all("td")[1].text.strip(), row.find_all("td")[0].text.strip()) for row in rows]

# Format the message
message = f"e-cena {latest_date}:\nCena €/kWh,\tLaiks\n" + "\n".join([f"{p} {t}" for t, p in data])

print(message)

