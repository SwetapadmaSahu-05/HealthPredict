// ==========================================
// VERIFY OTP PAGE
// ==========================================

const otpInputs = document.querySelectorAll(".otp-input");
const countdown = document.getElementById("countdown");
const resendBtn = document.getElementById("resendBtn");

// ==========================================
// OTP INPUT FUNCTIONALITY
// ==========================================

otpInputs.forEach((input, index) => {

    // Only allow numbers

    input.addEventListener("input", function () {

        this.value = this.value.replace(/[^0-9]/g, "");

        // Move to next input

        if (this.value.length === 1 && index < otpInputs.length - 1) {

            otpInputs[index + 1].focus();

        }

    });

    // Backspace navigation

    input.addEventListener("keydown", function (e) {

        if (e.key === "Backspace" && this.value === "" && index > 0) {

            otpInputs[index - 1].focus();

        }

    });

});

// ==========================================
// COUNTDOWN TIMER
// ==========================================

let timeLeft = 30;

resendBtn.style.pointerEvents = "none";
resendBtn.style.opacity = "0.5";

const timer = setInterval(() => {

    timeLeft--;

    countdown.textContent = timeLeft;

    if (timeLeft <= 0) {

        clearInterval(timer);

        countdown.textContent = "0";

        resendBtn.style.pointerEvents = "auto";
        resendBtn.style.opacity = "1";

        resendBtn.innerHTML = "Resend OTP";

    }

}, 1000);

// ==========================================
// FORM VALIDATION
// ==========================================

const form = document.querySelector("form");

form.addEventListener("submit", function (e) {

    let otp = "";

    otpInputs.forEach(input => {

        otp += input.value;

    });

    if (otp.length !== 6) {

        e.preventDefault();

        alert("Please enter the complete 6-digit OTP.");

        return;

    }

    // Loading Button

    const button = document.querySelector("button");

    button.disabled = true;

    button.innerHTML =
        '<i class="fa-solid fa-spinner fa-spin"></i> Verifying...';

});