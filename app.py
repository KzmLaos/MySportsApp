import sqlite3
db = sqlite3.connect("mysports.db")
cursor = db.cursor()


def menu():
    print("Choose one of the options:\n1-QUERY\n2-INSERT\n3-UPDATE\n4-DELETE\n5-EXIT ")
    opt = int(input())
    if opt in [1,2,3,4,5]:
        return opt
    else:
        print("Invalid option")


def sub_menu_query():
    opt = int(input("Choose an option:\n1-Query customer\n2-Query orders"))
    if opt in [1,2]:
        return opt

def query_customers():

    sql_query = "SELECT name, IFNULL(repid,'None'), IFNULL(creditlimit, 0), IFNULL(comments, 'No comment') " \
                "FROM customer"
    cursor.execute(sql_query)
    all_rows = cursor.fetchall()
    if all_rows:
        print(f"{'Name': 15}\t{'Rep ID:5'}\t{'Credit Limit:12'}\t{'Comments:20'}")
        for row in all_rows:
            print(f"{row[0]:15}\t{row[1]:5}\t{row[2]:12}\t{row[3]:20}")
    else:
        print("no Results were fetched")
    db.close()

def query_orders(cname):
    sql_query = "SELECT c.name, i.prodid, i.itemtot " \
                "FROM customer c " \
                    "INNER JOIN ord o ON c.custid = o.custid " \
                "INNER JOIN item i ON i.ordid = o.ordid  " \
                "WHERE c.name = ?"
    cursor.execute(sql_query, (cname, ))
    all_rows = cursor.fetchall()
    if all_rows:
        print(f"{'Name':15}\t{'Prodid':8}\t{'Total':5}")
        for row in all_rows:
            print(f"{row[0]:15}\t{row[1]:8}\t{row[2]:5}")
    else:
        print(f"No results for {cname}")

def insert_customer():
    cname = input("Enter new customer name: ").upper()
    area = input("Enter area they are from: ").upper()
    sql_query = "SELECT empno, ename " \
                "FROM emp " \
                "WHERE job = 'SALESREP"
    cursor.execute(sql_query)
    rows = cursor.fetchall()
    if rows:
        for row in rows:
            print(f"{row[0]}-----{row[1]}")
    repid = input("Enter ID of their rep: ")
    cred_lim = input("Enter their credit limit: ")
    sql_insert = "INSERT INTO customer (name, area, repid, creditlimit " \
                 "VALUES (?, ?, ?, ?)"
    cursor.execute("PRAGMA foreign_keys=ON")
    try:
        cursor.execute(sql_insert, (cname, area, repid, cred_lim))
        print(f"Customer {cname} entered into database successfully")
    except db.Error:
        print("Customer could not be entered with this RepID")
        return
    db.commit()

def update_emp(enumber):
    sql_query = "SELECT ename " \
                "FROM emp " \
                "WHERE empno = ?"
    cursor.execute(sql_query, (enumber, ))
    x = cursor.fetchone()
    if x:
        sql_update = "UPDATE emp " \
                     "SET job = ? " \
                     "WHERE empno = ?"
        new_job = input(f"Enter new job for employee {enumber}: ").upper()
        cursor.execute(sql_update, (new_job, enumber))
        db.commit()
        print(f"The job of {x[0]} has been updated to {new_job}")
    else:
        print("Cannot update employee that does not exist. Duh!")

def delete_emp():
    name = input("Enter name of employee to be deleted: ")
    cursor.execute("PRAGMA foreign_keys = ON")
    sql_query = "SELECT empno " \
                "FROM emp " \
                "WHERE ename = UPPER(?)"

    cursor.execute(sql_query, (name, ))
    person = cursor.fetchone()
    if person:
        try:
            sql_delete = "DELETE FROM emp " \
                         "WHERE empno = ?"

            cursor.execute(sql_delete, (person[0], ))
            print(f"{name} has been deleted from database")
            db.commit()
        except db.Error:
            print(f"{name} is a SalesRep or a manager and cannot be deleted")
    else:
        print(f"{name} is not found in the database!")
def run():
    while True:
        print("Welcome to MysportsAPP")
        opt = menu()
        if opt == 1:
            opt2 = sub_menu_query()
            if opt2 == 1:
                query_customers()
            elif opt2 == 2:
                name = input("Enter name of a customer, whose orders you would like to see: ")
                query_orders(name)
        elif opt == 2:
            insert_customer()
        elif opt == 3:
            empno = int(input("Enter employee number whose job are to be updated: "))
            update_emp(empno)
        elif opt == 4:
            delete_emp()
        elif opt == 5:
            db.close()
            break


