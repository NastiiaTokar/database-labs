from flask import Flask
from flask_cors import CORS
import yaml
import os


def create_app():
    """Application factory for Flask app."""
    app = Flask(__name__)
    
    # Enable CORS
    CORS(app)
    
    # Load configuration
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config', 'app.yml')
    if os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
            app.config.update(config)
    else:
        # Default configuration if file doesn't exist
        app.config['database'] = {
            'host': 'localhost',
            'port': 3306,
            'user': 'root',
            'password': '',
            'database': 'delivery_db'
        }
        app.config['app'] = {
            'host': '0.0.0.0',
            'port': 5000,
            'debug': True
        }
    
    # Register blueprints
    from my_project.route.cities_route import cities_bp
    from my_project.route.viddilennia_route import viddilennia_bp
    from my_project.route.korystuvachi_route import korystuvachi_bp
    from my_project.route.posylky_types_route import posylky_types_bp
    from my_project.route.posylky_route import posylky_bp
    from my_project.route.kureri_route import kureri_bp
    from my_project.route.operatori_route import operatori_bp
    from my_project.route.dostavky_route import dostavky_bp
    from my_project.route.history_posylok_route import history_posylok_bp
    from my_project.route.platezhi_route import platezhi_bp
    
    app.register_blueprint(cities_bp, url_prefix='/api/cities')
    app.register_blueprint(viddilennia_bp, url_prefix='/api/viddilennia')
    app.register_blueprint(korystuvachi_bp, url_prefix='/api/korystuvachi')
    app.register_blueprint(posylky_types_bp, url_prefix='/api/posylky-types')
    app.register_blueprint(posylky_bp, url_prefix='/api/posylky')
    app.register_blueprint(kureri_bp, url_prefix='/api/kureri')
    app.register_blueprint(operatori_bp, url_prefix='/api/operatori')
    app.register_blueprint(dostavky_bp, url_prefix='/api/dostavky')
    app.register_blueprint(history_posylok_bp, url_prefix='/api/history')
    app.register_blueprint(platezhi_bp, url_prefix='/api/platezhi')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return {'error': 'Internal server error'}, 500
    
    # Health check endpoint
    @app.route('/health')
    def health():
        return {'status': 'healthy'}, 200
    
    return app
