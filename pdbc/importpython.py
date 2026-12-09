import mysql
import mysql.connector 

conn=mysql.connector.connect(user="root",  password="root" , host="localhost" ,port=3306)
print(conn)

cur=conn.cursor()
q="use pythondatabase"
cur.execute(q)

#cursor.fetchone()
#cursor.fetchall()
#cursor.fetch(n)
q="select * from employee;"
cur.execute(q)
data=cur.fetchall()
print(data)

cur.close()
conn.close()
