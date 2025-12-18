from my_project import create_app
from my_project.utils.db_config import DatabaseConfig
import yaml
import os

# Load configuration and set database config
config_path = os.path.join(os.path.dirname(__file__), 'config', 'app.yml')
if os.path.exists(config_path):
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
        DatabaseConfig.set_config(config.get('database', {}))
else:
    # Default configuration
    DatabaseConfig.set_config({
        'host': 'localhost',
        'port': 3306,
        'user': 'root',
        'password': '',
        'database': 'delivery_db'
    })

# Create Flask app
app = create_app()

if __name__ == '__main__':
    app_config = app.config.get('app', {})
    app.run(
        host=app_config.get('host', '0.0.0.0'),
        port=app_config.get('port', 5000),
        debug=app_config.get('debug', True)
    )
