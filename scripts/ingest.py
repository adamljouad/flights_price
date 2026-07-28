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
    cur.execute("INSERT INTO airlines (name) VALUES (%s)", (a,))

conn.commit()