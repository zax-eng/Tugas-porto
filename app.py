import os
import sys
from flask import Flask, send_from_directory, session
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__, static_folder='Frontend', static_url_path='')
app.secret_key = os.getenv('SECRET_KEY', 'dev_secret_key')
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = False  # Set True untuk HTTPS

# ============================================================
# Register Blueprints
# ============================================================
from Backend.admin.login import login_bp
from Backend.admin.profiles import profiles_bp
from Backend.admin.skills import skills_bp
from Backend.admin.experience import experience_bp
from Backend.admin.projects import projects_bp
from Backend.admin.upload import upload_bp
from Backend.admin.dashboard import dashboard_bp
from Backend.utama.utama import utama_bp

app.register_blueprint(login_bp)
app.register_blueprint(profiles_bp)
app.register_blueprint(skills_bp)
app.register_blueprint(experience_bp)
app.register_blueprint(projects_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(utama_bp)

# ============================================================
# Serve Frontend HTML files
# ============================================================
@app.route('/')
def index():
    return send_from_directory('Frontend', 'index.html')

@app.route('/admin/')
@app.route('/admin/login')
def admin_login_page():
    return send_from_directory('Frontend/admin', 'login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    return send_from_directory('Frontend/admin', 'dashboard.html')

@app.route('/admin/profiles')
def admin_profiles():
    return send_from_directory('Frontend/admin', 'profiles.html')

@app.route('/admin/skills')
def admin_skills():
    return send_from_directory('Frontend/admin', 'skills.html')

@app.route('/admin/experience')
def admin_experience():
    return send_from_directory('Frontend/admin', 'experience.html')

@app.route('/admin/projects')
def admin_projects():
    return send_from_directory('Frontend/admin', 'projects.html')

# ============================================================
# Init Blueprints packages
# ============================================================
if not os.path.exists('Backend/__init__.py'):
    open('Backend/__init__.py', 'w').close()
if not os.path.exists('Backend/admin/__init__.py'):
    open('Backend/admin/__init__.py', 'w').close()
if not os.path.exists('Backend/utama/__init__.py'):
    open('Backend/utama/__init__.py', 'w').close()

# ============================================================
if __name__ == '__main__':
    print("=" * 50)
    print("  Portfolio App Running!")
    print("  URL: http://localhost:5000")
    print("  Admin: http://localhost:5000/admin/")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)
