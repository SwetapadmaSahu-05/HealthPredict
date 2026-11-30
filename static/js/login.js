// ===========================
// PASSWORD SHOW/HIDE
// ===========================

const passwordInput = document.querySelector('input[type="password"]');

if (passwordInput) {

    const toggle = document.createElement("span");

    toggle.innerHTML = '<i class="fa-solid fa-eye"></i>';

    toggle.classList.add("toggle-password");

    passwordInput.parentElement.appendChild(toggle);

    toggle.addEventListener("click", () => {

        if (passwordInput.type === "password") {

            passwordInput.type = "text";

            toggle.innerHTML = '<i class="fa-solid fa-eye-slash"></i>';

        } else {

            passwordInput.type = "password";

            toggle.innerHTML = '<i class="fa-solid fa-eye"></i>';

        }

    });

}