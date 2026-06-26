// Simple micro-interaction for input fields
document.querySelectorAll('input').forEach(input => {
    input.addEventListener('focus', () => {
        const label = input.parentElement.querySelector('label');
        if (label) label.classList.add('text-primary');
    });
    input.addEventListener('blur', () => {
        const label = input.parentElement.querySelector('label');
        if (label) label.classList.remove('text-primary');
    });
});