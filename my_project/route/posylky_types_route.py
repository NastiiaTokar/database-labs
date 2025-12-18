from flask import Blueprint, request, jsonify
from my_project.service.posylky_types_service import PosylkyTypesService

posylky_types_bp = Blueprint('posylky_types', __name__)
service = PosylkyTypesService()


@posylky_types_bp.route('', methods=['GET'])
def get_all_types():
    """Get all package types."""
    try:
        types = service.get_all()
        return jsonify(types), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@posylky_types_bp.route('/<int:type_id>', methods=['GET'])
def get_type(type_id):
    """Get package type by ID."""
    try:
        t = service.get_by_id(type_id)
        if t:
            return jsonify(t), 200
        return jsonify({'error': 'Type not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@posylky_types_bp.route('', methods=['POST'])
def create_type():
    """Create new package type."""
    try:
        data = request.get_json()
        t = service.create(data)
        return jsonify(t), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@posylky_types_bp.route('/<int:type_id>', methods=['PUT'])
def update_type(type_id):
    """Update existing package type."""
    try:
        data = request.get_json()
        t = service.update(type_id, data)
        if t:
            return jsonify(t), 200
        return jsonify({'error': 'Type not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@posylky_types_bp.route('/<int:type_id>', methods=['DELETE'])
def delete_type(type_id):
    """Delete package type."""
    try:
        rows_affected = service.delete(type_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'Type not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
