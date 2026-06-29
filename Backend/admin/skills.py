from flask import Blueprint, request, jsonify, session
import model

skills_bp = Blueprint('skills', __name__)

def require_login():
    return session.get('admin_logged_in', False)

@skills_bp.route('/api/skills', methods=['GET'])
def get_skills():
    skills = model.get_all_skills()
    return jsonify({'success': True, 'data': list(skills)})

@skills_bp.route('/api/admin/skills', methods=['POST'])
def create_skill():
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    data = request.get_json()
    try:
        model.create_skill(data)
        return jsonify({'success': True, 'message': 'Skill berhasil ditambahkan'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@skills_bp.route('/api/admin/skills/<int:skill_id>', methods=['GET'])
def get_skill(skill_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    skill = model.get_skill_by_id(skill_id)
    if skill:
        return jsonify({'success': True, 'data': skill})
    return jsonify({'success': False, 'message': 'Skill tidak ditemukan'}), 404

@skills_bp.route('/api/admin/skills/<int:skill_id>', methods=['PUT'])
def update_skill(skill_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    data = request.get_json()
    try:
        model.update_skill(skill_id, data)
        return jsonify({'success': True, 'message': 'Skill berhasil diperbarui'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@skills_bp.route('/api/admin/skills/<int:skill_id>', methods=['DELETE'])
def delete_skill(skill_id):
    if not require_login():
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    try:
        model.delete_skill(skill_id)
        return jsonify({'success': True, 'message': 'Skill berhasil dihapus'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
