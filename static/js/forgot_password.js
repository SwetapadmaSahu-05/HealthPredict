// ===============================
// Forgot Password Validation
// ===============================

const form = document.querySelector("form");

const emailInput = document.querySelector("input[name='email']");

const submitButton = document.querySelector("button");

form.addEventListener("submit", function (e) {

    const email = emailInput.value.trim();

    // Email Validation

    const emailPattern =
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailPattern.test(email)) {

        e.preventDefault();

        alert("Please enter a valid email address.");

        emailInput.focus();

        return;

    }

    // Loading Effect

    submitButton.disabled = true;

    submitButton.innerHTML =
        '<i class="fa-solid fa-spinner fa-spin"></i> Sending OTP...';

});