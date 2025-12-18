import mysql.connector
from mysql.connector import Error

# Database configuration
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '120507Tn'
}

# Read SQL file
with open('data.sql', 'r', encoding='utf-8') as f:
    sql_script = f.read()

# Split by semicolon and remove empty statements
statements = [stmt.strip() for stmt in sql_script.split(';') if stmt.strip()]

try:
    # Connect to MySQL
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    
    print("Connected to MySQL successfully!")
    
    # Execute each statement
    for i, statement in enumerate(statements, 1):
        try:
            cursor.execute(statement)
            print(f"✓ Statement {i}/{len(statements)} executed")
        except Error as e:
            print(f"✗ Error in statement {i}: {e}")
            print(f"  Statement: {statement[:100]}...")
    
    connection.commit()
    print("\n✅ Database initialized successfully!")
    
except Error as e:
    print(f"❌ Error: {e}")
finally:
    if connection and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection closed.")
