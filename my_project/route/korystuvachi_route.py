from flask import Blueprint, request, jsonify
from my_project.service.korystuvachi_service import KorystuvachiService

korystuvachi_bp = Blueprint('korystuvachi', __name__)
service = KorystuvachiService()


@korystuvachi_bp.route('', methods=['GET'])
def get_all_korystuvachi():
    """Get all users."""
    try:
        users = service.get_all()
        return jsonify(users), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@korystuvachi_bp.route('/<int:korystuvachi_id>', methods=['GET'])
def get_korystuvachi(korystuvachi_id):
    """Get user by ID."""
    try:
        user = service.get_by_id(korystuvachi_id)
        if user:
            return jsonify(user), 200
        return jsonify({'error': 'User not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@korystuvachi_bp.route('', methods=['POST'])
def create_korystuvachi():
    """Create new user."""
    try:
        data = request.get_json()
        user = service.create(data)
        return jsonify(user), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@korystuvachi_bp.route('/<int:korystuvachi_id>', methods=['PUT'])
def update_korystuvachi(korystuvachi_id):
    """Update existing user."""
    try:
        data = request.get_json()
        user = service.update(korystuvachi_id, data)
        if user:
            return jsonify(user), 200
        return jsonify({'error': 'User not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@korystuvachi_bp.route('/<int:korystuvachi_id>', methods=['DELETE'])
def delete_korystuvachi(korystuvachi_id):
    """Delete user."""
    try:
        rows_affected = service.delete(korystuvachi_id)
        if rows_affected > 0:
            return '', 204
        return jsonify({'error': 'User not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
