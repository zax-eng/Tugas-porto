import os
import resend
from flask import Blueprint, request, jsonify, session
import model

utama_bp = Blueprint('utama', __name__)

@utama_bp.route('/api/contact', methods=['POST'])
def send_contact():
    data = request.get_json()
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    message = data.get('message', '').strip()

    if not name or not email or not message:
        return jsonify({'success': False, 'message': 'Semua field harus diisi'}), 400

    # Simpan ke database
    try:
        model.save_contact_message({'name': name, 'email': email, 'message': message})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Gagal menyimpan pesan: {str(e)}'}), 500

    # Kirim email via Resend
    try:
        resend.api_key = os.getenv('RESEND_API_KEY')
        from_email = os.getenv('RESEND_FROM_EMAIL', 'onboarding@resend.dev')
        to_email = os.getenv('RESEND_TO_EMAIL')

        html_body = f"""
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
            <h2 style="color: #2563eb; border-bottom: 2px solid #2563eb; padding-bottom: 10px;">
                📬 Pesan Baru dari Portofolio
            </h2>
            <table style="width:100%; border-collapse: collapse;">
                <tr>
                    <td style="padding: 8px; font-weight: bold; width: 120px;">Nama:</td>
                    <td style="padding: 8px;">{name}</td>
                </tr>
                <tr style="background: #f8f9fa;">
                    <td style="padding: 8px; font-weight: bold;">Email:</td>
                    <td style="padding: 8px;"><a href="mailto:{email}">{email}</a></td>
                </tr>
                <tr>
                    <td style="padding: 8px; font-weight: bold; vertical-align: top;">Pesan:</td>
                    <td style="padding: 8px;">{message}</td>
                </tr>
            </table>
            <p style="color: #6b7280; font-size: 12px; margin-top: 20px;">
                Pesan ini dikirim otomatis dari formulir kontak website portofolio.
            </p>
        </div>
        """

        params = {
            "from": from_email,
            "to": [to_email] if to_email else [from_email],
            "subject": f"[Portofolio] Pesan dari {name}",
            "html": html_body,
        }
        resend.Emails.send(params)
        return jsonify({'success': True, 'message': 'Pesan berhasil dikirim! Terima kasih telah menghubungi kami.'})
    except Exception as e:
        # Pesan sudah tersimpan di DB meski email gagal
        return jsonify({
            'success': True,
            'message': 'Pesan tersimpan. (Catatan: pengiriman email gagal, pastikan konfigurasi Resend sudah benar)'
        })

@utama_bp.route('/api/admin/messages', methods=['GET'])
def get_messages():
    if not session.get('admin_logged_in'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    messages = model.get_all_messages()
    return jsonify({'success': True, 'data': list(messages)})

@utama_bp.route('/api/admin/messages/<int:msg_id>', methods=['DELETE'])
def delete_message(msg_id):
    if not session.get('admin_logged_in'):
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    try:
        model.delete_message(msg_id)
        return jsonify({'success': True, 'message': 'Pesan berhasil dihapus'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
