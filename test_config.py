import yaml
import os

config_path = os.path.join(os.path.dirname(__file__), 'config', 'app.yml')
print(f"Config path: {config_path}")
print(f"File exists: {os.path.exists(config_path)}")

if os.path.exists(config_path):
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
        print("\nConfig loaded:")
        print(config)
        print("\nDatabase config:")
        db_config = config.get('database', {})
        print(f"  Host: {db_config.get('host')}")
        print(f"  Port: {db_config.get('port')}")
        print(f"  User: {db_config.get('user')}")
        print(f"  Password: {'*' * len(str(db_config.get('password', '')))}")
        print(f"  Database: {db_config.get('database')}")
