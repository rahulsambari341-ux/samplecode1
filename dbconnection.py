import mysql.connector

def getconnection():

    con= mysql.connector.connect(host="localhost", user="root", password="rahul@123", database="vit")
    return con

res=getconnection()
if res:
    print("connected")
else:
    print("not connected")