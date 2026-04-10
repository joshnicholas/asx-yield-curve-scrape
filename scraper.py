# %%
import pandas as pd 

import requests
#from bs4 import BeautifulSoup as bs å

import datetime 
import pytz

import os 
import pathlib
import os


# %%


def save_df(df, folder="data"):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{datetime.datetime.now():%Y-%m}.csv")
    df.to_csv(path, mode="a" if os.path.exists(path) else "w", header=not os.path.exists(path), index=False)
    

# %%

today = datetime.datetime.now()
scrape_date_stemmo = today.astimezone(pytz.timezone("Australia/Brisbane")).strftime('%Y%m%d')
scrape_hour = today.astimezone(pytz.timezone("Australia/Brisbane")).strftime('%H')

# %%

pathos = pathlib.Path(__file__).parent
os.chdir(pathos)

# %%

headers = {
    'accept': 'application/json, text/javascript, */*; q=0.01',
    'user-agent': 'Mozilla/5.0',
}

url = 'https://www.asx.com.au/content/dam/asx/data/yield_curve.csv'

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.text[:200])


# %%
import json 
jsony = json.loads(response.text)

print(jsony.keys())
# ['Crnt_Stlmnt_Dt', 'RBA_Trgt_Cash_Rate', 'months']

df = pd.DataFrame(jsony['months'])
df['Scraped'] = jsony['Crnt_Stlmnt_Dt']


save_df(df)

# %%
