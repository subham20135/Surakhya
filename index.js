// Make sure JS is loaded
console.log("index.js loaded");

// Get the Get Started button
const getStartedBtn = document.querySelector(".btn-signin-main");

if (getStartedBtn) {
    getStartedBtn.addEventListener("click", (e) => {
        // Stop default anchor behavior
        e.preventDefault();

        // Optional: small fade-out animation
        document.body.style.transition = "opacity 0.3s ease";
        document.body.style.opacity = "0";

        // Redirect after animation
        setTimeout(() => {
            window.location.href = "get_start/start.html";
        }, 300);
    });
}
