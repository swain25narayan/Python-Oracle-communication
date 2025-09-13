import oracledb as odb
try:
    con=odb.connect("system/n123@localhost/XE")
    if con:
        cur=con.cursor()
        sql="create table orcdb(id int not null primary key,name varchar(20),sal float(12))"
        cur.execute(sql)
        print("relation created")
except odb.DatabaseError as db:
    print("Database error",db)