import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="iotaug26"
)

if con.is_connected():
    print("MySQL Database connected successfully!")

cur = con.cursor()

sensor_id = int(input("Enter Sensor ID to update: "))
moisture = float(input("Enter new moisture level: "))

query = """
UPDATE soil_moisture
SET moisture_level = %s
WHERE sensor_id = %s
"""

cur.execute(query, (moisture, sensor_id))

con.commit()

if cur.rowcount > 0:
    print("Sensor data updated successfully!")
else:
    print("Sensor ID not found!")

cur.close()
con.close()
