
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

sensor_id = int(input("Enter Sensor ID to delete: "))

query = """
DELETE FROM soil_moisture
WHERE sensor_id = %s
"""

cur.execute(query, (sensor_id,))

con.commit()

if cur.rowcount > 0:
    print("Sensor data deleted successfully!")
else:
    print("Sensor ID not found!")

cur.close()
con.close()