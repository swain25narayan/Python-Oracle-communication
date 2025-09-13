import oracledb as orc

try:
    con=orc.connect("system/n123@localhost/XE")
    cur=con.cursor()
    while(True):
        print(" emp detail update save data!!")
        print('-'*20)
        id=int(input("Enter ur id:"))
        qry="select * from orcdb where id=%d"
        cur.execute(qry %(id))
        data=cur.fetchone()
        for i in data:
            print(i)

        print('='*20)
        name=input("Entr name:")
        sal=float(input("Enter sal:"))
        sql="update orcdb set id=%d ,name='%s',sal=%f where id=%d"
        cur.execute(sql %(id,name,sal,id))
        con.commit()
        print("data updated saveed ")

        ae=input("Enter @ to leave:")
        if ae=="@":
            break

except orc.DatabaseError:
    print(orc.DatabaseError)