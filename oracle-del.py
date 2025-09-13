import oracledb as orc

try:
    con=orc.connect("system/n123@localhost/XE")
    cur=con.cursor()

    print(" emp details delete")
    id=int(input("Enter ur id:"))
    sql="delete from orcdb where id=%d"
    resp=cur.execute(sql %(id))
    con.commit()
    print("data removed ")

except orc.DatabaseError:
    print(orc.DatabaseError)
