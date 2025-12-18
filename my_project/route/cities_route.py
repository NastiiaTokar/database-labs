from flask import Blueprint, request, jsonify
from my_project.service.cities_service import CitiesService

cities_bp = Blueprint('cities', __name__)
service = CitiesService()


@cities_bp.route('', methods=['GET'])
def get_all_cities():
    """Get all cities."""
    try:
        cities = service.get_all()
        return jsonify(cities), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@cities_bp.route('/<int:city_id>', methods=['GET'])
def get_city(city_id):
    """Get city by ID."""
    try:
        city = service.get_by_id(city_id)
        if city:
            return jsonify(city), 200
        return jsonify({'error': 'City not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@cities_bp.route('', methods=['POST'])
def create_city():
    """Create new city."""
    try:
        data = request.get_json()
        city = service.create(data)
        return jsonify(city), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@cities_bp.route('/<int:city_id>', methods=['PUT'])
def update_city(city_id):
    """Update existing city."""
    try:
        data = request.get_json()
        city = service.update(city_id, data)
        if city:
            return jsonify(city), 200
        return jsonify({'error': 'City not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@cities_bp.route('/<int:city_id>', methods=['DELETE'])
def delete_city(city_id):
    """Delete city."""
    try:
        rows_affected = service.delete(city_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'City not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
