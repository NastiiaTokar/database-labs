from flask import Blueprint, request, jsonify
from my_project.service.operatori_service import OperatoriService

operatori_bp = Blueprint('operatori', __name__)
service = OperatoriService()


@operatori_bp.route('', methods=['GET'])
def get_all_operatori():
    """Get all operators."""
    try:
        operators = service.get_all()
        return jsonify(operators), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@operatori_bp.route('/<int:operatori_id>', methods=['GET'])
def get_operatori(operatori_id):
    """Get operator by ID."""
    try:
        operator = service.get_by_id(operatori_id)
        if operator:
            return jsonify(operator), 200
        return jsonify({'error': 'Operator not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@operatori_bp.route('', methods=['POST'])
def create_operatori():
    """Create new operator."""
    try:
        data = request.get_json()
        operator = service.create(data)
        return jsonify(operator), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@operatori_bp.route('/<int:operatori_id>', methods=['PUT'])
def update_operatori(operatori_id):
    """Update existing operator."""
    try:
        data = request.get_json()
        operator = service.update(operatori_id, data)
        if operator:
            return jsonify(operator), 200
        return jsonify({'error': 'Operator not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@operatori_bp.route('/<int:operatori_id>', methods=['DELETE'])
def delete_operatori(operatori_id):
    """Delete operator."""
    try:
        rows_affected = service.delete(operatori_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'Operator not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@operatori_bp.route('/by-viddilennia/<int:viddilennia_id>', methods=['GET'])
def get_by_viddilennia(viddilennia_id):
    """Get all operators for a specific office (M:1 relationship)."""
    try:
        operators = service.get_by_viddilennia(viddilennia_id)
        return jsonify(operators), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
