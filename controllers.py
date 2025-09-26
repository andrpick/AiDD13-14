"""
Controller classes for the Employee Management System
Contains business logic and coordinates between models and views
"""

from typing import List, Optional
from models import Employee, Department
from data_access import DatabaseConnection, EmployeeDAL, DepartmentDAL


class EmployeeController:
    """Controller for employee operations"""
    
    def __init__(self):
        self.db_connection = DatabaseConnection()
        self.employee_dal = EmployeeDAL(self.db_connection)
        self.department_dal = DepartmentDAL(self.db_connection)
    
    def get_all_employees(self) -> List[Employee]:
        """Get all employees"""
        return self.employee_dal.get_all_employees()
    
    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        """Get employee by ID"""
        return self.employee_dal.get_employee_by_id(employee_id)
    
    def get_employees_by_department(self, department_id: int) -> List[Employee]:
        """Get employees by department"""
        return self.employee_dal.get_employees_by_department(department_id)
    
    def create_employee(self, first_name: str, last_name: str, department_id: int, salary: float, hire_date: str) -> dict:
        """Create new employee with comprehensive validation"""
        # Validate first name
        if not first_name or not first_name.strip():
            return {"success": False, "message": "First name is required"}
        
        first_name = first_name.strip()
        if len(first_name) < 2:
            return {"success": False, "message": "First name must be at least 2 characters long"}
        
        if len(first_name) > 25:
            return {"success": False, "message": "First name must be no more than 25 characters long"}
        
        # Validate last name
        if not last_name or not last_name.strip():
            return {"success": False, "message": "Last name is required"}
        
        last_name = last_name.strip()
        if len(last_name) < 2:
            return {"success": False, "message": "Last name must be at least 2 characters long"}
        
        if len(last_name) > 25:
            return {"success": False, "message": "Last name must be no more than 25 characters long"}
        
        # Check for duplicate names (case-insensitive)
        full_name = f"{first_name} {last_name}"
        existing_employees = self.employee_dal.get_all_employees()
        for emp in existing_employees:
            if emp.get_full_name().lower() == full_name.lower():
                return {"success": False, "message": f"An employee with the name '{full_name}' already exists"}
        
        # Validate department
        if not self.department_dal.department_exists(department_id):
            return {"success": False, "message": f"Department ID {department_id} does not exist"}
        
        # Validate salary
        if salary < 0:
            return {"success": False, "message": "Salary cannot be negative"}
        
        if salary > 10000000:  # 10 million
            return {"success": False, "message": "Salary seems unreasonably high. Please verify the amount"}
        
        # Validate hire date
        if not hire_date or not hire_date.strip():
            return {"success": False, "message": "Hire date is required"}
        
        hire_date = hire_date.strip()
        
        # Additional date validation
        from datetime import datetime, date
        try:
            parsed_date = datetime.strptime(hire_date, '%Y-%m-%d').date()
            today = date.today()
            
            if parsed_date > today:
                return {"success": False, "message": "Hire date cannot be in the future"}
            
            # Check if date is not too far in the past (more than 50 years)
            if parsed_date < date(today.year - 50, 1, 1):
                return {"success": False, "message": "Hire date seems too far in the past. Please verify"}
                
        except ValueError:
            return {"success": False, "message": "Invalid hire date format. Please use YYYY-MM-DD"}
        
        try:
            # Create employee object
            employee = Employee(
                first_name=first_name,
                last_name=last_name,
                department_id=department_id,
                salary=salary,
                hire_date=hire_date
            )
            
            # Save to database
            created_employee = self.employee_dal.create_employee(employee)
            
            # Get department info for the response
            department = self.department_dal.get_department_by_id(department_id)
            created_employee.department = department
            
            return {
                "success": True, 
                "message": f"Employee '{created_employee.get_full_name()}' created successfully with ID {created_employee.id}",
                "employee": created_employee
            }
        
        except Exception as e:
            return {"success": False, "message": f"Error creating employee: {str(e)}"}
    
    def update_employee(self, employee_id: int, first_name: str, last_name: str, department_id: int, salary: float, hire_date: str) -> dict:
        """Update existing employee with comprehensive validation"""
        # Check if employee exists
        if not self.employee_dal.employee_exists(employee_id):
            return {"success": False, "message": f"Employee with ID {employee_id} does not exist"}
        
        # Validate first name
        if not first_name or not first_name.strip():
            return {"success": False, "message": "First name is required"}
        
        first_name = first_name.strip()
        if len(first_name) < 2:
            return {"success": False, "message": "First name must be at least 2 characters long"}
        
        if len(first_name) > 25:
            return {"success": False, "message": "First name must be no more than 25 characters long"}
        
        # Validate last name
        if not last_name or not last_name.strip():
            return {"success": False, "message": "Last name is required"}
        
        last_name = last_name.strip()
        if len(last_name) < 2:
            return {"success": False, "message": "Last name must be at least 2 characters long"}
        
        if len(last_name) > 25:
            return {"success": False, "message": "Last name must be no more than 25 characters long"}
        
        # Check for duplicate names (case-insensitive) excluding current employee
        full_name = f"{first_name} {last_name}"
        existing_employees = self.employee_dal.get_all_employees()
        for emp in existing_employees:
            if emp.id != employee_id and emp.get_full_name().lower() == full_name.lower():
                return {"success": False, "message": f"An employee with the name '{full_name}' already exists"}
        
        # Validate department
        if not self.department_dal.department_exists(department_id):
            return {"success": False, "message": f"Department ID {department_id} does not exist"}
        
        # Validate salary
        if salary < 0:
            return {"success": False, "message": "Salary cannot be negative"}
        
        if salary > 10000000:  # 10 million
            return {"success": False, "message": "Salary seems unreasonably high. Please verify the amount"}
        
        # Validate hire date
        if not hire_date or not hire_date.strip():
            return {"success": False, "message": "Hire date is required"}
        
        hire_date = hire_date.strip()
        
        # Additional date validation
        from datetime import datetime, date
        try:
            parsed_date = datetime.strptime(hire_date, '%Y-%m-%d').date()
            today = date.today()
            
            if parsed_date > today:
                return {"success": False, "message": "Hire date cannot be in the future"}
            
            # Check if date is not too far in the past (more than 50 years)
            if parsed_date < date(today.year - 50, 1, 1):
                return {"success": False, "message": "Hire date seems too far in the past. Please verify"}
                
        except ValueError:
            return {"success": False, "message": "Invalid hire date format. Please use YYYY-MM-DD"}
        
        try:
            # Create updated employee object
            employee = Employee(
                id=employee_id,
                first_name=first_name,
                last_name=last_name,
                department_id=department_id,
                salary=salary,
                hire_date=hire_date
            )
            
            # Update in database
            success = self.employee_dal.update_employee(employee)
            
            if success:
                # Get updated employee with department info
                updated_employee = self.employee_dal.get_employee_by_id(employee_id)
                return {
                    "success": True,
                    "message": f"Employee '{updated_employee.get_full_name()}' updated successfully",
                    "employee": updated_employee
                }
            else:
                return {"success": False, "message": "Failed to update employee"}
        
        except Exception as e:
            return {"success": False, "message": f"Error updating employee: {str(e)}"}
    
    def delete_employee(self, employee_id: int) -> dict:
        """Delete employee with validation"""
        # Check if employee exists
        if not self.employee_dal.employee_exists(employee_id):
            return {"success": False, "message": f"Employee with ID {employee_id} does not exist"}
        
        try:
            # Get employee info before deletion for confirmation message
            employee = self.employee_dal.get_employee_by_id(employee_id)
            employee_name = employee.get_full_name() if employee else f"ID {employee_id}"
            
            # Delete from database
            success = self.employee_dal.delete_employee(employee_id)
            
            if success:
                return {"success": True, "message": f"Employee '{employee.get_full_name()}' deleted successfully"}
            else:
                return {"success": False, "message": "Failed to delete employee"}
        
        except Exception as e:
            return {"success": False, "message": f"Error deleting employee: {str(e)}"}
    
    def get_employee_statistics(self) -> dict:
        """Get employee statistics"""
        employees = self.get_all_employees()
        
        if not employees:
            return {
                "total_employees": 0,
                "average_salary": 0,
                "departments": {}
            }
        
        total_employees = len(employees)
        total_salary = sum(emp.salary for emp in employees if emp.salary)
        average_salary = total_salary / total_employees if total_employees > 0 else 0
        
        # Count by department
        dept_counts = {}
        for emp in employees:
            dept_name = emp.get_department_name()
            dept_counts[dept_name] = dept_counts.get(dept_name, 0) + 1
        
        return {
            "total_employees": total_employees,
            "average_salary": round(average_salary, 2),
            "departments": dept_counts
        }


class DepartmentController:
    """Controller for department operations"""
    
    def __init__(self):
        self.db_connection = DatabaseConnection()
        self.department_dal = DepartmentDAL(self.db_connection)
    
    def get_all_departments(self) -> List[Department]:
        """Get all departments"""
        return self.department_dal.get_all_departments()
    
    def get_department_by_id(self, department_id: int) -> Optional[Department]:
        """Get department by ID"""
        return self.department_dal.get_department_by_id(department_id)
