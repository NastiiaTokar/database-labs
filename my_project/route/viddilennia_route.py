from flask import Blueprint, request, jsonify
from my_project.service.viddilennia_service import ViddilenniaService

viddilennia_bp = Blueprint('viddilennia', __name__)
service = ViddilenniaService()


@viddilennia_bp.route('', methods=['GET'])
def get_all_viddilennia():
    """Get all offices."""
    try:
        offices = service.get_all()
        return jsonify(offices), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@viddilennia_bp.route('/<int:viddilennia_id>', methods=['GET'])
def get_viddilennia(viddilennia_id):
    """Get office by ID."""
    try:
        office = service.get_by_id(viddilennia_id)
        if office:
            return jsonify(office), 200
        return jsonify({'error': 'Office not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@viddilennia_bp.route('', methods=['POST'])
def create_viddilennia():
    """Create new office."""
    try:
        data = request.get_json()
        office = service.create(data)
        return jsonify(office), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@viddilennia_bp.route('/<int:viddilennia_id>', methods=['PUT'])
def update_viddilennia(viddilennia_id):
    """Update existing office."""
    try:
        data = request.get_json()
        office = service.update(viddilennia_id, data)
        if office:
            return jsonify(office), 200
        return jsonify({'error': 'Office not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@viddilennia_bp.route('/<int:viddilennia_id>', methods=['DELETE'])
def delete_viddilennia(viddilennia_id):
    """Delete office."""
    try:
        rows_affected = service.delete(viddilennia_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'Office not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@viddilennia_bp.route('/by-city/<int:city_id>', methods=['GET'])
def get_offices_by_city(city_id):
    """Get all offices for a specific city (M:1 relationship)."""
    try:
        offices = service.get_by_city(city_id)
        return jsonify(offices), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
