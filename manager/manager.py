from validation.email_valid import email_validator
class ManagerData:

    def __init__(self,db):
        self.db = db
    
    # Creating a method which stores the manager data
    def create_mgr_object(self,name,email,password,dept):
        self.name = name
        if email_validator(email):
            self.email = email
            self.password = password
            self.dept = dept
            self.db.create_mgr(self.name, self.email, self.password, self.dept)

        else:
            print("Check your mail properly..")

    # Creating a method which fetch the single employee data
    def get_single_employee(self,empid):
        self.empid = empid
        self.db.get_spefici_employee(self.empid)

    # Creating a method which fetch the all employee data under specific manager
    def get_all_employee(self,reportingmgr):
        self.reportingmgr = reportingmgr
        self.db.get_all_employee(self.reportingmgr)

    # Creating a method which update the specific employee data under specific manager
    def updating_employee(self,empdi,empname,role):
        self.empdi = empdi
        self.empname = empname
        self.role = role
        self.db.updating_emp( self.empdi,self.empname, self.role)
    
    # Creating a method which delete the specific employee data under specific manager
    def delete_employee(self,empid):
        self.empid = empid
        self.db.delete_data(self.empdi)




    