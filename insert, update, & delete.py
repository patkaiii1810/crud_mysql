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
db.database="crudsimple"
# cursor.execute('''
#     create table data_customer(
#     ID INT NOT NULL AUTO_INCREMENT,
#     nama VARCHAR(100) NOT NULL,
#     alamat TEXT NOT NULL,
#     tanggal DATE,
#     PRIMARY KEY (ID)
#     );
# ''')
# db.commit()

cursor.execute('SHOW TABLES')
data=cursor.fetchall()
print(data)

#insert data
cursor.execute("INSERT INTO data_customer (nama,alamat) VALUES ('putin', 'russia')")
db.commit()

#update data
cursor.execute("UPDATE data_customer SET nama='trump' WHERE id='2'")

#delete data
cursor.execute("DELETE FROM data_customer WHERE id='1'")

cursor.execute("SELECT * FROM data_customer")
data = cursor.fetchall()
for row in data:
    print(row)
