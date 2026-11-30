// ===========================
// REGISTER FORM VALIDATION
// ===========================

const form = document.querySelector("form");

const password = document.getElementById("password");
const confirmPassword = document.getElementById("confirmPassword");

const email = document.querySelector('input[type="email"]');
const phone = document.querySelector('input[type="tel"]');


// ===========================
// CREATE SHOW PASSWORD ICONS
// ===========================

function createToggle(input){

    const toggle = document.createElement("span");

    toggle.innerHTML = '<i class="fa-solid fa-eye"></i>';

    toggle.classList.add("toggle-password");

    input.parentElement.appendChild(toggle);

    toggle.addEventListener("click",()=>{

        if(input.type==="password"){

            input.type="text";

            toggle.innerHTML='<i class="fa-solid fa-eye-slash"></i>';

        }

        else{

            input.type="password";

            toggle.innerHTML='<i class="fa-solid fa-eye"></i>';

        }

    });

}

createToggle(password);
createToggle(confirmPassword);


// ===========================
// PASSWORD STRENGTH
// ===========================

const strength = document.createElement("small");

strength.classList.add("strength-text");

password.parentElement.after(strength);

password.addEventListener("keyup",()=>{

    const value=password.value;

    if(value.length<6){

        strength.innerHTML="Weak Password";

        strength.style.color="red";

    }

    else if(value.length<10){

        strength.innerHTML="Medium Password";

        strength.style.color="orange";

    }

    else{

        strength.innerHTML="Strong Password";

        strength.style.color="green";

    }

});


// ===========================
// FORM VALIDATION
// ===========================

form.addEventListener("submit",(e)=>{

    // EMAIL VALIDATION

    const emailPattern=/^[^ ]+@[^ ]+\.[a-z]{2,3}$/;

    if(!email.value.match(emailPattern)){

        alert("Please enter a valid email address.");

        e.preventDefault();

        return;

    }

    // PHONE VALIDATION

    const phonePattern=/^[6-9]\d{9}$/;

    if(!phone.value.match(phonePattern)){

        alert("Please enter a valid 10-digit phone number.");

        e.preventDefault();

        return;

    }

    // PASSWORD MATCH

    if(password.value!==confirmPassword.value){

        alert("Passwords do not match.");

        e.preventDefault();

        return;

    }

    // PASSWORD LENGTH

    if(password.value.length<6){

        alert("Password must contain at least 6 characters.");

        e.preventDefault();

        return;

    }

});
// ===========================
// TERMS & CONDITIONS MODAL
// ===========================

const modal = document.getElementById("termsModal");

const openBtn = document.getElementById("openTerms");

const closeBtn = document.querySelector(".close");

openBtn.addEventListener("click", function(e){

    e.preventDefault();

    modal.style.display = "flex";

});

closeBtn.addEventListener("click", function(){

    modal.style.display = "none";

});

window.addEventListener("click", function(e){

    if(e.target === modal){

        modal.style.display = "none";

    }

});