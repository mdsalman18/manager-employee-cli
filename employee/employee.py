class EmployeeData:

    def __init__(self,db):
        self.db = db
    
    # Creating a method which stores the employee data
    def create_emp_object(self,name,role,reportingmgr):
        self.name = name
        self.role = role
        self.reportingmgr = reportingmgr
        self.db.create_emp(self.name, self.role, self.reportingmgr)