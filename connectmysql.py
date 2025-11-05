host='localhost'
user='root'
passwd='Confirm123_'

import mysql.connector as mysql

db= mysql.connect(
    host=host,
    user=user,
    passwd=passwd
)

