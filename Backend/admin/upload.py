import os
import cloudinary
import cloudinary.uploader
from flask import Blueprint, request, jsonify, session

upload_bp = Blueprint('upload', __name__)

def configure_cloudinary():
    cloudinary.config(
        cloud_name=os.getenv('CLOUDINARY_CLOUD_NAME'),
        api_key=os.getenv('CLOUDINARY_API_KEY'),
        api_secret=os.getenv('CLOUDINARY_API_SECRET')
    )

@upload_bp.route('/api/admin/upload', methods=['POST'])
def upload_image():
    if not session.get('admin_logged_in'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'Tidak ada file yang diunggah'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'message': 'Nama file kosong'}), 400

    allowed_ext = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
    ext = file.filename.rsplit('.', 1)[-1].lower()
    if ext not in allowed_ext:
        return jsonify({'success': False, 'message': 'Format file tidak didukung'}), 400

    try:
        configure_cloudinary()
        folder = request.form.get('folder', 'portfolio')
        result = cloudinary.uploader.upload(
            file,
            folder=folder,
            resource_type='image'
        )
        return jsonify({
            'success': True,
            'message': 'Gambar berhasil diunggah ke Cloudinary',
            'url': result['secure_url'],
            'public_id': result['public_id']
        })
    except Exception as e:
        return jsonify({'success': False, 'message': f'Upload gagal: {str(e)}'}), 500

@upload_bp.route('/api/admin/upload/delete', methods=['POST'])
def delete_image():
    if not session.get('admin_logged_in'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    data = request.get_json()
    public_id = data.get('public_id')
    if not public_id:
        return jsonify({'success': False, 'message': 'Public ID diperlukan'}), 400

    try:
        configure_cloudinary()
        result = cloudinary.uploader.destroy(public_id)
        return jsonify({'success': True, 'message': 'Gambar berhasil dihapus', 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
