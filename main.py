#!/usr/bin/env python3
"""
Employee Management System - Main Application
MVC-based application for managing employees and departments
"""

import sys
import os
from views import MainView


def main():
    """Main application entry point"""
    try:
        # Check if database exists
        if not os.path.exists("employees.db"):
            print("❌ ERROR: Database file 'employees.db' not found!")
            print("Please ensure the database file exists in the current directory.")
            sys.exit(1)
        
        # Initialize and run the application
        app = MainView()
        app.display_main_menu()
        
    except KeyboardInterrupt:
        print("\n\n👋 Application terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"❌ ERROR: An unexpected error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
