// ==========================================
// RESET PASSWORD PAGE
// ==========================================

// Inputs

const newPassword = document.getElementById("newPassword");
const confirmPassword = document.getElementById("confirmPassword");

// Strength Bar

const strengthFill = document.getElementById("strengthFill");
const strengthText = document.getElementById("strengthText");

// Password Rules

const rule1 = document.getElementById("rule1");
const rule2 = document.getElementById("rule2");
const rule3 = document.getElementById("rule3");
const rule4 = document.getElementById("rule4");
const rule5 = document.getElementById("rule5");

// Match Message

const matchMessage = document.getElementById("matchMessage");

// ==========================================
// SHOW / HIDE PASSWORD
// ==========================================

function togglePassword(id, element){

    const input = document.getElementById(id);

    const icon = element.querySelector("i");

    if(input.type === "password"){

        input.type = "text";

        icon.classList.remove("fa-eye");

        icon.classList.add("fa-eye-slash");

    }

    else{

        input.type = "password";

        icon.classList.remove("fa-eye-slash");

        icon.classList.add("fa-eye");

    }

}

// ==========================================
// PASSWORD STRENGTH
// ==========================================

newPassword.addEventListener("input", checkPassword);

function checkPassword(){

    const password = newPassword.value;

    let strength = 0;

    // Rule 1

    if(password.length >= 8){

        strength++;

        rule1.innerHTML =
        '<i class="fa-solid fa-circle-check"></i> At least 8 characters';

        rule1.style.color = "green";

    }

    else{

        rule1.innerHTML =
        '<i class="fa-solid fa-circle"></i> At least 8 characters';

        rule1.style.color = "#666";

    }

    // Rule 2

    if(/[A-Z]/.test(password)){

        strength++;

        rule2.innerHTML =
        '<i class="fa-solid fa-circle-check"></i> One uppercase letter';

        rule2.style.color = "green";

    }

    else{

        rule2.innerHTML =
        '<i class="fa-solid fa-circle"></i> One uppercase letter';

        rule2.style.color = "#666";

    }

    // Rule 3

    if(/[a-z]/.test(password)){

        strength++;

        rule3.innerHTML =
        '<i class="fa-solid fa-circle-check"></i> One lowercase letter';

        rule3.style.color = "green";

    }

    else{

        rule3.innerHTML =
        '<i class="fa-solid fa-circle"></i> One lowercase letter';

        rule3.style.color = "#666";

    }

    // Rule 4

    if(/[0-9]/.test(password)){

        strength++;

        rule4.innerHTML =
        '<i class="fa-solid fa-circle-check"></i> One number';

        rule4.style.color = "green";

    }

    else{

        rule4.innerHTML =
        '<i class="fa-solid fa-circle"></i> One number';

        rule4.style.color = "#666";

    }

    // Rule 5

    if(/[!@#$%^&*(),.?":{}|<>]/.test(password)){

        strength++;

        rule5.innerHTML =
        '<i class="fa-solid fa-circle-check"></i> One special character';

        rule5.style.color = "green";

    }

    else{

        rule5.innerHTML =
        '<i class="fa-solid fa-circle"></i> One special character';

        rule5.style.color = "#666";

    }

    // ==================================
    // Strength Meter
    // ==================================

    switch(strength){

        case 0:
        case 1:

            strengthFill.style.width = "20%";
            strengthFill.style.background = "#dc3545";
            strengthText.innerHTML = "Weak Password";
            break;

        case 2:
        case 3:

            strengthFill.style.width = "60%";
            strengthFill.style.background = "#ffc107";
            strengthText.innerHTML = "Medium Password";
            break;

        case 4:

            strengthFill.style.width = "80%";
            strengthFill.style.background = "#17a2b8";
            strengthText.innerHTML = "Good Password";
            break;

        case 5:

            strengthFill.style.width = "100%";
            strengthFill.style.background = "#28a745";
            strengthText.innerHTML = "Strong Password";
            break;

    }

    checkMatch();

}

// ==========================================
// PASSWORD MATCH
// ==========================================

confirmPassword.addEventListener("input", checkMatch);

function checkMatch(){

    if(confirmPassword.value === ""){

        matchMessage.innerHTML = "";

        return;

    }

    if(newPassword.value === confirmPassword.value){

        matchMessage.innerHTML =
        "✔ Passwords Match";

        matchMessage.style.color = "green";

    }

    else{

        matchMessage.innerHTML =
        "✖ Passwords Do Not Match";

        matchMessage.style.color = "red";

    }

}

// ==========================================
// FORM VALIDATION
// ==========================================

const form = document.querySelector("form");

form.addEventListener("submit", function(e){

    if(newPassword.value !== confirmPassword.value){

        e.preventDefault();

        alert("Passwords do not match.");

        return;

    }

    if(newPassword.value.length < 8){

        e.preventDefault();

        alert("Password must be at least 8 characters.");

        return;

    }

    // Loading Button

    const button = document.querySelector("button");

    button.disabled = true;

    button.innerHTML =
    '<i class="fa-solid fa-spinner fa-spin"></i> Resetting Password...';

});