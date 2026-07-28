CREATE TABLE airlines(
    airline_id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE routes(
    route_id SERIAL PRIMARY KEY,
    source_city TEXT NOT NULL,
    destination_city TEXT NOT NULL,
    UNIQUE(source_city, destination_city)
);

CREATE TABLE flights(
    flight_id SERIAL PRIMARY KEY,
    flight_code TEXT NOT NULL,
    airline_id INT REFERENCES airlines(airline_id),
    route_id INT REFERENCES routes(route_id),
    departure_time TEXT,
    arrival_time TEXT,
    stops TEXT,
    class TEXT,
    duration DEC(5,2),
    days_left INT,
    price INT
);