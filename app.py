from database.db import Database
from manager.manager import ManagerData
from employee.employee import EmployeeData

# This is the databse object
db_obj = Database()

# This is the Manager object
mgr_obj = ManagerData(db_obj)

# This is the Employee object
emp_obj = EmployeeData(db_obj)


while True:

    select = int(input("""============ Select the number from below options ============
                        
                        1.To Create New Manager Profile
                        
                        2.To perform CRUD Operations on Employee table
                       
                        3.To Exit
                       
                        Your Chioce is :- """))

    match select:

        case 1:
            name = input("\nEnter Manager Name : ").strip()
            email = input("Enter Manager Emil : ").strip()
            password = input("Enter Password : ").strip()
            dept = input("Enter Manager Department : ").strip()
            mgr_obj.create_mgr_object(name,email,password,dept)
        
        case 2: 
            if not db_obj.is_login:
                print("\nLogin to perform crud operations on Employee table\n")
                email = input("Enter your mail id : ").strip()
                password = input("Enter your password : ").strip()
                db_obj.login(email,password)
                
                while db_obj.is_login:

                    select1 = int(input("""

                    ============ SELECT THE BELOW OPTIONS TO WORK WITH EMPLOYEE DABLE ============
                        1.To creating an Employee
                                                            
                        2.To Read a spesific Employee data
                        
                        3.To Read All Employee's under the particular manager
                        
                        4.To Updatinng the Employe Name and Role
                        
                        5.To Deleteting the specific Employee record
                        
                        6.To logout
                            
                        Your Chioce is :- """))   


                    match select1:
                        
                        case 1:
                            name = input("\nEnter Empployee name : ").strip()
                            role = input("Enter Empployee role : ").strip()
                            reportingmgr = input("Enter Empployee reportin manager : ").strip()
                            emp_obj.create_emp_object(name,role,reportingmgr)

                        case 2:
                            id = input("\nEnter Empployee Id : ").strip()
                            mgr_obj.get_single_employee(id)

                        case 3:
                            reportingmgr = input("\nEnter Empployee reporting manager : ").strip()
                            mgr_obj.get_all_employee(reportingmgr)

                        case 4:
                            empid = int(input("\nEnter Empployee id : ").strip())
                            empname = input("Enter Employee name : ").strip()
                            role = input("Enter Empployee role : ").strip()
                            mgr_obj.updating_employee(empid,empname, role)

                        case 5:
                            empid = int(input("\nEnter Empployee id : ").strip())
                            mgr_obj.delete_employee(empid)

                        case 6:
                            db_obj.logout()
                            break

                        case _:
                            print("Select the proper Option Dude...!\n")
        case 3:
            break

        case _:
            print("Select correct options...\n")







