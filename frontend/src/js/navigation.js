// Shared Navigation & Active State Handler
document.addEventListener('DOMContentLoaded', function() {
    // Highlight current page in sidebar navigation
    const currentPage = window.location.pathname.split('/').pop() || 'index.html';

    document.querySelectorAll('aside nav a, aside a').forEach(link => {
        const href = link.getAttribute('href');
        if (href === currentPage) {
            // Add active state styling
            link.classList.add('text-primary', 'font-bold', 'bg-secondary-fixed');
            link.classList.remove('text-on-surface-variant');
        }
    });

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href');
            if (targetId !== '#') {
                const target = document.querySelector(targetId);
                if (target) {
                    e.preventDefault();
                    target.scrollIntoView({ behavior: 'smooth' });
                }
            }
        });
    });
});