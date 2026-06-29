import os
import pymysql
from config import Config

def get_connection():
    """Membuat koneksi ke TiDB"""
    try:
        ssl_config = {}
        ssl_ca = os.getenv('TIDB_SSL_CA')
        if ssl_ca and os.path.exists(ssl_ca):
            ssl_config = {'ca': ssl_ca}

        conn = pymysql.connect(
            host=os.getenv('TIDB_HOST'),
            port=int(os.getenv('TIDB_PORT', 4000)),
            user=os.getenv('TIDB_USER'),
            password=os.getenv('TIDB_PASSWORD'),
            database=os.getenv('TIDB_DATABASE', 'portfolio_db'),
            ssl={'ssl_mode': 'REQUIRED'},
            cursorclass=pymysql.cursors.DictCursor,
            charset='utf8mb4',
            autocommit=True
        )
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        raise e


# ==================== PROFILE ====================
def get_profile():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM profiles LIMIT 1")
            return cur.fetchone()
    finally:
        conn.close()

def update_profile(data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE profiles SET
                    name=%s, title=%s, about=%s,
                    email=%s, phone=%s, location=%s,
                    github=%s, linkedin=%s, instagram=%s,
                    photo_url=%s
                WHERE id=1
            """, (
                data['name'], data['title'], data['about'],
                data['email'], data['phone'], data['location'],
                data['github'], data['linkedin'], data['instagram'],
                data.get('photo_url')
            ))
        conn.commit()
    finally:
        conn.close()


# ==================== SKILLS ====================
def get_all_skills():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM skills ORDER BY id DESC")
            return cur.fetchall()
    finally:
        conn.close()

def get_skill_by_id(skill_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM skills WHERE id=%s", (skill_id,))
            return cur.fetchone()
    finally:
        conn.close()

def create_skill(data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO skills (name, level, icon_class) VALUES (%s, %s, %s)",
                (data['name'], data['level'], data.get('icon_class', ''))
            )
        conn.commit()
    finally:
        conn.close()

def update_skill(skill_id, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE skills SET name=%s, level=%s, icon_class=%s WHERE id=%s",
                (data['name'], data['level'], data.get('icon_class', ''), skill_id)
            )
        conn.commit()
    finally:
        conn.close()

def delete_skill(skill_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM skills WHERE id=%s", (skill_id,))
        conn.commit()
    finally:
        conn.close()


# ==================== EXPERIENCE ====================
def get_all_experience():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM experience ORDER BY start_year DESC")
            return cur.fetchall()
    finally:
        conn.close()

def get_experience_by_id(exp_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM experience WHERE id=%s", (exp_id,))
            return cur.fetchone()
    finally:
        conn.close()

def create_experience(data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO experience (title, company, start_year, end_year, description)
                VALUES (%s, %s, %s, %s, %s)
            """, (data['title'], data['company'], data['start_year'],
                  data.get('end_year', 'Sekarang'), data['description']))
        conn.commit()
    finally:
        conn.close()

def update_experience(exp_id, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE experience SET title=%s, company=%s,
                start_year=%s, end_year=%s, description=%s WHERE id=%s
            """, (data['title'], data['company'], data['start_year'],
                  data.get('end_year', 'Sekarang'), data['description'], exp_id))
        conn.commit()
    finally:
        conn.close()

def delete_experience(exp_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM experience WHERE id=%s", (exp_id,))
        conn.commit()
    finally:
        conn.close()


# ==================== PROJECTS ====================
def get_all_projects():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM projects ORDER BY id DESC")
            return cur.fetchall()
    finally:
        conn.close()

def get_project_by_id(proj_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM projects WHERE id=%s", (proj_id,))
            return cur.fetchone()
    finally:
        conn.close()

def create_project(data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO projects (title, description, tech_stack, demo_url, code_url, image_url)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (data['title'], data['description'], data['tech_stack'],
                  data.get('demo_url', '#'), data.get('code_url', '#'),
                  data.get('image_url', '')))
        conn.commit()
    finally:
        conn.close()

def update_project(proj_id, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE projects SET title=%s, description=%s, tech_stack=%s,
                demo_url=%s, code_url=%s, image_url=%s WHERE id=%s
            """, (data['title'], data['description'], data['tech_stack'],
                  data.get('demo_url', '#'), data.get('code_url', '#'),
                  data.get('image_url', ''), proj_id))
        conn.commit()
    finally:
        conn.close()

def delete_project(proj_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM projects WHERE id=%s", (proj_id,))
        conn.commit()
    finally:
        conn.close()


# ==================== CONTACT MESSAGES ====================
def save_contact_message(data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO contact_messages (name, email, message)
                VALUES (%s, %s, %s)
            """, (data['name'], data['email'], data['message']))
        conn.commit()
    finally:
        conn.close()

def get_all_messages():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM contact_messages ORDER BY created_at DESC")
            return cur.fetchall()
    finally:
        conn.close()

def delete_message(msg_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM contact_messages WHERE id=%s", (msg_id,))
        conn.commit()
    finally:
        conn.close()
