import mysql.connector
from mysql.connector import Error


class DatabaseConfig:
    """Database configuration and connection management."""
    
    _config = None
    
    @classmethod
    def set_config(cls, config):
        """Set database configuration."""
        cls._config = config
    
    @classmethod
    def get_connection(cls):
        """Get database connection."""
        if cls._config is None:
            raise ValueError("Database configuration not set")
        
        try:
            connection = mysql.connector.connect(
                host=cls._config.get('host', 'localhost'),
                port=cls._config.get('port', 3306),
                user=cls._config.get('user', 'root'),
                password=cls._config.get('password', ''),
                database=cls._config.get('database', 'delivery_db')
            )
            return connection
        except Error as e:
            raise Exception(f"Error connecting to MySQL: {e}")
