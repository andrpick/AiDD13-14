"""
View classes for the Employee Management System
Handles user interface and display logic
"""

import os
from typing import List, Optional
from models import Employee, Department
from controllers import EmployeeController, DepartmentController


class BaseView:
    """Base view class with common functionality"""
    
    @staticmethod
    def clear_screen():
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def display_header(title: str):
        """Display a formatted header"""
        print("=" * 60)
        print(f" {title}")
        print("=" * 60)
    
    @staticmethod
    def display_message(message: str, message_type: str = "info"):
        """Display a formatted message"""
        if message_type == "error":
            print(f"❌ ERROR: {message}")
        elif message_type == "success":
            print(f"✅ SUCCESS: {message}")
        elif message_type == "warning":
            print(f"⚠️  WARNING: {message}")
        else:
            print(f"ℹ️  INFO: {message}")
    
    @staticmethod
    def get_user_input(prompt: str, required: bool = True, min_length: int = 1, max_length: int = 100) -> str:
        """Get user input with validation"""
        while True:
            value = input(prompt).strip()
            if not value and required:
                print("This field is required. Please try again.")
                continue
            if value and len(value) < min_length:
                print(f"Input must be at least {min_length} characters long.")
                continue
            if value and len(value) > max_length:
                print(f"Input must be no more than {max_length} characters long.")
                continue
            return value
    
    @staticmethod
    def get_numeric_input(prompt: str, min_value: Optional[float] = None, max_value: Optional[float] = None, 
                         allow_decimal: bool = True) -> float:
        """Get numeric input with validation"""
        while True:
            try:
                value = float(input(prompt))
                if min_value is not None and value < min_value:
                    print(f"Value must be at least {min_value}. Please try again.")
                    continue
                if max_value is not None and value > max_value:
                    print(f"Value must be at most {max_value}. Please try again.")
                    continue
                if not allow_decimal and value != int(value):
                    print("This field requires a whole number. Please try again.")
                    continue
                return value
            except ValueError:
                print("Please enter a valid number.")
    
    @staticmethod
    def get_first_name() -> str:
        """Get first name with validation"""
        while True:
            first_name = input("First Name: ").strip()
            if not first_name:
                print("First name is required. Please try again.")
                continue
            if len(first_name) < 2:
                print("First name must be at least 2 characters long.")
                continue
            if len(first_name) > 25:
                print("First name must be no more than 25 characters long.")
                continue
            if not first_name.replace("-", "").replace("'", "").isalpha():
                print("First name can only contain letters, hyphens, and apostrophes.")
                continue
            return first_name
    
    @staticmethod
    def get_last_name() -> str:
        """Get last name with validation"""
        while True:
            last_name = input("Last Name: ").strip()
            if not last_name:
                print("Last name is required. Please try again.")
                continue
            if len(last_name) < 2:
                print("Last name must be at least 2 characters long.")
                continue
            if len(last_name) > 25:
                print("Last name must be no more than 25 characters long.")
                continue
            if not last_name.replace("-", "").replace("'", "").isalpha():
                print("Last name can only contain letters, hyphens, and apostrophes.")
                continue
            return last_name
    
    @staticmethod
    def get_department_id(available_departments: list) -> int:
        """Get department ID with validation"""
        while True:
            try:
                dept_id = int(input("Department ID: "))
                if dept_id not in [dept.id for dept in available_departments]:
                    print(f"Invalid department ID. Please choose from: {[dept.id for dept in available_departments]}")
                    continue
                return dept_id
            except ValueError:
                print("Please enter a valid department ID number.")
    
    @staticmethod
    def get_salary() -> float:
        """Get salary with validation"""
        while True:
            try:
                salary = float(input("Salary: $"))
                if salary < 0:
                    print("Salary cannot be negative. Please try again.")
                    continue
                if salary < 20000:
                    print("Salary seems too low. Please confirm this is correct.")
                    confirm = input("Is this salary correct? (yes/no): ").lower()
                    if confirm not in ['yes', 'y']:
                        continue
                if salary > 1000000:
                    print("Salary seems very high. Please confirm this is correct.")
                    confirm = input("Is this salary correct? (yes/no): ").lower()
                    if confirm not in ['yes', 'y']:
                        continue
                return salary
            except ValueError:
                print("Please enter a valid salary amount.")
    
    @staticmethod
    def get_hire_date() -> str:
        """Get hire date with validation"""
        import re
        from datetime import datetime, date
        
        while True:
            hire_date = input("Hire Date (YYYY-MM-DD): ").strip()
            if not hire_date:
                print("Hire date is required. Please try again.")
                continue
            
            # Check format
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', hire_date):
                print("Date must be in YYYY-MM-DD format. Please try again.")
                continue
            
            try:
                # Validate date
                parsed_date = datetime.strptime(hire_date, '%Y-%m-%d').date()
                today = date.today()
                
                # Check if date is not in the future
                if parsed_date > today:
                    print("Hire date cannot be in the future. Please try again.")
                    continue
                
                # Check if date is not too far in the past (more than 50 years)
                if parsed_date < date(today.year - 50, 1, 1):
                    print("Hire date seems too far in the past. Please confirm this is correct.")
                    confirm = input("Is this hire date correct? (yes/no): ").lower()
                    if confirm not in ['yes', 'y']:
                        continue
                
                return hire_date
            except ValueError:
                print("Invalid date. Please enter a valid date in YYYY-MM-DD format.")
    
    @staticmethod
    def get_employee_id(existing_ids: list) -> int:
        """Get employee ID with validation"""
        while True:
            try:
                emp_id = int(input("Enter Employee ID: "))
                if emp_id not in existing_ids:
                    print(f"Employee ID {emp_id} does not exist. Please try again.")
                    continue
                return emp_id
            except ValueError:
                print("Please enter a valid employee ID number.")
    
    @staticmethod
    def search_employee_by_name(employees: list) -> Optional[Employee]:
        """Search for employee by name with fuzzy matching"""
        if not employees:
            return None
        
        search_term = input("Enter employee name to search: ").strip().lower()
        if not search_term:
            return None
        
        # Find exact matches first
        exact_matches = []
        for emp in employees:
            full_name = emp.get_full_name().lower()
            if search_term == full_name:
                exact_matches.append(emp)
        
        if len(exact_matches) == 1:
            return exact_matches[0]
        elif len(exact_matches) > 1:
            print(f"\nFound {len(exact_matches)} exact matches:")
            for i, emp in enumerate(exact_matches, 1):
                print(f"{i}. {emp.get_full_name()} (ID: {emp.id})")
            
            while True:
                try:
                    choice = int(input(f"Select employee (1-{len(exact_matches)}): "))
                    if 1 <= choice <= len(exact_matches):
                        return exact_matches[choice - 1]
                    else:
                        print(f"Please enter a number between 1 and {len(exact_matches)}")
                except ValueError:
                    print("Please enter a valid number.")
        
        # Find partial matches
        partial_matches = []
        for emp in employees:
            full_name = emp.get_full_name().lower()
            if search_term in full_name or any(part in full_name for part in search_term.split()):
                partial_matches.append(emp)
        
        if not partial_matches:
            print("No employees found matching that name.")
            return None
        
        if len(partial_matches) == 1:
            print(f"Found: {partial_matches[0].get_full_name()} (ID: {partial_matches[0].id})")
            return partial_matches[0]
        
        print(f"\nFound {len(partial_matches)} partial matches:")
        for i, emp in enumerate(partial_matches, 1):
            print(f"{i}. {emp.get_full_name()} (ID: {emp.id})")
        
        while True:
            try:
                choice = int(input(f"Select employee (1-{len(partial_matches)}): "))
                if 1 <= choice <= len(partial_matches):
                    return partial_matches[choice - 1]
                else:
                    print(f"Please enter a number between 1 and {len(partial_matches)}")
            except ValueError:
                print("Please enter a valid number.")
    
    @staticmethod
    def get_employee_selection(employees: list, allow_display: bool = True) -> Optional[Employee]:
        """Get employee selection by ID, name search, or display all"""
        if not employees:
            print("No employees found.")
            return None
        
        print("\nHow would you like to select an employee?")
        print("1. Enter Employee ID")
        print("2. Search by Name")
        if allow_display:
            print("3. Display All Employees")
        
        while True:
            max_choice = "3" if allow_display else "2"
            choice = input(f"Enter your choice (1-{max_choice}): ").strip()
            
            if choice == "1":
                existing_ids = [emp.id for emp in employees]
                emp_id = BaseView.get_employee_id(existing_ids)
                return next((emp for emp in employees if emp.id == emp_id), None)
            
            elif choice == "2":
                return BaseView.search_employee_by_name(employees)
            
            elif choice == "3" and allow_display:
                BaseView.display_employees_list(employees)
                print("\nNow select an employee using one of the methods above:")
                return BaseView.get_employee_selection(employees, allow_display=False)
            
            else:
                print(f"Invalid choice. Please enter 1-{max_choice}.")
    
    @staticmethod
    def display_employees_list(employees: list):
        """Display a simple list of employees for reference"""
        if not employees:
            print("No employees found.")
            return
        
        print(f"\n📋 All Employees ({len(employees)} total):")
        print("-" * 60)
        print(f"{'ID':<5} {'Name':<25} {'Department':<15}")
        print("-" * 60)
        
        for emp in employees:
            print(f"{emp.id:<5} {emp.get_full_name():<25} {emp.get_department_name():<15}")
        
        print("-" * 60)
    
    def selective_edit_employee(self, employee: Employee) -> Optional[dict]:
        """Allow selective editing of employee fields"""
        print(f"\nWhat would you like to edit for {employee.get_full_name()}?")
        print("1. First Name")
        print("2. Last Name")
        print("3. Department")
        print("4. Salary")
        print("5. Hire Date")
        print("6. Edit All Fields")
        print("7. Cancel")
        
        # Start with current values
        updated_data = {
            "first_name": employee.first_name,
            "last_name": employee.last_name,
            "department_id": employee.department_id,
            "salary": employee.salary,
            "hire_date": employee.hire_date
        }
        
        while True:
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == "1":
                print(f"\nCurrent First Name: {employee.first_name}")
                updated_data["first_name"] = self.get_first_name()
                print(f"✅ First name updated to: {updated_data['first_name']}")
                
            elif choice == "2":
                print(f"\nCurrent Last Name: {employee.last_name}")
                updated_data["last_name"] = self.get_last_name()
                print(f"✅ Last name updated to: {updated_data['last_name']}")
                
            elif choice == "3":
                print(f"\nCurrent Department: {employee.get_department_name()}")
                departments = self.department_controller.get_all_departments()
                print("\nAvailable Departments:")
                for dept in departments:
                    print(f"  {dept.id}. {dept.name}")
                updated_data["department_id"] = self.get_department_id(departments)
                new_dept = self.department_controller.get_department_by_id(updated_data["department_id"])
                print(f"✅ Department updated to: {new_dept.name if new_dept else 'Unknown'}")
                
            elif choice == "4":
                print(f"\nCurrent Salary: {employee.get_formatted_salary()}")
                updated_data["salary"] = self.get_salary()
                print(f"✅ Salary updated to: ${updated_data['salary']:,.2f}")
                
            elif choice == "5":
                print(f"\nCurrent Hire Date: {employee.get_formatted_hire_date()}")
                updated_data["hire_date"] = self.get_hire_date()
                print(f"✅ Hire date updated to: {updated_data['hire_date']}")
                
            elif choice == "6":
                print("\nEditing all fields...")
                form_data = self.display_employee_form(employee)
                updated_data.update(form_data)
                print("✅ All fields updated")
                
            elif choice == "7":
                print("❌ Update cancelled.")
                return None
                
            else:
                print("Invalid choice. Please enter 1-7.")
                continue
            
            # Show updated information
            print(f"\nUpdated Employee Information:")
            print(f"Name: {updated_data['first_name']} {updated_data['last_name']}")
            print(f"Department ID: {updated_data['department_id']}")
            print(f"Salary: ${updated_data['salary']:,.2f}")
            print(f"Hire Date: {updated_data['hire_date']}")
            
            # Ask if they want to make more changes
            more_changes = self.get_confirmation("\nWould you like to make more changes?")
            if not more_changes:
                break
        
        return updated_data
    
    @staticmethod
    def get_confirmation(message: str) -> bool:
        """Get yes/no confirmation"""
        while True:
            response = input(f"{message} (yes/no): ").lower().strip()
            if response in ['yes', 'y']:
                return True
            elif response in ['no', 'n']:
                return False
            else:
                print("Please enter 'yes' or 'no'.")


class EmployeeView(BaseView):
    """View for employee operations"""
    
    def __init__(self):
        self.employee_controller = EmployeeController()
        self.department_controller = DepartmentController()
    
    def display_employee(self, employee: Employee):
        """Display a single employee"""
        print(f"ID: {employee.id}")
        print(f"Name: {employee.get_full_name()}")
        print(f"Department: {employee.get_department_name()}")
        print(f"Salary: {employee.get_formatted_salary()}")
        print(f"Hire Date: {employee.get_formatted_hire_date()}")
        print("-" * 40)
    
    def display_employees(self, employees: List[Employee]):
        """Display a list of employees"""
        if not employees:
            print("No employees found.")
            return
        
        print(f"\nFound {len(employees)} employee(s):")
        print("-" * 80)
        print(f"{'ID':<5} {'Name':<20} {'Department':<15} {'Salary':<15} {'Hire Date':<12}")
        print("-" * 80)
        
        for emp in employees:
            print(f"{emp.id:<5} {emp.get_full_name():<20} {emp.get_department_name():<15} {emp.get_formatted_salary():<15} {emp.get_formatted_hire_date():<12}")
    
    def display_employee_form(self, employee: Optional[Employee] = None) -> dict:
        """Display employee form for create/update"""
        is_update = employee is not None
        
        print(f"\n{'Update' if is_update else 'Create'} Employee")
        print("-" * 30)
        
        # Get departments for selection
        departments = self.department_controller.get_all_departments()
        print("\nAvailable Departments:")
        for dept in departments:
            print(f"  {dept.id}. {dept.name}")
        
        # Get employee data with validation
        first_name = self.get_first_name()
        last_name = self.get_last_name()
        dept_id = self.get_department_id(departments)
        salary = self.get_salary()
        hire_date = self.get_hire_date()
        
        return {
            "first_name": first_name,
            "last_name": last_name,
            "department_id": dept_id,
            "salary": salary,
            "hire_date": hire_date
        }
    
    
    def view_all_employees(self):
        """View all employees"""
        self.clear_screen()
        self.display_header("All Employees")
        
        employees = self.employee_controller.get_all_employees()
        self.display_employees(employees)
        
        input("\nPress Enter to continue...")
    
    def view_employee_by_id(self):
        """View employee by ID or name"""
        self.clear_screen()
        self.display_header("View Employee")
        
        # Get all employees
        employees = self.employee_controller.get_all_employees()
        if not employees:
            self.display_message("No employees found.", "warning")
            input("\nPress Enter to continue...")
            return
        
        # Let user select employee by ID or name
        employee = self.get_employee_selection(employees)
        
        if employee:
            self.display_employee(employee)
        else:
            self.display_message("No employee selected.", "warning")
        
        input("\nPress Enter to continue...")
    
    def view_employees_by_department(self):
        """View employees by department"""
        self.clear_screen()
        self.display_header("Employees by Department")
        
        # Show available departments
        departments = self.department_controller.get_all_departments()
        if not departments:
            self.display_message("No departments found.", "warning")
            input("\nPress Enter to continue...")
            return
        
        print("Available Departments:")
        for dept in departments:
            print(f"  {dept.id}. {dept.name}")
        
        dept_id = self.get_department_id(departments)
        employees = self.employee_controller.get_employees_by_department(dept_id)
        
        if employees:
            dept_name = self.department_controller.get_department_by_id(dept_id)
            print(f"\nEmployees in {dept_name.name if dept_name else 'Unknown'} Department:")
            self.display_employees(employees)
        else:
            self.display_message(f"No employees found in department {dept_id}.", "warning")
        
        input("\nPress Enter to continue...")
    
    def add_employee(self):
        """Add new employee"""
        self.clear_screen()
        self.display_header("Add New Employee")
        
        form_data = self.display_employee_form()
        if form_data.get("cancelled"):
            return
        
        result = self.employee_controller.create_employee(
            form_data["first_name"],
            form_data["last_name"],
            form_data["department_id"],
            form_data["salary"],
            form_data["hire_date"]
        )
        
        if result["success"]:
            self.display_message(result["message"], "success")
        else:
            self.display_message(result["message"], "error")
        
        input("\nPress Enter to continue...")
    
    def update_employee(self):
        """Update existing employee"""
        self.clear_screen()
        self.display_header("Update Employee")
        
        # Get all employees
        employees = self.employee_controller.get_all_employees()
        if not employees:
            self.display_message("No employees found.", "warning")
            input("\nPress Enter to continue...")
            return
        
        # Let user select employee by ID or name
        employee = self.get_employee_selection(employees)
        
        if not employee:
            self.display_message("No employee selected.", "warning")
            input("Press Enter to continue...")
            return
        
        print(f"\nCurrent Employee Information:")
        self.display_employee(employee)
        
        # Let user choose what to edit
        updated_employee = self.selective_edit_employee(employee)
        
        if updated_employee:
            result = self.employee_controller.update_employee(
                employee.id,
                updated_employee["first_name"],
                updated_employee["last_name"],
                updated_employee["department_id"],
                updated_employee["salary"],
                updated_employee["hire_date"]
            )
            
            if result["success"]:
                self.display_message(result["message"], "success")
            else:
                self.display_message(result["message"], "error")
        
        input("\nPress Enter to continue...")
    
    def delete_employee(self):
        """Delete employee"""
        self.clear_screen()
        self.display_header("Delete Employee")
        
        # Get all employees
        employees = self.employee_controller.get_all_employees()
        if not employees:
            self.display_message("No employees found.", "warning")
            input("\nPress Enter to continue...")
            return
        
        # Let user select employee by ID or name
        employee = self.get_employee_selection(employees)
        
        if not employee:
            self.display_message("No employee selected.", "warning")
            input("Press Enter to continue...")
            return
        
        print(f"\nEmployee to delete:")
        self.display_employee(employee)
        
        confirm = self.get_confirmation(f"Are you sure you want to delete {employee.get_full_name()}?")
        if confirm:
            result = self.employee_controller.delete_employee(employee.id)
            if result["success"]:
                self.display_message(result["message"], "success")
            else:
                self.display_message(result["message"], "error")
        else:
            self.display_message("Deletion cancelled.", "info")
        
        input("\nPress Enter to continue...")
    
    def view_statistics(self):
        """View employee statistics"""
        self.clear_screen()
        self.display_header("Employee Statistics")
        
        stats = self.employee_controller.get_employee_statistics()
        
        print(f"Total Employees: {stats['total_employees']}")
        print(f"Average Salary: ${stats['average_salary']:,.2f}")
        print("\nEmployees by Department:")
        for dept, count in stats['departments'].items():
            print(f"  {dept}: {count} employee(s)")
        
        input("\nPress Enter to continue...")


class MainView(BaseView):
    """Main application view"""
    
    def __init__(self):
        self.employee_view = EmployeeView()
    
    def display_main_menu(self):
        """Display main menu"""
        while True:
            self.clear_screen()
            self.display_header("Employee Management System")
            
            print("1. View All Employees")
            print("2. View Employee by ID")
            print("3. View Employees by Department")
            print("4. Add New Employee")
            print("5. Update Employee")
            print("6. Delete Employee")
            print("7. Employee Statistics")
            print("8. Exit")
            
            choice = input("\nEnter your choice (1-8): ").strip()
            
            if choice == "1":
                self.employee_view.view_all_employees()
            elif choice == "2":
                self.employee_view.view_employee_by_id()
            elif choice == "3":
                self.employee_view.view_employees_by_department()
            elif choice == "4":
                self.employee_view.add_employee()
            elif choice == "5":
                self.employee_view.update_employee()
            elif choice == "6":
                self.employee_view.delete_employee()
            elif choice == "7":
                self.employee_view.view_statistics()
            elif choice == "8":
                self.display_message("Thank you for using Employee Management System!", "success")
                break
            else:
                self.display_message("Invalid choice. Please try again.", "error")
                input("Press Enter to continue...")
