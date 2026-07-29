import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    port= 5432,
    dbname="flight_price_db",
    user="flight_admin",
    password="flight_pw_2026"
)

cur = conn.cursor()
cur.execute("SELECT version();")
print(cur.fetchone())

df = pd.read_csv("data/Clean_Dataset.csv")
airline = df["airline"].unique()

for a in airline:
    cur.execute("INSERT INTO airlines (name) VALUES (%s) ON CONFLICT DO NOTHING", (a,))

conn.commit()

routes = df[["source_city", "destination_city"]].drop_duplicates()
print(routes)

for _, row in routes.iterrows():
    cur.execute(
        "INSERT INTO routes (source_city, destination_city) VALUES (%s, %s) ON CONFLICT DO NOTHING",
        (row["source_city"], row["destination_city"])
    )

conn.commit()