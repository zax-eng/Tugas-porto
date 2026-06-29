# 🌐 Aplikasi Web Portofolio
**Python Flask + TiDB + Cloudinary + Resend**

---

## 📁 Struktur Folder
```
TUGAS_PORTOFOLIO/
├── Backend/
│   ├── admin/          → Route API untuk panel admin
│   └── utama/          → Route API untuk halaman utama (contact)
├── Frontend/
│   ├── admin/          → Halaman HTML admin panel
│   └── utama/          → Halaman HTML portofolio publik
├── .env                → Konfigurasi rahasia (JANGAN di-upload ke GitHub)
├── .env.example        → Contoh file .env
├── app.py              → Entry point aplikasi Flask
├── config.py           → Konfigurasi dari .env
├── model.py            → Fungsi database
├── requirements.txt    → Daftar library Python
└── DB_NIM_NAMA.sql     → File SQL database
```

---

## ⚙️ Cara Menjalankan

### 1. Install Python
Pastikan Python 3.9+ sudah terinstall:
```bash
python --version
```

### 2. Buat Virtual Environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Konfigurasi .env
Salin `.env.example` menjadi `.env` lalu isi dengan credential Anda:
```bash
cp .env.example .env
```

### 5. Setup Database TiDB
- Buat akun di https://tidbcloud.com
- Buat cluster baru (Free Tier tersedia)
- Buat database bernama `portfolio_db`
- Import file `DB_NIM_NAMA.sql`
- Isi kredensial TiDB ke file `.env`

### 6. Setup Cloudinary
- Buat akun di https://cloudinary.com
- Ambil Cloud Name, API Key, API Secret dari Dashboard
- Isi ke file `.env`

### 7. Setup Resend
- Buat akun di https://resend.com
- Buat API Key baru
- Isi ke file `.env`

### 8. Jalankan Aplikasi
```bash
python app.py
```

Buka browser: **http://localhost:5000**

Admin Panel: **http://localhost:5000/admin/**
- Username: `admin`
- Password: `admin123`

---

## 🔑 Kredensial Default Admin
| Field | Value |
|-------|-------|
| Username | admin |
| Password | admin123 |

Bisa diubah di file `.env`
