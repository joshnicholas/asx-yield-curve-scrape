# %%
import pandas as pd 

import requests

import datetime 
import pytz

import os 
import pathlib
import json 

# %%


def save_df(df, folder="data/raw", dedupe_cols=None):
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

url = 'https://www.asx.com.au/content/dam/asx/data/yield_curve.csv'

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.text[:200])


# %%

jsony = json.loads(response.text)

print(jsony.keys())
# ['Crnt_Stlmnt_Dt', 'RBA_Trgt_Cash_Rate', 'months']

df = pd.DataFrame(jsony['months'])
df['Scraped'] = jsony['Crnt_Stlmnt_Dt']


save_df(df, dedupe_cols=['Scraped', 'Expiry_Month'])

with open('data/latest.csv', 'w') as f:
    df.to_csv(f, index=False, header=True)

# %%
