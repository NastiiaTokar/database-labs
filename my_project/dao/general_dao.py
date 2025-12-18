from my_project.utils.db_config import DatabaseConfig
from mysql.connector import Error


class GeneralDAO:
    """Base DAO class with common CRUD operations."""
    
    def __init__(self, table_name, id_column):
        """
        Initialize DAO.
        
        Args:
            table_name: Name of the database table
            id_column: Name of the primary key column
        """
        self.table_name = table_name
        self.id_column = id_column
    
    def get_connection(self):
        """Get database connection."""
        return DatabaseConfig.get_connection()
    
    def find_all(self):
        """Get all records from table."""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            query = f"SELECT * FROM {self.table_name}"
            cursor.execute(query)
            rows = cursor.fetchall()
            return rows
        except Error as e:
            raise Exception(f"Error fetching all records: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def find_by_id(self, id_value):
        """Get record by ID."""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            query = f"SELECT * FROM {self.table_name} WHERE {self.id_column} = %s"
            cursor.execute(query, (id_value,))
            row = cursor.fetchone()
            return row
        except Error as e:
            raise Exception(f"Error fetching record by ID: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def insert(self, values):
        """Insert new record."""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            # Create placeholders for values
            placeholders = ', '.join(['%s'] * len(values))
            query = f"INSERT INTO {self.table_name} VALUES ({placeholders})"
            
            cursor.execute(query, values)
            connection.commit()
            return cursor.lastrowid
        except Error as e:
            if connection:
                connection.rollback()
            raise Exception(f"Error inserting record: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def update(self, id_value, columns, values):
        """Update existing record."""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            
            # Create SET clause
            set_clause = ', '.join([f"{col} = %s" for col in columns])
            query = f"UPDATE {self.table_name} SET {set_clause} WHERE {self.id_column} = %s"
            
            cursor.execute(query, (*values, id_value))
            connection.commit()
            return cursor.rowcount
        except Error as e:
            if connection:
                connection.rollback()
            raise Exception(f"Error updating record: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def delete(self, id_value):
        """Delete record by ID."""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            query = f"DELETE FROM {self.table_name} WHERE {self.id_column} = %s"
            cursor.execute(query, (id_value,))
            connection.commit()
            return cursor.rowcount
        except Error as e:
            if connection:
                connection.rollback()
            raise Exception(f"Error deleting record: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def execute_query(self, query, params=None):
        """Execute custom SELECT query."""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            rows = cursor.fetchall()
            return rows
        except Error as e:
            raise Exception(f"Error executing query: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
