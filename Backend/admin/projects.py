from flask import Blueprint, request, jsonify, session
import model

projects_bp = Blueprint('projects', __name__)

def require_login():
    return session.get('admin_logged_in', False)

@projects_bp.route('/api/projects', methods=['GET'])
def get_projects():
    data = model.get_all_projects()
    return jsonify({'success': True, 'data': list(data)})

@projects_bp.route('/api/admin/projects', methods=['POST'])
def create_project():
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    data = request.get_json()
    try:
        model.create_project(data)
        return jsonify({'success': True, 'message': 'Proyek berhasil ditambahkan'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@projects_bp.route('/api/admin/projects/<int:proj_id>', methods=['GET'])
def get_project(proj_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    proj = model.get_project_by_id(proj_id)
    if proj:
        return jsonify({'success': True, 'data': proj})
    return jsonify({'success': False, 'message': 'Proyek tidak ditemukan'}), 404

@projects_bp.route('/api/admin/projects/<int:proj_id>', methods=['PUT'])
def update_project(proj_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    data = request.get_json()
    try:
        model.update_project(proj_id, data)
        return jsonify({'success': True, 'message': 'Proyek berhasil diperbarui'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@projects_bp.route('/api/admin/projects/<int:proj_id>', methods=['DELETE'])
def delete_project(proj_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    try:
        model.delete_project(proj_id)
        return jsonify({'success': True, 'message': 'Proyek berhasil dihapus'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
