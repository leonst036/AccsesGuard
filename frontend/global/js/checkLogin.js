async function checkLogin() {
    try {
        const response = await fetch('/api/auth/me');
        if (response.status === 401) {
            window.location.replace('/login');
        } else if (!response.ok) {
            throw new Error('Unable to verify login');
        }
    } catch (error) {
        console.error(error);
    }
}
checkLogin();
