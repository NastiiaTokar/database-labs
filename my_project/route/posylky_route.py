from flask import Blueprint, request, jsonify
from my_project.service.posylky_service import PosylkyService

posylky_bp = Blueprint('posylky', __name__)
service = PosylkyService()


@posylky_bp.route('', methods=['GET'])
def get_all_posylky():
    """Get all packages."""
    try:
        packages = service.get_all()
        return jsonify(packages), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@posylky_bp.route('/<int:posylky_id>', methods=['GET'])
def get_posylky(posylky_id):
    """Get package by ID."""
    try:
        package = service.get_by_id(posylky_id)
        if package:
            return jsonify(package), 200
        return jsonify({'error': 'Package not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@posylky_bp.route('', methods=['POST'])
def create_posylky():
    """Create new package."""
    try:
        data = request.get_json()
        package = service.create(data)
        return jsonify(package), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@posylky_bp.route('/<int:posylky_id>', methods=['PUT'])
def update_posylky(posylky_id):
    """Update existing package."""
    try:
        data = request.get_json()
        package = service.update(posylky_id, data)
        if package:
            return jsonify(package), 200
        return jsonify({'error': 'Package not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@posylky_bp.route('/<int:posylky_id>', methods=['DELETE'])
def delete_posylky(posylky_id):
    """Delete package."""
    try:
        rows_affected = service.delete(posylky_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'Package not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@posylky_bp.route('/by-sender/<int:sender_id>', methods=['GET'])
def get_by_sender(sender_id):
    """Get all packages sent by a specific user (M:1 relationship)."""
    try:
        packages = service.get_by_sender(sender_id)
        return jsonify(packages), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@posylky_bp.route('/by-receiver/<int:receiver_id>', methods=['GET'])
def get_by_receiver(receiver_id):
    """Get all packages for a specific receiver (M:1 relationship)."""
    try:
        packages = service.get_by_receiver(receiver_id)
        return jsonify(packages), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@posylky_bp.route('/by-type/<int:type_id>', methods=['GET'])
def get_by_type(type_id):
    """Get all packages of a specific type (M:1 relationship)."""
    try:
        packages = service.get_by_type(type_id)
        return jsonify(packages), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
