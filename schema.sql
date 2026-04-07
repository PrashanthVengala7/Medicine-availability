CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT DEFAULT 'user',
    pharmacy_name TEXT,
    last_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(pharmacy_name) REFERENCES pharmacies(name)
);

CREATE TABLE IF NOT EXISTS medicines(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT 
);

CREATE TABLE IF NOT EXISTS pharmacies(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT  NOT NULL,
    address TEXT NOT NULL,
    phone INTEGER NOT NULL,
    location TEXT NOT NULL,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS availability(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_id INTEGER,
    pharmacy_id INTEGER,
    status TEXT CHECK(status IN ('Available','Out of Stock')) NOT NULL,
    last_updated DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (medicine_id) REFERENCES medicines(id),
    FOREIGN KEY (pharmacy_id) REFERENCES pharmacies(id),
    UNIQUE(medicine_id,pharmacy_id)
);

CREATE TABLE IF NOT EXISTS saved_medicines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    medicine_id INTEGER,
    saved_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(medicine_id) REFERENCES medicines(id)
);


