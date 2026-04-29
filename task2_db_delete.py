# Task 2: Delete an existing database in PostgreSQL using Python (psycopg2)
import psycopg2#import module psycopg2 for establishing connection;

#For handling errors occurs during the connection;
from psycopg2 import ProgrammingError, OperationalError


try:#try block contains connection string;
    connect=psycopg2.connect(dbname="postgres",user="postgres",password="krishn@2005",host="localhost",port="5432")
    #connection reference is stored inside the connect variable;

    print("Connection successful")#To check weather the connection is made or not;
    connect.autocommit = True  # It is necessary for deleting database that autocommit is true;

    cur = connect.cursor()  # cursor object;
    cur.execute('''drop database testdb;''')  # execute the query for database deletion;
    print("Database deleted")
    connect.commit()  # commit changes
    cur.close()  # close the cursor object;

    connect.close()  # it is used to close connection object;

except ModuleNotFoundError:#If module psycopg2 is not found;
    print("Module not found")

except ProgrammingError:#If there is some programming error in connection string;
    print("Programming Error")

except OperationalError:#If it fails to find the server it's port;
    print("Connection to server failed")

except Exception as e:#If any other error occur;
    print("Other error",e)

