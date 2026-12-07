import mysql.connector 
conn=mysql.connector.connect(user="root",  password="root" , host="localhost" ,port=3306, database="classicmodels")
print(conn)
cur=conn.cursor()
showtables="show tables;"
cur.execute(showtables)
for tables in cur:
    print(tables)


cur.close()
conn.close()