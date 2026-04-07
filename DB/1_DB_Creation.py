import mysql.connector as mc

mydb = mc.connect(
    host="localhost",
    user="root",
    password=""
)
mycursor = mydb.cursor()
mycursor.execute("create database demo_db")

if(mycursor):
    print("DB created")
else:
    print("DB not created")
