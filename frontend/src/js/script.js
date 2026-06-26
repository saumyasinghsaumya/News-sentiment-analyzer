
function handleRegister(event) {
    event.preventDefault();
    const fullName = document.getElementById('full-name').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirm-password').value;

    if (fullName && email && password && confirmPassword) {
        if (password === confirmPassword) {
            window.location.href = 'dashboard.html';
        } else {
            alert('Passwords do not match.');
        }
    } else {
        alert('Please fill in all fields.');
    }
}


function handleLogin(event) {
    event.preventDefault();
    // Simple validation - check if fields have values
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;

    if (email && password) {
        window.location.href = 'dashboard.html';
    } else {
        alert('Please fill in both email and password.');
    }
}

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