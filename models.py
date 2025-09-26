"""
Model classes for the Employee Management System
Contains the data models for Employee and Department
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Department:
    """Department model"""
    id: Optional[int] = None
    name: str = ""
    
    def __str__(self):
        return f"Department(id={self.id}, name='{self.name}')"


@dataclass
class Employee:
    """Employee model"""
    id: Optional[int] = None
    first_name: str = ""
    last_name: str = ""
    department_id: Optional[int] = None
    salary: Optional[float] = None
    hire_date: Optional[str] = None
    department: Optional[Department] = None
    
    def __str__(self):
        return f"Employee(id={self.id}, name='{self.get_full_name()}', department_id={self.department_id}, salary={self.salary}, hire_date='{self.hire_date}')"
    
    def get_full_name(self) -> str:
        """Get full name (first + last)"""
        return f"{self.first_name} {self.last_name}".strip()
    
    def get_department_name(self) -> str:
        """Get department name if department object is available"""
        return self.department.name if self.department else "Unknown"
    
    def get_formatted_salary(self) -> str:
        """Get formatted salary string"""
        return f"${self.salary:,.2f}" if self.salary else "N/A"
    
    def get_formatted_hire_date(self) -> str:
        """Get formatted hire date string"""
        return self.hire_date if self.hire_date else "N/A"
