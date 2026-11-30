// =============================
// HOME PAGE JAVASCRIPT
// =============================

// Sticky Navbar
window.addEventListener("scroll", () => {
    const header = document.querySelector(".header");

    if (window.scrollY > 50) {
        header.classList.add("sticky");
    } else {
        header.classList.remove("sticky");
    }
});

// =============================
// Mobile Menu
// =============================

const menuToggle = document.querySelector(".menu-toggle");
const navMenu = document.querySelector(".nav-menu");

menuToggle.addEventListener("click", () => {
    navMenu.classList.toggle("show-menu");
});

// =============================
// Counter Animation
// =============================

const counters = document.querySelectorAll(".stat-box h2");

const runCounter = () => {
    counters.forEach(counter => {

        const target = counter.innerText;

        if (!target.includes("+") && !target.includes("%"))
            return;

        let number = parseInt(target);

        let count = 0;

        let speed = number / 80;

        const update = () => {

            count += speed;

            if (count < number) {

                if (target.includes("%"))
                    counter.innerText = Math.ceil(count) + "%";

                else
                    counter.innerText = Math.ceil(count) + "+";

                requestAnimationFrame(update);

            } else {

                counter.innerText = target;

            }

        };

        update();

    });
};

// Run when page loads
window.addEventListener("load", runCounter);

// =============================
// Scroll Reveal
// =============================

const revealElements = document.querySelectorAll(".feature-card");

const revealOnScroll = () => {

    revealElements.forEach((card) => {

        const windowHeight = window.innerHeight;

        const top = card.getBoundingClientRect().top;

        if (top < windowHeight - 100) {

            card.classList.add("show");

        }

    });

};

window.addEventListener("scroll", revealOnScroll);
window.addEventListener("load", revealOnScroll);
/* ===========================
    COUNTER ANIMATION
=========================== */

const counters = document.querySelectorAll(".counter");

const startCounter = () => {

    counters.forEach(counter => {

        const target = +counter.getAttribute("data-target");

        let count = 0;

        const increment = target / 150;

        const updateCounter = () => {

            if(count < target){

                count += increment;

                counter.innerText = Math.ceil(count);

                requestAnimationFrame(updateCounter);

            }

            else{

                counter.innerText = target;

            }

        }

        updateCounter();

    });

}

window.addEventListener("load", startCounter);
// =============================
// BACK TO TOP BUTTON
// =============================

const topBtn = document.getElementById("topBtn");

window.addEventListener("scroll", () => {

    if(window.scrollY > 300){

        topBtn.style.display = "block";

    }else{

        topBtn.style.display = "none";

    }

});

topBtn.addEventListener("click", () => {

    window.scrollTo({

        top:0,

        behavior:"smooth"

    });

});