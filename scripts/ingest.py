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

cur.execute("SELECT airline_id, name FROM airlines")
airline_map = {name: airline_id for airline_id, name in cur.fetchall()}

cur.execute("SELECT route_id, source_city, destination_city FROM routes")
routes_map = {(source_city, destination_city): route_id for route_id, source_city, destination_city in cur.fetchall()}

for i, (_, row) in enumerate(df.iterrows()):
    airline_id = airline_map[row["airline"]]
    route_id = routes_map[(row["source_city"], row["destination_city"])]
    cur.execute(
        "INSERT INTO flights (flight_code, airline_id, route_id, departure_time, arrival_time, stops, class, duration, days_left, price) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s) ON CONFLICT DO NOTHING",
        (
            row["flight"],
            airline_id,
            route_id,
            row["departure_time"],
            row["arrival_time"],
            row["stops"],
            row["class"],
            row["duration"],
            row["days_left"],
            row["price"]
        )
    )
    if i % 10000 == 0:
        print(f"Inserite {i} righe...")

conn.commit()