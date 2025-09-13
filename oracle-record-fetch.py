import oracledb as orc

try:
    con=orc.connect("system/n123@localhost/XE")
    cur=con.cursor()

    print("emp detail are bellow")
    sql="select * from orcdb "
    cur.execute(sql)
    data=cur.fetchall()
    for rec in data:
        for val in rec:
            print(val,end="\t")
    print("\n")

except orc.DatabaseError:(
    print(orc.DatabaseError))