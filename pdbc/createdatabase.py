
import mysql.connector 
conn=mysql.connector.connect(user="root",  password="root" , host="localhost" ,port=3306)
print(conn)

cur=conn.cursor()
# q="create database pythondatabase;"
# cur.execute(q)

q="use pythondatabase"
cur.execute(q)

# q="create table Employees(eid int, ename varchar(20) , esalary decimal(10));"
# cur.execute(q)

# q="show tables;"
# cur.execute(q)
# for tables in cur:
#     print(tables)

# q="insert into employees(eid, ename, esalary) values(101,'om',25000) ,(104,'sagar',40000), (105, 'tom', 35000), (106,'sai',55000);"
# cur.execute(q)
#q="update employees set esalary=50000 where eid=101;"
q="delete from employees where eid=103"
cur.execute(q)
conn.commit()
cur.close()
conn.close()