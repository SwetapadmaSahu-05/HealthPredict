
document.addEventListener("DOMContentLoaded", function () {

    // COPY EMAIL ADDRESS

    const copyButton = document.getElementById("copyEmail");

    if (copyButton) {

        copyButton.addEventListener("click", async function () {

            const email = this.dataset.email;

            try {

                await navigator.clipboard.writeText(email);

                const originalHTML = this.innerHTML;

                this.innerHTML = '<i class="fa-solid fa-check"></i>';

                this.title = "Email copied!";

                setTimeout(() => {
                    this.innerHTML = originalHTML;
                    this.title = "Copy email";
                }, 1800);

            } catch (error) {

                alert("Unable to copy email. Please copy it manually.");

            }

        });

    }

    // PROFILE CARD ANIMATION

    const profileCard = document.querySelector(".profile-card");

    if (profileCard) {

        profileCard.style.opacity = "0";

        profileCard.style.transform = "translateY(15px)";

        requestAnimationFrame(() => {

            profileCard.style.transition = "all 0.5s ease";

            profileCard.style.opacity = "1";

            profileCard.style.transform = "translateY(0)";

        });

    }

});
