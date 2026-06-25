import requests
import pandas as pd
from sqlalchemy import create_engine
import logging

# Logging setup
logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

try:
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

    df["address"] = df["address"].astype(str)

    df["company"] = df["company"].astype(str)

    # Load
    engine = create_engine("sqlite:///database/users.db")

    df.to_sql("users", engine, if_exists="replace", index=False)

    # Log success
    logging.info(f"Pipeline Success - Rows Loaded: {len(df)}")

    print("Pipeline completed successfully!")

except Exception as e:

    logging.error(f"Pipeline Failed: {str(e)}")

    print("Pipeline failed!")

    print("Actual Error:", e)