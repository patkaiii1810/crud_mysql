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
cursor.execute('''
    create table data_customer(
    ID INT NOT NULL AUTO_INCREMENT,
    nama VARCHAR(100) NOT NULL,
    alamat TEXT NOT NULL,
    tanggal DATE,
    PRIMARY KEY (ID)
    );
''')
db.commit()

cursor.execute('SHOW TABLES')
data=cursor.fetchall()
print(data)
