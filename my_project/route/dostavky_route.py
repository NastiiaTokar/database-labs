from flask import Blueprint, request, jsonify
from my_project.service.dostavky_service import DostavkyService

dostavky_bp = Blueprint('dostavky', __name__)
service = DostavkyService()


@dostavky_bp.route('', methods=['GET'])
def get_all_dostavky():
    """Get all deliveries."""
    try:
        deliveries = service.get_all()
        return jsonify(deliveries), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@dostavky_bp.route('/<int:dostavky_id>', methods=['GET'])
def get_dostavky(dostavky_id):
    """Get delivery by ID."""
    try:
        delivery = service.get_by_id(dostavky_id)
        if delivery:
            return jsonify(delivery), 200
        return jsonify({'error': 'Delivery not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@dostavky_bp.route('', methods=['POST'])
def create_dostavky():
    """Create new delivery."""
    try:
        data = request.get_json()
        delivery = service.create(data)
        return jsonify(delivery), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@dostavky_bp.route('/<int:dostavky_id>', methods=['PUT'])
def update_dostavky(dostavky_id):
    """Update existing delivery."""
    try:
        data = request.get_json()
        delivery = service.update(dostavky_id, data)
        if delivery:
            return jsonify(delivery), 200
        return jsonify({'error': 'Delivery not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@dostavky_bp.route('/<int:dostavky_id>', methods=['DELETE'])
def delete_dostavky(dostavky_id):
    """Delete delivery."""
    try:
        rows_affected = service.delete(dostavky_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'Delivery not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@dostavky_bp.route('/packages-by-courier/<int:courier_id>', methods=['GET'])
def get_packages_by_courier(courier_id):
    """Get all packages delivered by a specific courier (M:M relationship)."""
    try:
        packages = service.get_packages_by_courier(courier_id)
        return jsonify(packages), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
