from flask import Blueprint, jsonify, session
import model

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/api/admin/dashboard', methods=['GET'])
def get_dashboard_stats():
    if not session.get('admin_logged_in'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    try:
        skills = model.get_all_skills()
        experience = model.get_all_experience()
        projects = model.get_all_projects()
        messages = model.get_all_messages()

        return jsonify({
            'success': True,
            'data': {
                'total_skills': len(list(skills)),
                'total_experience': len(list(experience)),
                'total_projects': len(list(projects)),
                'total_messages': len(list(messages)),
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
