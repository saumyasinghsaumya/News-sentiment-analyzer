// Update current date
        const dateEl = document.getElementById('current-date');
        const now = new Date();
        const options = { month: 'long', day: 'numeric', year: 'numeric' };
        dateEl.innerText = `${now.toLocaleDateString('en-US', options)} • Global Markets remain cautiously optimistic.`;

        // Handle active navigation state autonomously
        document.querySelectorAll('nav a').forEach(link => {
            link.addEventListener('click', (e) => {
                // If not actual nav logic, just for demo
                document.querySelectorAll('nav a').forEach(l => {
                    l.classList.remove('text-primary', 'font-bold', 'bg-secondary-fixed');
                    l.classList.add('text-on-surface-variant');
                });
                link.classList.remove('text-on-surface-variant');
                link.classList.add('text-primary', 'font-bold', 'bg-secondary-fixed');
            });
        });