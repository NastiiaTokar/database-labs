from flask import Blueprint, request, jsonify
from my_project.service.platezhi_service import PlatezhiService

platezhi_bp = Blueprint('platezhi', __name__)
service = PlatezhiService()


@platezhi_bp.route('', methods=['GET'])
def get_all_platezhi():
    """Get all payments."""
    try:
        payments = service.get_all()
        return jsonify(payments), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@platezhi_bp.route('/<int:platezhi_id>', methods=['GET'])
def get_platezhi(platezhi_id):
    """Get payment by ID."""
    try:
        payment = service.get_by_id(platezhi_id)
        if payment:
            return jsonify(payment), 200
        return jsonify({'error': 'Payment not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@platezhi_bp.route('', methods=['POST'])
def create_platezhi():
    """Create new payment."""
    try:
        data = request.get_json()
        payment = service.create(data)
        return jsonify(payment), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@platezhi_bp.route('/<int:platezhi_id>', methods=['PUT'])
def update_platezhi(platezhi_id):
    """Update existing payment."""
    try:
        data = request.get_json()
        payment = service.update(platezhi_id, data)
        if payment:
            return jsonify(payment), 200
        return jsonify({'error': 'Payment not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@platezhi_bp.route('/<int:platezhi_id>', methods=['DELETE'])
def delete_platezhi(platezhi_id):
    """Delete payment."""
    try:
        rows_affected = service.delete(platezhi_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'Payment not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
