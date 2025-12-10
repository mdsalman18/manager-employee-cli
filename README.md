# Manager-Employee CLI

A **console-based Python application** to manage managers and employees in a company. This CLI tool allows managers to create profiles, securely login, and perform CRUD operations on employee data.

---

## **Features**

### Manager:

* Create a new manager profile.
* Secure login and logout using password hashing (`bcrypt`).
* Store manager details in a MySQL database.

### Employee:

* Add new employees under a manager.
* View details of a specific employee.
* View all employees under a particular manager.
* Update employee information (name and role).
* Delete employee records.

---

## **Technologies Used**

* Python 3.10+
* MySQL
* `mysql-connector-python` (for database operations)
* `bcrypt` (for password hashing)
* `re` (for email validation)

---

## **Setup Instructions**

### 1. Clone the repository

```bash
git clone https://github.com/mdsalman18/manager-employee-cli.git
cd manager-employee-cli
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure MySQL Database

Create a MySQL database and tables:

```sql
CREATE DATABASE company;

USE company;

CREATE TABLE mgr_table (
    mgr_id INT AUTO_INCREMENT PRIMARY KEY,
    mgr_name VARCHAR(50),
    emailid VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    dept VARCHAR(50)
);

CREATE TABLE emp_table (
    empid INT AUTO_INCREMENT PRIMARY KEY,
    emp_name VARCHAR(50),
    role VARCHAR(50),
    reportingmgr VARCHAR(50)
);
```

### 4. Update Database Credentials

Update your database credentials in `database/db.py`:

```python
conn = connect(
    user='your_mysql_user',
    password='your_mysql_password',
    host='localhost',
    database='company'
)
```

### 5. Run the application

```bash
python app.py
```

---

## **Usage**

1. Start the program with `python app.py`.
2. Select option `1` to create a manager profile.
3. Select option `2` to login and manage employees.
4. Follow the prompts to add, read, update, or delete employee data.
5. Select option `3` to exit the program.

---

## **Validation**

* Emails are validated to ensure proper format and domain (`gmail`, `hotmail`, `yahoo`, `zoho`).
* Passwords are hashed using `bcrypt` for secure storage.

---

## **Requirements**

Install dependencies via `requirements.txt`:

```
mysql-connector-python>=8.0.0
bcrypt>=4.0.0
```

---

## **License**

This project is licensed under the MIT License.

---

## **Notes**

* Make sure your Python version is 3.10+ to support `match-case` statements.
* Ensure MySQL server is running before starting the application.
* Logging in is required to perform employee-related operations.

---

