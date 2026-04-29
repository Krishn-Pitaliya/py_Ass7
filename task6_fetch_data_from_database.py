# Task 6: Retrieve (fetch) all records from PostgreSQL table using Python
import psycopg2#import module psycopg2 for establishing connection;
#For handling errors occurs during the connection;
from psycopg2 import ProgrammingError, OperationalError

try:#try block contains connection string;
       connect=psycopg2.connect(dbname="postgres",user="postgres",password="krishn@2005",host="localhost",port="5432")
       #connection reference is stored inside the connect variable;
       print("Connection successful")#To check weather the connection is made or not;

       cur = connect.cursor()#create object of cursor;
       cur.execute('''select * from employees;''')#executing fetch record query;

       connect.commit()#commit the changes;

       if cur.rowcount>0:#returns that table has how many record;
            print("Record fetch successfully successfully")
            rows=cur.fetchall()#To fetch all records of table;
            for row in rows:#Printing one by one record;
                print(f"Name:{row[0]} ID:{row[1]} Age:{row[2]}")
       else:#if table has no record
           print("No record found")

       cur.close()#close the object of cursor
       connect.close()#it is use to close connection;

except ModuleNotFoundError:#If module psycopg2 is not found;
       print("Module not found")
except ProgrammingError:#If there is some programming error in connection string;
       print("Programming Error")
except OperationalError:#If it fails to find the server or it's port;
       print("Connection to server failed")
except Exception as e:#If any other error occur;
    print("Other error",e)