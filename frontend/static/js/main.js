// DocMind AI - Premium Editorial Micro-Interactions & Spring Motion Engine

document.addEventListener('DOMContentLoaded', () => {
    console.log("DocMind AI Modern Academic Motion Engine Active.");

    // 1. Adaptive Rem Grid Scaler (Scales up above 1920px, responsive below 1920px)
    function handleAdaptiveScaling() {
        const FONT_BASE = 16;
        const BASE_W = 1920;
        const COEF = 0.6666;
        const width = window.innerWidth;
        const html = document.documentElement;

        if (width > BASE_W) {
            const reduction = ((BASE_W - width) / BASE_W) * 100 * COEF;
            const size = FONT_BASE - (FONT_BASE * reduction) / 100;
            html.style.fontSize = size + "px";
        } else {
            html.style.removeProperty("font-size");
        }
    }
    handleAdaptiveScaling();
    window.addEventListener('resize', handleAdaptiveScaling);

    // 2. In-View IntersectionObserver Reveal Engine (Clip-Mask & Fade-Rise)
    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-revealed');
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.12,
        rootMargin: "0px 0px -40px 0px"
    });

    document.querySelectorAll('.inview-rise, .clip-reveal, .animate-fade-in-up, .glass-card-base, .kinto-glass-card').forEach(el => {
        revealObserver.observe(el);
    });

    // 3. Hover Micro-Interaction Spring Effects for Cards and Action Buttons
    document.querySelectorAll('.hover-spring, .btn-primary, .kinto-portal-card').forEach(el => {
        el.addEventListener('mouseenter', () => {
            el.style.transform = 'translateY(-4px) scale(1.01)';
            el.style.transition = 'transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
        });
        el.addEventListener('mouseleave', () => {
            el.style.transform = 'translateY(0) scale(1)';
        });
    });

    // 4. Smooth Anchor Link Scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId && targetId !== '#') {
                const targetElement = document.querySelector(targetId);
                if (targetElement) {
                    e.preventDefault();
                    targetElement.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            }
        });
    });
});
    cursorGlow.className = 'cursor-particle-glow';
    cursorGlow.style.cssText = `
        position: fixed;
        width: 300px;
        height: 300px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(56, 189, 248, 0.15) 0%, rgba(192, 132, 252, 0.08) 50%, transparent 70%);
        pointer-events: none;
        z-index: 9999;
        transform: translate(-50%, -50%);
        transition: transform 0.15s ease-out, opacity 0.3s ease;
        opacity: 0;
    `;
    document.body.appendChild(cursorGlow);

    document.addEventListener('mousemove', (e) => {
        cursorGlow.style.left = `${e.clientX}px`;
        cursorGlow.style.top = `${e.clientY}px`;
        cursorGlow.style.opacity = '1';
    });

    document.addEventListener('mouseleave', () => {
        cursorGlow.style.opacity = '0';
    });

    // 3. 3D Card Tilt Effect on Hover
    document.querySelectorAll('.glass-card-base, .preview-mockup-card').forEach(card => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            const rotateX = ((y - centerY) / centerY) * -6;
            const rotateY = ((x - centerX) / centerX) * 6;

            card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-6px)`;
        });

        card.addEventListener('mouseleave', () => {
            card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) translateY(0px)';
        });
    });
});
