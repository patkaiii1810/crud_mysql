host='localhost'
user='root'
passwd='Confirm123_'

import mysql.connector as mysql

db= mysql.connect(
    host=host,
    user=user,
    passwd=passwd
)

cursor=db.cursor()
cursor.execute('create database crudsimple')
cursor.execute('SHOW DATABASES')
data=cursor.fetchall()
print(data)