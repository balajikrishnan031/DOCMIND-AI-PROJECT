/* DocMind AI — Lightweight Motion & Interaction Engine (v4.0) */

document.addEventListener('DOMContentLoaded', () => {
    const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // 1. Staggered Scroll Reveal via IntersectionObserver
    const revealEls = document.querySelectorAll('.dm-reveal');
    if (revealEls.length && 'IntersectionObserver' in window && !prefersReduced) {
        const observer = new IntersectionObserver((entries, obs) => {
            entries.forEach((entry, idx) => {
                if (entry.isIntersecting) {
                    const delay = Math.min(idx * 55, 240);
                    setTimeout(() => entry.target.classList.add('is-visible'), delay);
                    obs.unobserve(entry.target);
                }
            });
        }, { threshold: 0.08, rootMargin: '0px 0px -24px 0px' });
        revealEls.forEach(el => observer.observe(el));
    } else {
        revealEls.forEach(el => el.classList.add('is-visible'));
    }

    // 2. Reading Progress Indicator
    const progressEl = document.getElementById('dmScrollProgress');
    if (progressEl) {
        const updateProgress = () => {
            const docHeight = document.documentElement.scrollHeight - window.innerHeight;
            const pct = docHeight > 0 ? Math.min(100, (window.scrollY / docHeight) * 100) : 0;
            progressEl.style.width = `${pct}%`;
        };
        window.addEventListener('scroll', updateProgress, { passive: true });
        updateProgress();
    }

    // 3. Smooth Anchor Scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', (e) => {
            const href = anchor.getAttribute('href');
            if (href && href.length > 1) {
                const target = document.querySelector(href);
                if (target) {
                    e.preventDefault();
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            }
        });
    });

    // 4. Button Ripple Feedback
    if (!prefersReduced) {
        document.addEventListener('click', (e) => {
            const btn = e.target.closest('.dm-btn');
            if (!btn) return;
            const rect = btn.getBoundingClientRect();
            const ripple = document.createElement('span');
            const size = Math.max(rect.width, rect.height);
            ripple.className = 'dm-ripple';
            ripple.style.width = ripple.style.height = `${size}px`;
            ripple.style.left = `${e.clientX - rect.left - size / 2}px`;
            ripple.style.top = `${e.clientY - rect.top - size / 2}px`;
            btn.appendChild(ripple);
            setTimeout(() => ripple.remove(), 580);
        });
    }

    // 5. Subtle 3D Tilt on Desktop Cards
    if (!prefersReduced && window.innerWidth > 991) {
        document.querySelectorAll('.dm-tilt').forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = (e.clientX - rect.left) / rect.width - 0.5;
                const y = (e.clientY - rect.top) / rect.height - 0.5;
                card.style.transform = `perspective(900px) rotateX(${(-y * 4).toFixed(2)}deg) rotateY(${(x * 4).toFixed(2)}deg) translateY(-4px)`;
            });
            card.addEventListener('mouseleave', () => {
                card.style.transform = '';
            });
        });
    }

    // 6. Responsive Sidebar & AI Panel Drawers
    const sidebar = document.getElementById('dmSidebar');
    const aiPanel = document.getElementById('dmAiPanel');
    const backdrop = document.getElementById('dmBackdrop');

    window.dmToggleSidebar = () => {
        if (!sidebar) return;
        const willOpen = !sidebar.classList.contains('open');
        sidebar.classList.toggle('open', willOpen);
        if (aiPanel) aiPanel.classList.remove('open');
        if (backdrop) backdrop.classList.toggle('show', willOpen);
    };

    window.dmToggleAiPanel = () => {
        if (!aiPanel) return;
        const willOpen = !aiPanel.classList.contains('open');
        aiPanel.classList.toggle('open', willOpen);
        if (sidebar) sidebar.classList.remove('open');
        if (backdrop) backdrop.classList.toggle('show', willOpen);
    };

    window.dmCloseDrawers = () => {
        if (sidebar) sidebar.classList.remove('open');
        if (aiPanel) aiPanel.classList.remove('open');
        if (backdrop) backdrop.classList.remove('show');
    };

    // 7. Cmd/Ctrl+K focuses Quick AI Input
    document.addEventListener('keydown', (e) => {
        if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
            const aiInput = document.getElementById('dmRightChatInput');
            if (aiInput) {
                e.preventDefault();
                if (window.innerWidth <= 1280 && aiPanel && !aiPanel.classList.contains('open')) {
                    window.dmToggleAiPanel();
                }
                aiInput.focus();
            }
        }
        if (e.key === 'Escape') window.dmCloseDrawers();
    });

    // 8. Auto-dismiss flash alerts
    document.querySelectorAll('.dm-alert[data-auto-dismiss]').forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.3s ease';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
});
