"""Run once. Creates two new tables: users and readings. Your imported tables are not touched."""
from db import connect

TABLES = ["""CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    phone CHAR(10) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    photo VARCHAR(60),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""",
          """CREATE TABLE IF NOT EXISTS readings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    city VARCHAR(50) NOT NULL,
    reading_date DATE NOT NULL,
    pm25 DECIMAL(5,2), pm10 DECIMAL(5,2), no2 DECIMAL(5,2),
    so2 DECIMAL(5,2), co DECIMAL(5,2), o3 DECIMAL(5,2),
    aqi INT NOT NULL,
    category VARCHAR(20) NOT NULL,
    main_pollutant VARCHAR(10) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id))"""]

conn = connect()
cur = conn.cursor()
for sql in TABLES:
    cur.execute(sql)
conn.commit()
print('Done. Tables users and readings are ready.')
cur.close()
conn.close()
