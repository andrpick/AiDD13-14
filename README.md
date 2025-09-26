# SQLite MCP Server

A simple Model Context Protocol (MCP) server for interacting with SQLite databases.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure your `employees.db` file is in the same directory as the server.

## Usage

### Running the MCP Server

```bash
python mcp_sqlite_server.py
```

### Available Tools

The server provides the following tools:

1. **query_database** - Execute any SQL query
   - Parameters: `query` (string) - SQL query to execute

2. **list_tables** - List all tables in the database
   - No parameters required

3. **describe_table** - Get schema information for a table
   - Parameters: `table_name` (string) - Name of the table

4. **get_employees** - Get employee information with optional filters
   - Parameters: 
     - `department_id` (integer, optional) - Filter by department
     - `limit` (integer, optional) - Limit number of results

5. **get_departments** - Get all departments
   - No parameters required

## Database Schema

The server works with the following database structure:

- **employees** table: id, name, department_id, salary, hire_date
- **departments** table: id, name

## Example Queries

- Get all employees: `SELECT * FROM employees`
- Get employees by department: Use `get_employees` tool with `department_id` parameter
- Get table schema: Use `describe_table` tool with table name
- List all tables: Use `list_tables` tool

## Configuration

The server is configured to work with `employees.db` by default. You can modify the `DB_PATH` variable in the script to point to a different database file.
