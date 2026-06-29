/* ============================================================
   ADMIN BASE JS - Auth check, sidebar, shared utilities
   ============================================================ */

// ======= AUTH CHECK =======
async function checkAuth() {
    try {
        const res = await fetch('/api/admin/check-auth');
        if (!res.ok) {
            window.location.href = '/admin/login';
            return false;
        }
        const json = await res.json();
        if (!json.authenticated) {
            window.location.href = '/admin/login';
            return false;
        }
        // Set username in sidebar
        const el = document.getElementById('admin-username');
        if (el) el.textContent = json.username || 'Admin';
        return true;
    } catch (e) {
        window.location.href = '/admin/login';
        return false;
    }
}

// ======= LOGOUT =======
async function logout() {
    if (!confirm('Yakin ingin keluar?')) return;
    await fetch('/api/admin/logout', { method: 'POST' });
    window.location.href = '/admin/login';
}

// ======= SIDEBAR ACTIVE LINK =======
function setActiveLink() {
    const path = window.location.pathname;
    document.querySelectorAll('.sidebar-link').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === path) link.classList.add('active');
    });
}

// ======= ALERT HELPER =======
function showAlert(containerId, message, type = 'success') {
    const el = document.getElementById(containerId);
    if (!el) return;
    el.style.display = 'block';
    el.className = `alert alert-${type}`;
    el.innerHTML = `<i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'}"></i> ${message}`;
    setTimeout(() => { el.style.display = 'none'; }, 4000);
}

// ======= MODAL HELPERS =======
function openModal(id) {
    document.getElementById(id).classList.add('active');
}
function closeModal(id) {
    document.getElementById(id).classList.remove('active');
}

// ======= CONFIRM DELETE =======
function confirmDelete(message, callback) {
    if (confirm(`⚠️ ${message}\n\nTindakan ini tidak dapat dibatalkan.`)) {
        callback();
    }
}

// ======= INIT =======
document.addEventListener('DOMContentLoaded', () => {
    checkAuth();
    setActiveLink();
});
