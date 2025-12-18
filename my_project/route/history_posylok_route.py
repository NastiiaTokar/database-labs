from flask import Blueprint, request, jsonify
from my_project.service.history_posylok_service import HistoryPosylokService

history_posylok_bp = Blueprint('history_posylok', __name__)
service = HistoryPosylokService()


@history_posylok_bp.route('', methods=['GET'])
def get_all_history():
    """Get all history records."""
    try:
        history = service.get_all()
        return jsonify(history), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@history_posylok_bp.route('/<int:history_id>', methods=['GET'])
def get_history(history_id):
    """Get history record by ID."""
    try:
        h = service.get_by_id(history_id)
        if h:
            return jsonify(h), 200
        return jsonify({'error': 'History record not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@history_posylok_bp.route('', methods=['POST'])
def create_history():
    """Create new history record."""
    try:
        data = request.get_json()
        h = service.create(data)
        return jsonify(h), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@history_posylok_bp.route('/<int:history_id>', methods=['PUT'])
def update_history(history_id):
    """Update existing history record."""
    try:
        data = request.get_json()
        h = service.update(history_id, data)
        if h:
            return jsonify(h), 200
        return jsonify({'error': 'History record not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@history_posylok_bp.route('/<int:history_id>', methods=['DELETE'])
def delete_history(history_id):
    """Delete history record."""
    try:
        rows_affected = service.delete(history_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'History record not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@history_posylok_bp.route('/packages-by-office/<int:office_id>', methods=['GET'])
def get_packages_by_office(office_id):
    """Get all packages that passed through a specific office (M:M relationship)."""
    try:
        packages = service.get_packages_by_office(office_id)
        return jsonify(packages), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
