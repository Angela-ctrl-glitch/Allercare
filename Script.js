// ---------- LOGIN FUNCTION ----------
function login() {
    fetch("http://127.0.0.1:5000/login", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            email: document.getElementById("email").value,
            password: document.getElementById("password").value
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.message === "Login successful") {
            // Redirect to dashboard
            window.location.href = "index.html";
        } else {
            alert(data.error || "Login failed");
        }
    })
    .catch(error => {
        console.error("Network or Parsing Error:", error);
        alert("An error occurred during communication with the server.");
    });
}


// ---------- REGISTER FUNCTION ----------
function register() {
    fetch("http://127.0.0.1:5000/register", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            email: document.getElementById("regEmail").value,
            password: document.getElementById("regPassword").value
        })
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message || data.error);

        if (data.message === "Registration successful") {
            window.location.href = "login.html";
        }
    })
    .catch(error => {
        console.error("Error:", error);
        alert("Registration failed due to server error.");
    });
}
