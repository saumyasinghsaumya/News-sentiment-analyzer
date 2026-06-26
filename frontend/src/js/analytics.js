// Simple Micro-interaction for hover states
        document.querySelectorAll('.glass-card').forEach(card => {
            card.addEventListener('mouseenter', () => {
                card.classList.add('scale-[1.005]');
            });
            card.addEventListener('mouseleave', () => {
                card.classList.remove('scale-[1.005]');
            });
        });