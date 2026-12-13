async function checkLogin() {
    const token = localStorage.getItem('token');
    if (!token) {
        window.location.replace('/login');
        return;
    }

    try {
        const response = await fetch('/api/auth/me', {
            headers: { 'Authorization': `Bearer ${token}` },
        });
        if (response.status === 401) {
            localStorage.removeItem('token');
            window.location.replace('/login');
        } else if (!response.ok) {
            throw new Error('Unable to verify login');
        }
    } catch (error) {
        console.error(error);
    }
}
checkLogin();
