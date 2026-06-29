from flask import Blueprint, request, jsonify, session
import model

profiles_bp = Blueprint('profiles', __name__)

def require_login():
    if not session.get('admin_logged_in'):
        return False
    return True

@profiles_bp.route('/api/profile', methods=['GET'])
def get_profile():
    profile = model.get_profile()
    if profile:
        return jsonify({'success': True, 'data': profile})
    return jsonify({'success': False, 'message': 'Profil tidak ditemukan'}), 404

@profiles_bp.route('/api/admin/profile', methods=['PUT'])
def update_profile():
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    data = request.get_json()
    try:
        model.update_profile(data)
        return jsonify({'success': True, 'message': 'Profil berhasil diperbarui'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
