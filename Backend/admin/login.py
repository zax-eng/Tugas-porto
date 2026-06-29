import os
from flask import Blueprint, request, jsonify, session

login_bp = Blueprint('login', __name__)

@login_bp.route('/api/admin/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')

    admin_user = os.getenv('ADMIN_USERNAME', 'admin')
    admin_pass = os.getenv('ADMIN_PASSWORD', 'admin123')

    if username == admin_user and password == admin_pass:
        session['admin_logged_in'] = True
        session['admin_username'] = username
        return jsonify({'success': True, 'message': 'Login berhasil'})
    else:
        return jsonify({'success': False, 'message': 'Username atau password salah'}), 401

@login_bp.route('/api/admin/logout', methods=['POST'])
def admin_logout():
    session.clear()
    return jsonify({'success': True, 'message': 'Logout berhasil'})

@login_bp.route('/api/admin/check-auth', methods=['GET'])
def check_auth():
    if session.get('admin_logged_in'):
        return jsonify({'authenticated': True, 'username': session.get('admin_username')})
    return jsonify({'authenticated': False}), 401
@login_bp.route('/api/admin/change-password', methods=['POST'])
def change_password():
    if not session.get('admin_logged_in'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    data = request.get_json()
    old_password = data.get('old_password', '')
    new_password = data.get('new_password', '')

    if old_password != os.getenv('ADMIN_PASSWORD'):
        return jsonify({'success': False, 'message': 'Password lama salah!'}), 400

    env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env')
    with open(env_path, 'r') as f:
        content = f.read()

    content = content.replace(
        f"ADMIN_PASSWORD={old_password}",
        f"ADMIN_PASSWORD={new_password}"
    )

    with open(env_path, 'w') as f:
        f.write(content)

    os.environ['ADMIN_PASSWORD'] = new_password
    return jsonify({'success': True, 'message': 'Password berhasil diubah!'})