from flask import Blueprint, request, jsonify, session
import model

experience_bp = Blueprint('experience', __name__)

def require_login():
    return session.get('admin_logged_in', False)

@experience_bp.route('/api/experience', methods=['GET'])
def get_experience():
    data = model.get_all_experience()
    return jsonify({'success': True, 'data': list(data)})

@experience_bp.route('/api/admin/experience', methods=['POST'])
def create_experience():
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    data = request.get_json()
    try:
        model.create_experience(data)
        return jsonify({'success': True, 'message': 'Pengalaman berhasil ditambahkan'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@experience_bp.route('/api/admin/experience/<int:exp_id>', methods=['GET'])
def get_exp(exp_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    exp = model.get_experience_by_id(exp_id)
    if exp:
        return jsonify({'success': True, 'data': exp})
    return jsonify({'success': False, 'message': 'Data tidak ditemukan'}), 404

@experience_bp.route('/api/admin/experience/<int:exp_id>', methods=['PUT'])
def update_experience(exp_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    data = request.get_json()
    try:
        model.update_experience(exp_id, data)
        return jsonify({'success': True, 'message': 'Pengalaman berhasil diperbarui'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@experience_bp.route('/api/admin/experience/<int:exp_id>', methods=['DELETE'])
def delete_experience(exp_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    try:
        model.delete_experience(exp_id)
        return jsonify({'success': True, 'message': 'Pengalaman berhasil dihapus'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
