import requests
import pandas as pd
from sqlalchemy import create_engine

# Extract
url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data)

# Transform
df.fillna("Unknown", inplace=True)

df["name"] = df["name"].str.upper()

df["username_length"] = df["username"].apply(len)

df["email_domain"] = df["email"].apply(lambda x: x.split("@")[1])

# Convert dictionary columns to string
df["address"] = df["address"].astype(str)

df["company"] = df["company"].astype(str)

# Load into SQLite
engine = create_engine("sqlite:///database/users.db")

df.to_sql("users", engine, if_exists="replace", index=False)

print("Data loaded successfully!")