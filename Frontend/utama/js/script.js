/* ============================================================
   PORTFOLIO - MAIN SCRIPT
   ============================================================ */

const API = '';

// ======= NAVBAR =======
const navbar = document.getElementById('navbar');
const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('nav-menu');
const navLinks = document.querySelectorAll('.nav-link');

window.addEventListener('scroll', () => {
    if (window.scrollY > 50) navbar.classList.add('scrolled');
    else navbar.classList.remove('scrolled');
    highlightActiveNav();
});

hamburger.addEventListener('click', () => {
    navMenu.classList.toggle('active');
});

navLinks.forEach(link => {
    link.addEventListener('click', () => navMenu.classList.remove('active'));
});

function highlightActiveNav() {
    const sections = document.querySelectorAll('section[id]');
    sections.forEach(section => {
        const top = section.offsetTop - 80;
        const bottom = top + section.offsetHeight;
        const link = document.querySelector(`.nav-link[href="#${section.id}"]`);
        if (link) {
            if (window.scrollY >= top && window.scrollY < bottom) link.classList.add('active');
            else link.classList.remove('active');
        }
    });
}

// ======= LOAD PROFILE =======
async function loadProfile() {
    try {
        const res = await fetch(`${API}/api/profile`);
        const json = await res.json();
        if (!json.success) return;
        const p = json.data;

        document.getElementById('hero-name').textContent = p.name || '';
        document.getElementById('hero-title').textContent = p.title || '';
        document.getElementById('nav-logo').textContent = (p.name || 'Porto').split(' ')[0] + '.';
        document.title = `Portofolio - ${p.name || ''}`;

        const photo = p.photo_url || '';
        const fallback = `https://ui-avatars.com/api/?name=${encodeURIComponent(p.name||'P')}&size=400&background=2563eb&color=fff&bold=true`;
        document.getElementById('hero-photo').src = photo || fallback;
        document.getElementById('about-photo').src = photo || fallback;

        document.getElementById('about-title').textContent = p.title || '';
        document.getElementById('about-desc').textContent = p.about || '';
        document.getElementById('about-email').textContent = p.email || '-';
        document.getElementById('about-phone').textContent = p.phone || '-';
        document.getElementById('about-location').textContent = p.location || '-';

        if (p.github) { document.getElementById('social-github').href = p.github; document.getElementById('footer-github').href = p.github; }
        if (p.linkedin) { document.getElementById('social-linkedin').href = p.linkedin; document.getElementById('footer-linkedin').href = p.linkedin; }
        if (p.instagram) { document.getElementById('social-instagram').href = p.instagram; document.getElementById('footer-instagram').href = p.instagram; }

        const year = new Date().getFullYear();
        document.getElementById('footer-name').textContent = `© ${year} ${p.name || 'Portfolio'}. All Rights Reserved.`;
    } catch (e) { console.error('Profile error:', e); }
}

// ======= LOAD SKILLS =======
async function loadSkills() {
    try {
        const res = await fetch(`${API}/api/skills`);
        const json = await res.json();
        const grid = document.getElementById('skills-grid');
        if (!json.success || !json.data.length) {
            grid.innerHTML = '<p style="text-align:center;color:#64748b;">Belum ada data skill.</p>';
            return;
        }
        grid.innerHTML = json.data.map(s => `
            <div class="skill-card">
                <div class="skill-header">
                    <div class="skill-icon"><i class="${s.icon_class || 'fas fa-code'}"></i></div>
                    <span class="skill-name">${s.name}</span>
                </div>
                <div class="skill-bar-bg">
                    <div class="skill-bar" data-level="${s.level}"></div>
                </div>
                <div class="skill-level">${s.level}%</div>
            </div>
        `).join('');
        animateSkillBars();
    } catch (e) { console.error('Skills error:', e); }
}

function animateSkillBars() {
    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const bars = entry.target.querySelectorAll('.skill-bar');
                bars.forEach(bar => { bar.style.width = bar.dataset.level + '%'; });
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.3 });
    const grid = document.getElementById('skills-grid');
    if (grid) observer.observe(grid);
}

// ======= LOAD EXPERIENCE =======
async function loadExperience() {
    try {
        const res = await fetch(`${API}/api/experience`);
        const json = await res.json();
        const timeline = document.getElementById('timeline');
        if (!json.success || !json.data.length) {
            timeline.innerHTML = '<p style="text-align:center;color:#64748b;">Belum ada data pengalaman.</p>';
            return;
        }
        timeline.innerHTML = json.data.map(e => `
            <div class="timeline-item">
                <div class="timeline-dot"></div>
                <div class="timeline-content">
                    <div class="timeline-date">${e.start_year} - ${e.end_year || 'Sekarang'}</div>
                    <h3>${e.title}</h3>
                    <h4>${e.company}</h4>
                    <p>${e.description || ''}</p>
                </div>
                <div style="flex:1"></div>
            </div>
        `).join('');
    } catch (e) { console.error('Experience error:', e); }
}

// ======= LOAD PROJECTS =======
async function loadProjects() {
    try {
        const res = await fetch(`${API}/api/projects`);
        const json = await res.json();
        const grid = document.getElementById('projects-grid');
        if (!json.success || !json.data.length) {
            grid.innerHTML = '<p style="text-align:center;color:#64748b;">Belum ada data proyek.</p>';
            return;
        }
        grid.innerHTML = json.data.map(p => {
            const techTags = (p.tech_stack || '').split(',').map(t =>
                `<span class="tech-tag">${t.trim()}</span>`
            ).join('');
            const imgHTML = p.image_url
                ? `<img src="${p.image_url}" alt="${p.title}" onerror="this.parentElement.innerHTML='<i class=\\'fas fa-code project-img-placeholder\\'></i>'">`
                : `<i class="fas fa-code project-img-placeholder"></i>`;
            return `
                <div class="project-card">
                    <div class="project-img">${imgHTML}</div>
                    <div class="project-body">
                        <h3>${p.title}</h3>
                        <p>${p.description || ''}</p>
                        <div class="project-stack">${techTags}</div>
                        <div class="project-links">
                            <a href="${p.demo_url || '#'}" target="_blank" class="link-demo"><i class="fas fa-external-link-alt"></i> Demo</a>
                            <a href="${p.code_url || '#'}" target="_blank" class="link-code"><i class="fab fa-github"></i> Code</a>
                        </div>
                    </div>
                </div>
            `;
        }).join('');
    } catch (e) { console.error('Projects error:', e); }
}

// ======= CONTACT FORM =======
document.getElementById('contact-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = document.getElementById('send-btn');
    const alert = document.getElementById('contact-alert');

    const body = {
        name: document.getElementById('contact-name').value,
        email: document.getElementById('contact-email').value,
        message: document.getElementById('contact-message').value
    };

    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Mengirim...';

    try {
        const res = await fetch(`${API}/api/contact`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(body)
        });
        const json = await res.json();
        alert.style.display = 'block';
        if (json.success) {
            alert.className = 'alert alert-success';
            alert.textContent = json.message;
            e.target.reset();
        } else {
            alert.className = 'alert alert-error';
            alert.textContent = json.message || 'Gagal mengirim pesan.';
        }
    } catch (err) {
        alert.style.display = 'block';
        alert.className = 'alert alert-error';
        alert.textContent = 'Terjadi kesalahan. Periksa koneksi Anda.';
    }

    btn.disabled = false;
    btn.innerHTML = '<i class="fas fa-paper-plane"></i> Kirim Pesan';
    setTimeout(() => { alert.style.display = 'none'; }, 5000);
});

// ======= INIT =======
document.addEventListener('DOMContentLoaded', () => {
    loadProfile();
    loadSkills();
    loadExperience();
    loadProjects();
});
