import oracledb as orc

try:
    con=orc.connect("system/n123@localhost/XE")
    cur=con.cursor()
    while(True):
        print("Enter emp detail sto save data!!")
        id=int(input("Enter ur id:"))
        name=input("Entr name:")
        sal=float(input("Enter sal:"))
        sql="insert into orcdb values(%d,'%s',%f)"
        resp=cur.execute(sql %(id,name,sal))
        con.commit()
        print("data saveed ")

        ae=input("Enter @ to leave:")
        if ae=="@":
            break

except orc.DatabaseError as orcdb:
    print(orcdb)