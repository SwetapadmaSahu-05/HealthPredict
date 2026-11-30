
document.addEventListener("DOMContentLoaded", function () {


    /* =====================================================
       MOBILE NAVIGATION
    ===================================================== */

    const menuToggle = document.querySelector(".menu-toggle");
    const navMenu = document.querySelector(".nav-menu");
    const navButtons = document.querySelector(".nav-buttons");


    if (menuToggle && navMenu && navButtons) {

        menuToggle.addEventListener("click", function () {

            navMenu.classList.toggle("show");
            navButtons.classList.toggle("show");


            const icon = menuToggle.querySelector("i");


            if (navMenu.classList.contains("show")) {

                icon.classList.remove("fa-bars");

                icon.classList.add("fa-xmark");

                menuToggle.setAttribute(
                    "aria-label",
                    "Close navigation menu"
                );

            } else {

                icon.classList.remove("fa-xmark");

                icon.classList.add("fa-bars");

                menuToggle.setAttribute(
                    "aria-label",
                    "Open navigation menu"
                );

            }

        });


        /* =================================================
           CLOSE MENU WHEN LINK IS CLICKED
        ================================================= */

        const navLinks =
            document.querySelectorAll(".nav-menu a");


        navLinks.forEach(function (link) {

            link.addEventListener("click", function () {

                navMenu.classList.remove("show");

                navButtons.classList.remove("show");


                const icon =
                    menuToggle.querySelector("i");


                icon.classList.remove("fa-xmark");

                icon.classList.add("fa-bars");


                menuToggle.setAttribute(
                    "aria-label",
                    "Open navigation menu"
                );

            });

        });


        /* =================================================
           CLOSE MENU WHEN CLICKING OUTSIDE
        ================================================= */

        document.addEventListener("click", function (event) {

            const clickedInsideNavbar =
                event.target.closest(".navbar");


            if (!clickedInsideNavbar) {

                navMenu.classList.remove("show");

                navButtons.classList.remove("show");


                const icon =
                    menuToggle.querySelector("i");


                icon.classList.remove("fa-xmark");

                icon.classList.add("fa-bars");

            }

        });

    }



    /* =====================================================
       BACK TO TOP
    ===================================================== */

    const topBtn =
        document.getElementById("topBtn");


    if (topBtn) {

        window.addEventListener("scroll", function () {

            if (window.scrollY > 400) {

                topBtn.classList.add("show");

            } else {

                topBtn.classList.remove("show");

            }

        });


        topBtn.addEventListener("click", function () {

            window.scrollTo({

                top: 0,

                behavior: "smooth"

            });

        });

    }



    /* =====================================================
       CONTACT FORM
    ===================================================== */

    const contactForm =
        document.querySelector(".contact-form");


    if (contactForm) {

        contactForm.addEventListener("submit", function () {

            const submitButton =
                contactForm.querySelector(".submit-btn");


            if (submitButton) {

                submitButton.disabled = true;

                submitButton.innerHTML = `
                    <i class="fa-solid fa-spinner fa-spin"></i>
                    Sending...
                `;

            }

        });

    }



    /* =====================================================
       AUTO HIDE FLASH MESSAGES
    ===================================================== */

    const flashMessages =
        document.querySelectorAll(".flash-message");


    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.opacity = "0";

            message.style.transform = "translateX(20px)";

            message.style.transition =
                "all 0.4s ease";


            setTimeout(function () {

                message.remove();

            }, 400);

        }, 5000);

    });

});
