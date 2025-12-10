from mysql.connector import connect
from validation.pw_valid import password_hash,check_password

class Database:

    conn = connect(
        user = 'root',
        host = 'localhost',
        database = 'company',
        password = 'Salman@2003',
        use_pure = True
    )

    cursor = conn.cursor()
    is_login = False

    # Creating the funtion which add the new manager into database
    def create_mgr(self,name,email,password,dept):
        query = 'INSERT INTO mgr_table (mgr_name, emailid, password, dept) VALUES (%s,%s,%s,%s)'
        data = (name,email,password_hash(password),dept)
        self.cursor.execute(query,data)
        self.conn.commit()
        print(f"A New manager with a Email id - {email} is created successfully\n")


    # Creating the funtion which add the new manager into database
    def create_emp(self,name,role,reportingmgr):
        query = 'INSERT INTO emp_table (emp_name, role, reportingmgr) VALUES (%s,%s,%s)'
        data = (name,role,reportingmgr)
        self.cursor.execute(query,data)
        self.conn.commit()
        print(f"A New employee added under the Manager having- {reportingmgr} as manager id\n")

    # Method to make the manager login
    def login(self,email,password):
        query = 'SELECT emailid, password FROM mgr_table WHERE emailid= %s'
        data = (email,)
        self.cursor.execute(query,data)
        data = self.cursor.fetchone()
        if check_password(password,data[-1]):
            self.is_login = True
            print(f"A New manager with a Email id - {email} is login successfully\n")
        
        else:
            print("The password is incorrect try again with correct with one..\n")

    # Method to make the manager logout
    def logout(self):
        if self.is_login == True:
            self.is_login = False
            print(f"Manager Logged out successfully..\n")

        else:
            raise Exception("Manager already logint..\n")


#########################################################################################

 #Methods to fetch specific employee
    def get_spefici_employee(self,empid):
         
         if self.is_login == False:
             print("You have to login first to move a head\n")
             return
         query = ' SELECT * FROM emp_table WHERE empid = %s'
         data = (empid,)
         self.cursor.execute(query,data)
         data = self.cursor.fetchone()
         print(data)

    #Method to fetch All employee
    def get_all_employee(self,reportingmgr):
         
         if self.is_login == False:
             print("You have to login first to move a head\n")
             return
         query = 'SELECT * FROM emp_table WHERE reportingmgr = %s'
         data = (reportingmgr,)
         self.cursor.execute(query,data)
         data = self.cursor.fetchall()
         print(data)
    
    #Method to update Employee data
    def updating_emp(self,empid,empname,role):
         
         if self.is_login == False:
             print("You have to login first to move a head\n")
             return
         query = 'UPDATE emp_table SET emp_name = %s , role = %s WHERE empid = %s'
         data = (empname,role,empid)
         self.cursor.execute(query,data)
         self.conn.commit()
         print(f"Employee who having Employee id-{empid} details are updated successfully\n")

    #Method to delete employee data
    def delete_data(self,empid):
         
         if self.is_login == False:
             print("You have to login first to move a head")
             return
         query = 'DELETE FROM emp_table WHERE empid = %s'
         data = (empid,)
         self.cursor.execute(query,data)
         self.conn.commit()
         print(f"Employee who having Employee id-{empid} details are Deleted successfully\n")


