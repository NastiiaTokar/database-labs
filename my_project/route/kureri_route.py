from flask import Blueprint, request, jsonify
from my_project.service.kureri_service import KureriService

kureri_bp = Blueprint('kureri', __name__)
service = KureriService()


@kureri_bp.route('', methods=['GET'])
def get_all_kureri():
    """Get all couriers."""
    try:
        couriers = service.get_all()
        return jsonify(couriers), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@kureri_bp.route('/<int:kureri_id>', methods=['GET'])
def get_kureri(kureri_id):
    """Get courier by ID."""
    try:
        courier = service.get_by_id(kureri_id)
        if courier:
            return jsonify(courier), 200
        return jsonify({'error': 'Courier not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@kureri_bp.route('', methods=['POST'])
def create_kureri():
    """Create new courier."""
    try:
        data = request.get_json()
        courier = service.create(data)
        return jsonify(courier), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@kureri_bp.route('/<int:kureri_id>', methods=['PUT'])
def update_kureri(kureri_id):
    """Update existing courier."""
    try:
        data = request.get_json()
        courier = service.update(kureri_id, data)
        if courier:
            return jsonify(courier), 200
        return jsonify({'error': 'Courier not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@kureri_bp.route('/<int:kureri_id>', methods=['DELETE'])
def delete_kureri(kureri_id):
    """Delete courier."""
    try:
        rows_affected = service.delete(kureri_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'Courier not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
