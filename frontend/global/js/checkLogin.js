async function checkLogin() {
    const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: 'Login' // TODO: Implement ts shi
    });
    const result = await response.json();
    console.log(result);
}
checkLogin();