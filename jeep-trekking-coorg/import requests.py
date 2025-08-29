import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Fetch the site
url = "https://comfy-jalebi-193710.netlify.app/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Step 2: Extract data (example: all table rows)
data = []
table_rows = soup.find_all("tr")
for row in table_rows:
    cols = [col.get_text(strip=True) for col in row.find_all(["td", "th"])]
    data.append(cols)

# Step 3: Save to Excel
df = pd.DataFrame(data)
df.to_excel("website_data.xlsx", index=False)

print("Data saved to website_data.xlsx")
