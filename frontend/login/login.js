async function login() {
    const form = document.getElementById("login-form");
    const submitButton = document.getElementById("submit");

    const handleLogin = async (event) => {
        event.preventDefault();

        const email = document.getElementById("Email-input").value;
        const password = document.getElementById("Password-input").value;

        submitButton.disabled = true;

        try {
            const response = await fetch("/api/auth/login", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ email, password }),
            });
            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Login failed");
            }
            if (!result.token) {
                throw new Error("Login failed: no authentication token returned");
            }

            localStorage.setItem("token", result.token);
            window.location.assign("/");
        } catch (error) {
            alert(error.message);
        } finally {
            submitButton.disabled = false;
        }
    };

    if (form) {
        form.addEventListener("submit", handleLogin);
    } else {
        submitButton.addEventListener("click", handleLogin);
    }
}

login();