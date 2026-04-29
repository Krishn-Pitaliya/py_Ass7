# Task 7: Delete a specific record from PostgreSQL table using Python
import psycopg2#import module psycopg2 for establishing connection;
#For handling errors occurs during the connection;
from psycopg2 import ProgrammingError, OperationalError

def delete_record(id):#Function for delete record;
    try:#try block contains connection string;
        connect=psycopg2.connect(dbname="postgres",user="postgres",password="krishn@2005",host="localhost",port="5432")
        #connection reference is stored inside the connect variable;
        print("Connection successful")#To check weather the connection is made or not;

        cur=connect.cursor()
        query='''delete from employees where ID=%s;'''
        cur.execute(query,(id,))#executing delete record query;
        print("Record deleted successfully")
        connect.commit()
        cur.close()
        connect.close()#it is use to close connection;

    except ModuleNotFoundError:#If module psycopg2 is not found;
        print("Module not found")
    except ProgrammingError:#If there is some programming error in connection string;
        print("Programming Error")
    except OperationalError:#If it fails to find the server or it's port;
        print("Connection to server failed")
    except Exception as e:#If any other error occur;
        print("Other error",e)

#To take input from user;
id=int(input("Enter id to delete employee record:"))
#call function;
delete_record(id)