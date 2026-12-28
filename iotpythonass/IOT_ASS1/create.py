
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

sensor_id = int(input("Enter Sensor ID: "))
moisture = float(input("Enter moisture level: "))
location = input("Enter location: ")
temperature = float(input("Enter temperature: "))

query = """
INSERT INTO soil_moisture
(sensor_id, moisture_level, location, temperature)
VALUES (%s, %s, %s, %s)
"""

cur.execute(query, (sensor_id, moisture, location, temperature))

con.commit()

print("Sensor data inserted successfully!")

cur.close()
con.close()
