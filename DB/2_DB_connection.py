import mysql.connector as mc

mydb = mc.connect(
    host="localhost",
    user="root",
    password="",
    database="demo_db"
)

mycursor = mydb.cursor()
if(mycursor):
    print("Db connection")

