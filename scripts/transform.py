import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data)

# Handle null values
df.fillna("Unknown", inplace=True)

# Normalize names
df["name"] = df["name"].str.upper()

# Derived column 1
df["username_length"] = df["username"].apply(len)

# Derived column 2
df["email_domain"] = df["email"].apply(lambda x: x.split("@")[1])

print(df[["name", "username_length", "email_domain"]])