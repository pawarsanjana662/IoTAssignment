import mysql.connector


con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="iotaug26"

)

if con.is_connected():
    print("MySQL Database connected successfully!")

con.close()
