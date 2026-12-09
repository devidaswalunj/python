import mysql.connector

conn = mysql.connector.connect(
    user="root",
    password="root",
    host="localhost",
    port=3306,
    database="pythondatabase"
)

cur = conn.cursor()

# # Create table
# query = """
# CREATE TABLE IF NOT EXISTS empdata(
#     empid INT PRIMARY KEY,
#     empname VARCHAR(30),
#     empsalary DECIMAL(10,2)
# )
# """

# cur.execute(query)
# print("Table created successfully")

# # Accept employee details
# empid = int(input("Enter employee ID: "))
# empname = input("Enter employee name: ")
# empsalary = float(input("Enter employee salary: "))

# # Insert employee details
# q = "INSERT INTO empdata(empid, empname, empsalary) VALUES(%s, %s, %s)"

# cur.execute(q, (empid, empname, empsalary))

# # Save changes
# conn.commit()

# print("Employee inserted successfully!")

# q="select * from empdata "
# cur.execute(q)
# for data in cur:
#     print(data)



#====update data====#
# empid = int(input("Enter employee ID: "))
# empsalary = float(input("Enter updated salary salary: "))
# q="update empdata set empsalary=%s where empid=%s;"
# cur.execute(q,(empsalary,empid))
# conn.commit()
# print("data update ")

#===delete data++++

empid = int(input("Enter employee ID for delete employee data : "))
q="delete from empdata where empid=%s;"
cur.execute(q,(empid))
conn.commit()
print("data delete")
q="select * from empdata "
cur.execute(q)
data=cur.fetchall()
print(data)




cur.close()
conn.close()