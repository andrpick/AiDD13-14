#!/usr/bin/env python3
"""
Simple MCP Server for SQLite Database
This server provides tools to interact with a SQLite database.
"""

import asyncio
import json
import sqlite3
import sys
from typing import Any, Dict, List, Optional
from pathlib import Path

# MCP imports
try:
    from mcp.server import Server
    from mcp.server.models import InitializationOptions
    from mcp.server.stdio import stdio_server
    from mcp.types import (
        Resource,
        Tool,
        TextContent,
        ImageContent,
        EmbeddedResource,
        LoggingLevel
    )
except ImportError:
    print("MCP library not found. Installing...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "mcp"])
    from mcp.server import Server
    from mcp.server.models import InitializationOptions
    from mcp.server.stdio import stdio_server
    from mcp.types import (
        Resource,
        Tool,
        TextContent,
        ImageContent,
        EmbeddedResource,
        LoggingLevel
    )

# Database path
DB_PATH = "employees.db"

class SQLiteMCPServer:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self.server = Server("sqlite-mcp-server")
        self.setup_handlers()
    
    def setup_handlers(self):
        """Set up MCP server handlers"""
        
        @self.server.list_tools()
        async def list_tools() -> List[Tool]:
            """List available tools"""
            return [
                Tool(
                    name="query_database",
                    description="Execute a SQL query on the database",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "SQL query to execute"
                            }
                        },
                        "required": ["query"]
                    }
                ),
                Tool(
                    name="list_tables",
                    description="List all tables in the database",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="describe_table",
                    description="Get schema information for a specific table",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "table_name": {
                                "type": "string",
                                "description": "Name of the table to describe"
                            }
                        },
                        "required": ["table_name"]
                    }
                ),
                Tool(
                    name="get_employees",
                    description="Get employee information with optional filters",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "department_id": {
                                "type": "integer",
                                "description": "Filter by department ID (optional)"
                            },
                            "limit": {
                                "type": "integer",
                                "description": "Limit number of results (optional)"
                            }
                        }
                    }
                ),
                Tool(
                    name="get_departments",
                    description="Get all departments",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="add_employee",
                    description="Add a new employee to the database",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "name": {
                                "type": "string",
                                "description": "Employee's full name"
                            },
                            "department_id": {
                                "type": "integer",
                                "description": "Department ID (1=HR, 2=Engineering, 3=Sales)"
                            },
                            "salary": {
                                "type": "number",
                                "description": "Employee's salary"
                            },
                            "hire_date": {
                                "type": "string",
                                "description": "Hire date in YYYY-MM-DD format"
                            }
                        },
                        "required": ["name", "department_id", "salary", "hire_date"]
                    }
                )
            ]
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Handle tool calls"""
            try:
                if name == "query_database":
                    query = arguments.get("query", "")
                    return await self.execute_query(query)
                
                elif name == "list_tables":
                    return await self.list_tables()
                
                elif name == "describe_table":
                    table_name = arguments.get("table_name", "")
                    return await self.describe_table(table_name)
                
                elif name == "get_employees":
                    department_id = arguments.get("department_id")
                    limit = arguments.get("limit")
                    return await self.get_employees(department_id, limit)
                
                elif name == "get_departments":
                    return await self.get_departments()
                
                elif name == "add_employee":
                    name = arguments.get("name", "")
                    department_id = arguments.get("department_id")
                    salary = arguments.get("salary")
                    hire_date = arguments.get("hire_date", "")
                    return await self.add_employee(name, department_id, salary, hire_date)
                
                else:
                    return [TextContent(type="text", text=f"Unknown tool: {name}")]
            
            except Exception as e:
                return [TextContent(type="text", text=f"Error: {str(e)}")]
    
    async def execute_query(self, query: str) -> List[TextContent]:
        """Execute a SQL query"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute(query)
            
            if query.strip().upper().startswith(('SELECT', 'PRAGMA', 'EXPLAIN')):
                rows = cursor.fetchall()
                if rows:
                    # Convert rows to a readable format
                    columns = [description[0] for description in cursor.description]
                    result = []
                    result.append(" | ".join(columns))
                    result.append("-" * (len(" | ".join(columns))))
                    for row in rows:
                        result.append(" | ".join(str(cell) for cell in row))
                    return [TextContent(type="text", text="\n".join(result))]
                else:
                    return [TextContent(type="text", text="No results found")]
            else:
                conn.commit()
                return [TextContent(type="text", text="Query executed successfully")]
        
        except Exception as e:
            return [TextContent(type="text", text=f"Query error: {str(e)}")]
        finally:
            if 'conn' in locals():
                conn.close()
    
    async def list_tables(self) -> List[TextContent]:
        """List all tables in the database"""
        query = "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        return await self.execute_query(query)
    
    async def describe_table(self, table_name: str) -> List[TextContent]:
        """Get schema information for a table"""
        query = f"PRAGMA table_info({table_name})"
        return await self.execute_query(query)
    
    async def get_employees(self, department_id: Optional[int] = None, limit: Optional[int] = None) -> List[TextContent]:
        """Get employee information"""
        query = """
        SELECT e.id, e.name, d.name as department, e.salary, e.hire_date
        FROM employees e
        LEFT JOIN departments d ON e.department_id = d.id
        """
        
        if department_id:
            query += f" WHERE e.department_id = {department_id}"
        
        query += " ORDER BY e.id"
        
        if limit:
            query += f" LIMIT {limit}"
        
        return await self.execute_query(query)
    
    async def get_departments(self) -> List[TextContent]:
        """Get all departments"""
        query = "SELECT * FROM departments ORDER BY id"
        return await self.execute_query(query)
    
    async def add_employee(self, name: str, department_id: int, salary: float, hire_date: str) -> List[TextContent]:
        """Add a new employee to the database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Validate department_id exists
            cursor.execute("SELECT id FROM departments WHERE id = ?", (department_id,))
            if not cursor.fetchone():
                return [TextContent(type="text", text=f"Error: Department ID {department_id} does not exist")]
            
            # Insert the new employee
            cursor.execute(
                "INSERT INTO employees (name, department_id, salary, hire_date) VALUES (?, ?, ?, ?)",
                (name, department_id, salary, hire_date)
            )
            
            employee_id = cursor.lastrowid
            conn.commit()
            
            return [TextContent(type="text", text=f"Successfully added employee: {name} (ID: {employee_id})")]
        
        except Exception as e:
            return [TextContent(type="text", text=f"Error adding employee: {str(e)}")]
        finally:
            if 'conn' in locals():
                conn.close()
    
    async def run(self):
        """Run the MCP server"""
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                InitializationOptions(
                    server_name="sqlite-mcp-server",
                    server_version="1.0.0",
                    capabilities=self.server.get_capabilities(
                        notification_options=None,
                        experimental_capabilities=None
                    )
                )
            )

async def main():
    """Main entry point"""
    server = SQLiteMCPServer()
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())
