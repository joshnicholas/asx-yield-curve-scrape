# %%
import pandas as pd 

import requests

import datetime 
import pytz
from bs4 import BeautifulSoup as bs 
import os 
import pathlib
import json 

# %%

today = datetime.datetime.now()
scrape_date_stemmo = today.astimezone(pytz.timezone("Australia/Brisbane")).strftime('%Y%m%d')

# %%

def save_df(df, folder="rates/raw", dedupe_cols=None):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{datetime.datetime.now():%Y-%m}.csv")

    if os.path.exists(path):
        existing = pd.read_csv(path)
        df = pd.concat([existing, df], ignore_index=True)
        if dedupe_cols:
            df = df.drop_duplicates(subset=dedupe_cols)
        df.to_csv(path, index=False)
    else:
        df.to_csv(path, index=False)

# %%

pathos = pathlib.Path(__file__).parent
os.chdir(pathos)

# %%

headers = {
    'accept': 'application/json, text/javascript, */*; q=0.01',
    'user-agent': 'Mozilla/5.0',
}

url = 'https://www.rba.gov.au/statistics/cash-rate/'

response = requests.get(url, headers=headers)

# print(response.status_code)
# print(response.text[:200])


# %%

soup = bs(response.text, 'html.parser')


finder = soup.find('table', id='datatable')


# %%

# print(finder)
# print(type(str(finder)))

# print
frame = pd.read_html(str(finder))[0]
# ['Effective Date', 'Change%\xa0points', 'Cash rate target %', 'Related Documents']

frame['Cash rate target %'] = pd.to_numeric(frame['Cash rate target %'], errors='coerce')
frame.dropna(subset=['Cash rate target %'], inplace=True)
# frame['']

frame.drop(columns={'Related Documents'}, inplace=True)

frame.rename(columns={'Effective Date': "Date", 
'Change%\xa0points': "Change", 'Cash rate target %': "Rate"}, inplace=True)

print(frame)
print(frame.columns.tolist())

frame['Scraped'] = scrape_date_stemmo

# %%


save_df(frame, dedupe_cols=['Rate', 'Date'])

with open('rates/latest.csv', 'w') as f:
    frame.to_csv(f, index=False, header=True)


# %%