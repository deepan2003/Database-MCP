from fastmcp import FastMCP
from sqlalchemy import text
from models import engine, init_db

mcp = FastMCP("Company_DB_Manager")

@mcp.tool()
def setup_database() -> str:
    """
    Run this tool FIRST to create the 4 database tables (departments, roles, employees, projects).
    """
    init_db()
    return "Database tables successfully created."

import json
from fastmcp import FastMCP
from sqlalchemy import text
from models import engine

mcp = FastMCP("Company_DB_Manager")

@mcp.tool()
def add_record(table_name: str, data_json: str) -> str:
    """
    Adds a record to any table.
    table_name: Must be 'departments', 'roles', 'employees', or 'projects'.
    data_json: A JSON string containing the columns and values (e.g., '{"name": "IT"}').
    """
    try:
        # Convert the JSON string from the LLM into a Python dictionary
        data = json.loads(data_json)
        
        # Build the dynamic query safely
        columns = ", ".join(data.keys())
        placeholders = ", ".join([f":{key}" for key in data.keys()])
        
        with engine.connect() as conn:
            # This creates a query like: INSERT INTO departments (name) VALUES (:name)
            query = text(f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})")
            conn.execute(query, data)
            conn.commit()
            
        return f"Successfully added data to the {table_name} table!"
    except Exception as e:
        return f"Error: {str(e)}"
        
@mcp.tool()
def search_database(sql_query: str) -> list[dict]:
    """
    Executes a SELECT query to retrieve data (e.g., finding salaries greater than 15000).
    """
    try:
        with engine.connect() as conn:
            result = conn.execute(text(sql_query))
            return [dict(row._mapping) for row in result]
    except Exception as e:
        return [{"error": str(e)}]

if __name__ == "__main__":
    mcp.run()