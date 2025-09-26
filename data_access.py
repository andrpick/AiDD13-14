"""
Data Access Layer (DAL) for the Employee Management System
Handles all database operations
"""

import sqlite3
from typing import List, Optional
from models import Employee, Department


class DatabaseConnection:
    """Database connection manager"""
    
    def __init__(self, db_path: str = "employees.db"):
        self.db_path = db_path
    
    def get_connection(self):
        """Get database connection"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as e:
            raise Exception(f"Database connection failed: {str(e)}")


class DepartmentDAL:
    """Data Access Layer for Department operations"""
    
    def __init__(self, db_connection: DatabaseConnection):
        self.db = db_connection
    
    def get_all_departments(self) -> List[Department]:
        """Get all departments"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM departments ORDER BY id")
            rows = cursor.fetchall()
            return [Department(id=row['id'], name=row['name']) for row in rows]
    
    def get_department_by_id(self, department_id: int) -> Optional[Department]:
        """Get department by ID"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM departments WHERE id = ?", (department_id,))
            row = cursor.fetchone()
            if row:
                return Department(id=row['id'], name=row['name'])
            return None
    
    def department_exists(self, department_id: int) -> bool:
        """Check if department exists"""
        return self.get_department_by_id(department_id) is not None


class EmployeeDAL:
    """Data Access Layer for Employee operations"""
    
    def __init__(self, db_connection: DatabaseConnection):
        self.db = db_connection
    
    def get_all_employees(self) -> List[Employee]:
        """Get all employees with department information"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT e.id, e.name, e.department_id, e.salary, e.hire_date,
                       d.id as dept_id, d.name as dept_name
                FROM employees e
                LEFT JOIN departments d ON e.department_id = d.id
                ORDER BY e.id
            """)
            rows = cursor.fetchall()
            employees = []
            for row in rows:
                department = Department(id=row['dept_id'], name=row['dept_name']) if row['dept_id'] else None
                # Split name into first and last name
                name_parts = row['name'].split(' ', 1)
                first_name = name_parts[0] if name_parts else ""
                last_name = name_parts[1] if len(name_parts) > 1 else ""
                
                employee = Employee(
                    id=row['id'],
                    first_name=first_name,
                    last_name=last_name,
                    department_id=row['department_id'],
                    salary=row['salary'],
                    hire_date=row['hire_date'],
                    department=department
                )
                employees.append(employee)
            return employees
    
    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        """Get employee by ID"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT e.id, e.name, e.department_id, e.salary, e.hire_date,
                       d.id as dept_id, d.name as dept_name
                FROM employees e
                LEFT JOIN departments d ON e.department_id = d.id
                WHERE e.id = ?
            """, (employee_id,))
            row = cursor.fetchone()
            if row:
                department = Department(id=row['dept_id'], name=row['dept_name']) if row['dept_id'] else None
                # Split name into first and last name
                name_parts = row['name'].split(' ', 1)
                first_name = name_parts[0] if name_parts else ""
                last_name = name_parts[1] if len(name_parts) > 1 else ""
                
                return Employee(
                    id=row['id'],
                    first_name=first_name,
                    last_name=last_name,
                    department_id=row['department_id'],
                    salary=row['salary'],
                    hire_date=row['hire_date'],
                    department=department
                )
            return None
    
    def get_employees_by_department(self, department_id: int) -> List[Employee]:
        """Get employees by department"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT e.id, e.name, e.department_id, e.salary, e.hire_date,
                       d.id as dept_id, d.name as dept_name
                FROM employees e
                LEFT JOIN departments d ON e.department_id = d.id
                WHERE e.department_id = ?
                ORDER BY e.id
            """, (department_id,))
            rows = cursor.fetchall()
            employees = []
            for row in rows:
                department = Department(id=row['dept_id'], name=row['dept_name']) if row['dept_id'] else None
                # Split name into first and last name
                name_parts = row['name'].split(' ', 1)
                first_name = name_parts[0] if name_parts else ""
                last_name = name_parts[1] if len(name_parts) > 1 else ""
                
                employee = Employee(
                    id=row['id'],
                    first_name=first_name,
                    last_name=last_name,
                    department_id=row['department_id'],
                    salary=row['salary'],
                    hire_date=row['hire_date'],
                    department=department
                )
                employees.append(employee)
            return employees
    
    def create_employee(self, employee: Employee) -> Employee:
        """Create new employee"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO employees (name, department_id, salary, hire_date)
                VALUES (?, ?, ?, ?)
            """, (employee.get_full_name(), employee.department_id, employee.salary, employee.hire_date))
            employee.id = cursor.lastrowid
            conn.commit()
            return employee
    
    def update_employee(self, employee: Employee) -> bool:
        """Update existing employee"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE employees 
                SET name = ?, department_id = ?, salary = ?, hire_date = ?
                WHERE id = ?
            """, (employee.get_full_name(), employee.department_id, employee.salary, employee.hire_date, employee.id))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_employee(self, employee_id: int) -> bool:
        """Delete employee"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def employee_exists(self, employee_id: int) -> bool:
        """Check if employee exists"""
        return self.get_employee_by_id(employee_id) is not None
