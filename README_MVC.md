# Employee Management System - MVC Application

A complete Model-View-Controller (MVC) application for managing employees and departments with a console-based user interface.

## Architecture Overview

This application follows the MVC design pattern with clear separation of concerns:

### 🏗️ **Model Layer** (`models.py`)
- **Employee**: Represents employee data with business logic
- **Department**: Represents department data
- Contains data validation and formatting methods

### 🗄️ **Data Access Layer** (`data_access.py`)
- **DatabaseConnection**: Manages database connections
- **EmployeeDAL**: Handles all employee database operations
- **DepartmentDAL**: Handles all department database operations
- Provides CRUD operations with proper error handling

### 🎮 **Controller Layer** (`controllers.py`)
- **EmployeeController**: Business logic for employee operations
- **DepartmentController**: Business logic for department operations
- Handles validation, error handling, and coordinates between models and data access

### 🖥️ **View Layer** (`views.py`)
- **BaseView**: Common UI functionality
- **EmployeeView**: Employee management interface
- **MainView**: Main application interface
- Console-based user interface with menus and forms

## Features

### ✅ **Employee Management**
- **Create**: Add new employees with validation
- **Read**: View all employees, by ID, or by department
- **Update**: Modify existing employee information
- **Delete**: Remove employees with confirmation
- **Statistics**: View employee statistics and department breakdowns

### ✅ **Data Validation**
- Required field validation
- Department existence validation
- Salary range validation
- Date format validation

### ✅ **User Interface**
- Clean console interface
- Intuitive menu system
- Form-based data entry
- Confirmation dialogs
- Error and success messages

## File Structure

```
├── main.py                 # Main application entry point
├── models.py              # Model classes (Employee, Department)
├── data_access.py         # Data Access Layer (DAL)
├── controllers.py         # Controller classes
├── views.py              # View classes (UI)
├── test_mvc_app.py       # Test script
├── employees.db          # SQLite database
└── README_MVC.md         # This documentation
```

## Database Schema

### **employees** table
- `id` (INTEGER PRIMARY KEY)
- `name` (TEXT NOT NULL)
- `department_id` (INTEGER)
- `salary` (REAL)
- `hire_date` (TEXT)

### **departments** table
- `id` (INTEGER PRIMARY KEY)
- `name` (TEXT NOT NULL)

## Usage

### **Run the Application**
```bash
python main.py
```

### **Test the Application**
```bash
python test_mvc_app.py
```

## Application Flow

1. **Startup**: Application checks for database existence
2. **Main Menu**: Choose between Employee Management or Exit
3. **Employee Management**: Full CRUD operations with validation
4. **Data Persistence**: All changes are saved to SQLite database

## Menu Options

### **Main Menu**
1. Employee Management
2. Exit

### **Employee Management Menu**
1. View All Employees
2. View Employee by ID
3. View Employees by Department
4. Add New Employee
5. Update Employee
6. Delete Employee
7. Employee Statistics
8. Back to Main Menu

## Example Usage

### **Adding an Employee**
1. Select "Add New Employee"
2. Enter employee name
3. Select department (1=HR, 2=Engineering, 3=Sales)
4. Enter salary
5. Enter hire date (YYYY-MM-DD)
6. Employee is created and saved to database

### **Viewing Statistics**
- Total employee count
- Average salary
- Employee count by department

## Error Handling

- **Input Validation**: All user inputs are validated
- **Database Errors**: Proper error messages for database issues
- **Business Logic**: Validation for business rules (salary > 0, etc.)
- **User Experience**: Clear error messages and recovery options

## Testing

The application includes comprehensive tests:
- ✅ Model functionality
- ✅ Data access layer
- ✅ Controller business logic
- ✅ Full CRUD operations
- ✅ Error handling

## Benefits of MVC Architecture

1. **Separation of Concerns**: Each layer has a specific responsibility
2. **Maintainability**: Easy to modify individual components
3. **Testability**: Each layer can be tested independently
4. **Scalability**: Easy to add new features or change UI
5. **Reusability**: Components can be reused in different contexts

## Dependencies

- **Python 3.7+**
- **sqlite3** (built-in)
- **os** (built-in)
- **sys** (built-in)

No external dependencies required!

## Future Enhancements

- GUI interface (Tkinter, PyQt)
- Web interface (Flask, Django)
- REST API endpoints
- Data export/import functionality
- Advanced reporting features
- User authentication
- Audit logging
