(function () {
    'use strict';

    const root = document.documentElement;
    const toast = document.getElementById('toast');
    let toastTimer = null;

    function showToast(message) {
        if (!toast) return;
        toast.textContent = message;
        toast.classList.add('is-visible');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(() => {
            toast.classList.remove('is-visible');
        }, 2800);
    }

    // Theme toggle with persistence
    const themeToggle = document.getElementById('theme-toggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const isDark = root.getAttribute('data-theme') === 'dark';
            const nextTheme = isDark ? 'light' : 'dark';
            if (nextTheme === 'dark') {
                root.setAttribute('data-theme', 'dark');
            } else {
                root.removeAttribute('data-theme');
            }
            try {
                localStorage.setItem('abhi-theme', nextTheme);
            } catch (e) {}
            showToast(nextTheme === 'dark' ? 'Dark mode enabled' : 'Light mode enabled');
        });
    }

    // Mobile menu drawer
    const mobileBtn = document.getElementById('mobile-menu-btn');
    const mainNav = document.getElementById('main-nav');
    if (mobileBtn && mainNav) {
        mobileBtn.addEventListener('click', () => {
            const isOpen = mainNav.classList.toggle('is-open');
            mobileBtn.classList.toggle('is-open', isOpen);
            mobileBtn.setAttribute('aria-expanded', String(isOpen));
        });
    }

    // Sticky header shadow + back-to-top + reading progress
    const header = document.getElementById('site-header');
    const backToTop = document.getElementById('back-to-top');
    const progressBar = document.getElementById('reading-progress');
    const articleBody = document.getElementById('article-body');

    function handleScroll() {
        const scrollY = window.scrollY || window.pageYOffset;

        if (header) {
            header.classList.toggle('is-scrolled', scrollY > 8);
        }
        if (backToTop) {
            backToTop.classList.toggle('is-visible', scrollY > 360);
        }
        if (progressBar && articleBody) {
            const rect = articleBody.getBoundingClientRect();
            const total = Math.max(1, articleBody.offsetHeight - window.innerHeight * 0.45);
            const passed = Math.min(Math.max(-rect.top + window.innerHeight * 0.25, 0), total);
            const percent = Math.min(100, Math.max(0, (passed / total) * 100));
            progressBar.style.width = `${percent.toFixed(1)}%`;
        }
    }

    window.addEventListener('scroll', handleScroll, { passive: true });
    handleScroll();

    if (backToTop) {
        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // Breaking news ticker pause/play
    const tickerToggle = document.getElementById('ticker-toggle');
    const tickerViewport = document.getElementById('ticker-viewport');
    if (tickerToggle && tickerViewport) {
        tickerToggle.addEventListener('click', () => {
            const paused = tickerViewport.classList.toggle('is-paused');
            tickerToggle.textContent = paused ? 'Resume' : 'Pause';
            tickerToggle.setAttribute(
                'aria-label',
                paused ? 'Resume breaking news ticker' : 'Pause breaking news ticker'
            );
        });
    }

    // Dismissible flash messages
    document.querySelectorAll('.alert__close').forEach((btn) => {
        btn.addEventListener('click', () => {
            const alert = btn.closest('.alert');
            if (alert) alert.remove();
        });
    });

    // Copy link share button
    document.querySelectorAll('.js-copy-link').forEach((btn) => {
        btn.addEventListener('click', async () => {
            const url = btn.getAttribute('data-url') || window.location.href;
            try {
                if (navigator.clipboard && navigator.clipboard.writeText) {
                    await navigator.clipboard.writeText(url);
                } else {
                    const input = document.createElement('input');
                    input.value = url;
                    document.body.appendChild(input);
                    input.select();
                    document.execCommand('copy');
                    document.body.removeChild(input);
                }
                const original = btn.textContent;
                btn.textContent = 'Copied!';
                showToast('Article link copied to clipboard');
                setTimeout(() => {
                    btn.textContent = original;
                }, 1800);
            } catch (e) {
                showToast('Could not copy link automatically');
            }
        });
    });

    // Progressive-enhancement AJAX newsletter signup
    document.querySelectorAll('.js-newsletter-form').forEach((form) => {
        form.addEventListener('submit', async (event) => {
            if (!window.fetch || !window.FormData) return;
            event.preventDefault();

            const feedback = form.querySelector('.form-feedback');
            const submitBtn = form.querySelector('button[type="submit"]');
            const originalText = submitBtn ? submitBtn.textContent : '';

            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.textContent = 'Joining...';
            }
            if (feedback) {
                feedback.textContent = '';
                feedback.className = 'form-feedback';
            }

            try {
                const response = await fetch(form.action, {
                    method: 'POST',
                    body: new FormData(form),
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                    },
                });
                const data = await response.json();
                if (feedback) {
                    feedback.textContent = data.message || 'Done.';
                    feedback.classList.add(data.ok ? 'is-success' : 'is-error');
                }
                if (data.ok) {
                    form.reset();
                    showToast(data.message || 'Subscribed!');
                }
            } catch (e) {
                if (feedback) {
                    feedback.textContent = 'Unable to connect right now. Please try again.';
                    feedback.classList.add('is-error');
                }
            } finally {
                if (submitBtn) {
                    submitBtn.disabled = false;
                    submitBtn.textContent = originalText;
                }
            }
        });
    });
})();
