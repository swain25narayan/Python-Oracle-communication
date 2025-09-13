import oracledb as odb
try:
    con=odb.connect("system/n123@localhost/XE")
    if con:
        print("connceted database")

except odb.DatabaseError as db:

    print("Database error",db)