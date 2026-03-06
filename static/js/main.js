// ── Navbar scroll effect ──────────────────────────────────────
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 40);
});

// ── Ambient cursor glow ───────────────────────────────────────
const glow = document.getElementById('cursor-glow');
window.addEventListener('mousemove', (e) => {
  glow.style.left = e.clientX + 'px';
  glow.style.top  = e.clientY + 'px';
});

// ── Scroll reveal ─────────────────────────────────────────────
const reveals = document.querySelectorAll('.reveal');
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const delay = entry.target.style.getPropertyValue('--delay') || '0s';
      entry.target.style.transitionDelay = delay;
      entry.target.classList.add('visible');
    }
  });
}, { threshold: 0.1 });

reveals.forEach(el => observer.observe(el));

// ── Smooth scroll for nav links ───────────────────────────────
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', (e) => {
    const target = document.querySelector(link.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth' });
    }
  });
});

// ── Typing effect for hero role ───────────────────────────────
const roles = [
  'AI/ML Student & RAG Systems Builder',
  'Python Developer in Progress',
  'Building Intelligent Pipelines',
  'Amsterdam · AUAS · Dreaming Big',
];
let roleIndex = 0, charIndex = 0, isDeleting = false;
const roleEl = document.querySelector('.hero-role');

if (roleEl) {
  const baseHTML = ''; // We'll replace inner content
  function typeRole() {
    const current = roles[roleIndex];
    const displayed = isDeleting
      ? current.substring(0, charIndex--)
      : current.substring(0, charIndex++);

    roleEl.innerHTML = displayed + '<span class="cursor-blink">_</span>';

    let speed = isDeleting ? 40 : 70;
    if (!isDeleting && charIndex > current.length) {
      speed = 2000; isDeleting = true;
    } else if (isDeleting && charIndex === 0) {
      isDeleting = false;
      roleIndex = (roleIndex + 1) % roles.length;
      speed = 300;
    }
    setTimeout(typeRole, speed);
  }
  setTimeout(typeRole, 1200);
}

// ── Stagger skill card reveals ────────────────────────────────
document.querySelectorAll('.skill-card').forEach((card, i) => {
  card.style.setProperty('--delay', `${i * 0.07}s`);
});
