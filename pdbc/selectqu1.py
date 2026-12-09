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
q="select * from employees;"
cur.execute(q)
# data=cur.fetchall()
# for i in data:
#     print(i)

# data=cur.fetchmany(2)
# print(data)

while True:
    data=cur.fetchone()
    if data==None:
        break
print(data)

cur.close()
conn.close()
