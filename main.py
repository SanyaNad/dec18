import sqlite3

connection = sqlite3.connect("drones.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT id, name, battery, mission
    FROM drones
""")

drones = cursor.fetchall()

for drone_id, name, battery, mission in drones:
    print(f"№{drone_id}. {name} - battery: {battery}%; mission: {mission}")

cursor.execute("""
    SELECT name, battery, mission
    FROM drones
    WHERE battery >= 50
    ORDER BY battery
""")

drones = cursor.fetchall()

for name, battery, mission in drones:
    print(f"{name} - battery: {battery}%; mission: {mission}")

connection.close()