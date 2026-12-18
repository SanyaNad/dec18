import sqlite3

connection = sqlite3.connect("drones.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS drones(
        id INTEGER PRIMARY KEY,
        name TEXT,
        battery INTEGER,
        mission TEXT
    )
""")

drones = [
    (1, "Orion", 80, "Exploring Mars"),
    (2, "Vega", 15, "Scanning the surface"),
    (3, "Nova", 55, "Delivering tools")
]

for drone in drones:
    cursor.execute("""
        INSERT OR IGNORE INTO drones
        (id, name, battery, mission)
        VALUES (?, ?, ?, ?)
    """, drone)

connection.commit()
connection.close()
print("The Table of drones has been created!")