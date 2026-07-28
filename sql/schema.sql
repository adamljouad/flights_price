CREATE TABLE airlines(
    airline_id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE routes(
    route_id SERIAL PRIMARY KEY,
    source_city TEXT NOT NULL,
    desintation_city TEXT NOT NULL
);