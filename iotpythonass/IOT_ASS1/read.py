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

query = "SELECT * FROM soil_moisture"

cur.execute(query)

records = cur.fetchall()

for row in records:
    print(row)

cur.close()
con.close()
