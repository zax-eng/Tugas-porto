-- ============================================================
-- Portfolio Database Schema
-- Ganti DB_NIM_NAMA sesuai NIM dan Nama kamu
-- ============================================================

CREATE DATABASE IF NOT EXISTS portfolio_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE portfolio_db;

-- Tabel Profiles
CREATE TABLE IF NOT EXISTS profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    title VARCHAR(150) NOT NULL,
    about TEXT,
    email VARCHAR(100),
    phone VARCHAR(20),
    location VARCHAR(100),
    github VARCHAR(200),
    linkedin VARCHAR(200),
    instagram VARCHAR(200),
    photo_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Tabel Skills
CREATE TABLE IF NOT EXISTS skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    level INT NOT NULL DEFAULT 80 COMMENT 'Persentase 0-100',
    icon_class VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabel Experience
CREATE TABLE IF NOT EXISTS experience (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    company VARCHAR(150) NOT NULL,
    start_year VARCHAR(10) NOT NULL,
    end_year VARCHAR(20) DEFAULT 'Sekarang',
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabel Projects
CREATE TABLE IF NOT EXISTS projects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    description TEXT,
    tech_stack VARCHAR(255),
    demo_url VARCHAR(255) DEFAULT '#',
    code_url VARCHAR(255) DEFAULT '#',
    image_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabel Contact Messages
CREATE TABLE IF NOT EXISTS contact_messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    message TEXT NOT NULL,
    is_read TINYINT(1) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- Data Awal (Seed Data)
-- ============================================================

INSERT INTO profiles (name, title, about, email, phone, location, github, linkedin, instagram, photo_url)
VALUES (
    'Nama Kamu',
    'Mahasiswa Sistem Informasi & Web Developer',
    'Saya adalah mahasiswa Sistem Informasi yang memiliki minat besar dalam pengembangan web. Saya berfokus pada pembuatan aplikasi web yang efisien, fungsional, dan menarik menggunakan Python Flask, HTML, CSS, dan JavaScript. Saya selalu berusaha belajar teknologi baru dan menerapkan best practices dalam setiap proyek.',
    'kamu@email.com',
    '+62 812-3456-7890',
    'Indonesia',
    'https://github.com/username',
    'https://linkedin.com/in/username',
    'https://instagram.com/username',
    ''
);

INSERT INTO skills (name, level, icon_class) VALUES
('Python', 85, 'fab fa-python'),
('Flask / Backend', 80, 'fas fa-server'),
('HTML & CSS', 90, 'fab fa-html5'),
('JavaScript', 75, 'fab fa-js'),
('SQL & Database', 80, 'fas fa-database'),
('Git & GitHub', 75, 'fab fa-git-alt');

INSERT INTO experience (title, company, start_year, end_year, description) VALUES
('Mahasiswa Sistem Informasi', 'Universitas Nama Kampus', '2022', 'Sekarang',
 'Mempelajari dasar-dasar sistem informasi, basis data, pemrograman web, dan rekayasa perangkat lunak. Aktif mengikuti proyek akademik berbasis web.'),
('Anggota Divisi IT', 'Himpunan Mahasiswa Sistem Informasi', '2023', '2024',
 'Mengelola website organisasi, membuat sistem pendaftaran event online, serta mendokumentasikan kegiatan teknis untuk anggota baru.'),
('Peserta Bootcamp Web Development', 'Platform Online', '2023', '2023',
 'Menyelesaikan kelas intensif tentang pengembangan web dengan Python Flask, termasuk pembuatan REST API dan integrasi database.');

INSERT INTO projects (title, description, tech_stack, demo_url, code_url, image_url) VALUES
('Sistem Manajemen Inventaris',
 'Aplikasi web untuk melacak stok barang masuk dan keluar dengan laporan bulanan otomatis.',
 'Python Flask, MySQL, HTML/CSS',
 '#', '#', ''),
('REST API Manajemen Data',
 'Backend service yang menyediakan endpoint RESTful untuk autentikasi pengguna dan manajemen data.',
 'Flask-RESTful, JWT, PostgreSQL',
 '#', '#', ''),
('Aplikasi Web Portofolio',
 'Website portofolio pribadi yang dinamis dengan panel admin untuk mengelola semua konten.',
 'Python Flask, TiDB, Cloudinary',
 '#', '#', '');
