document.addEventListener('DOMContentLoaded', function() {
    const roleButtons = document.querySelectorAll('.role-btn');
    const selectedRoleInput = document.getElementById('selectedRole');
    const loginForm = document.getElementById('loginForm');
    const errorAlert = document.getElementById('errorAlert');
    const demoAccounts = document.querySelectorAll('.demo-account');
    
    // Role selection
    roleButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Remove active class from all buttons
            roleButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            // Set the selected role value
            selectedRoleInput.value = this.getAttribute('data-role');
            
            // Hide error alert if shown
            errorAlert.style.display = 'none';
        });
    });
    
    // Form submission
    loginForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;
        const selectedRole = selectedRoleInput.value;
        
        // Validate role selection
        if (!selectedRole) {
            errorAlert.style.display = 'block';
            return;
        }
        
        // Simulate login process (in a real app, this would be an API call)
        simulateLogin(username, password, selectedRole);
    });
    
    // Demo account filler
    demoAccounts.forEach(account => {
        account.addEventListener('click', function() {
            const username = this.getAttribute('data-username');
            const password = this.getAttribute('data-password');
            const role = this.getAttribute('data-role');
            
            document.getElementById('username').value = username;
            document.getElementById('password').value = password;
            
            // Select the corresponding role button
            roleButtons.forEach(button => {
                if (button.getAttribute('data-role') === role) {
                    button.click();
                }
            });
        });
    });
    
    // Simulate login process
    function simulateLogin(username, password, role) {
        // Show loading state
        const loginBtn = loginForm.querySelector('button[type="submit"]');
        const originalText = loginBtn.innerHTML;
        loginBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i> Signing in...';
        loginBtn.disabled = true;
        
        // Simulate API call delay
        setTimeout(function() {
            // Check credentials (in a real app, this would be server-side validation)
            let isValid = false;
            
            // Demo validation logic
            if (role === 'admin' && username === 'admin' && password === 'admin123') isValid = true;
            if (role === 'teacher' && username === 'teacher' && password === 'teacher123') isValid = true;
            if (role === 'student' && username === 'student' && password === 'student123') isValid = true;
            if (role === 'parent' && username === 'parent' && password === 'parent123') isValid = true;
            
            if (isValid) {
                // Successful login
                errorAlert.style.display = 'none';
                
                // Show success message
                const successAlert = document.createElement('div');
                successAlert.className = 'alert alert-success';
                successAlert.innerHTML = '<i class="fas fa-check-circle me-2"></i> Login successful! Redirecting...';
                loginForm.parentNode.insertBefore(successAlert, loginForm);
                
                // Redirect based on role (simulated)
                setTimeout(function() {
                    alert(`Login successful! Redirecting to ${role} dashboard...`);
                    // In a real application, this would be:
                    // window.location.href = `/dashboard/${role}/`;
                    
                    // For this demo, we'll just show a success message
                    loginBtn.innerHTML = '<i class="fas fa-check me-2"></i> Login Successful';
                }, 1500);
            } else {
                // Failed login
                errorAlert.style.display = 'block';
                document.getElementById('errorMessage').textContent = 'Invalid username or password';
                loginBtn.innerHTML = originalText;
                loginBtn.disabled = false;
            }
        }, 1500);
    }
});