import mysql.connector

conn=mysql.connector.connect(user="root", password="root" ,host="localhost" ,port=3306 )
print(conn)

cur=conn.cursor()
