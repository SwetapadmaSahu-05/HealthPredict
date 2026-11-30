// ==========================================
// Prediction History Page JavaScript
// ==========================================


// ==========================================
// Elements
// ==========================================

const searchInput = document.getElementById("searchHistory");

const riskFilter = document.getElementById("riskFilter");

const sortHistory = document.getElementById("sortHistory");

const historyTable = document.querySelector(".history-table table");


// ==========================================
// Search Functionality
// ==========================================

if (searchInput && historyTable) {

    searchInput.addEventListener("keyup", function () {

        const value = this.value.toLowerCase();

        const rows = historyTable.querySelectorAll("tbody tr");

        rows.forEach((row) => {

            const text = row.innerText.toLowerCase();

            if (text.includes(value)) {

                row.style.display = "";

            }

            else {

                row.style.display = "none";

            }

        });

    });

}


// ==========================================
// Filter By Risk Level
// ==========================================

if (riskFilter && historyTable) {

    riskFilter.addEventListener("change", function () {

        const selectedRisk = this.value.toLowerCase();

        const rows = historyTable.querySelectorAll("tbody tr");

        rows.forEach((row) => {

            if (selectedRisk === "") {

                row.style.display = "";

                return;

            }

            const badge = row.querySelector(".risk-badge");

            if (!badge) return;

            if (badge.innerText.toLowerCase() === selectedRisk) {

                row.style.display = "";

            }

            else {

                row.style.display = "none";

            }

        });

    });

}


// ==========================================
// Sort Table
// ==========================================

if (sortHistory && historyTable) {

    sortHistory.addEventListener("change", function () {

        console.log("Selected Sort:", this.value);

        // Sorting will be handled from Flask / MySQL later.

    });

}


// ==========================================
// View Report Button Animation
// ==========================================

const viewButtons = document.querySelectorAll(".view-btn");

viewButtons.forEach((button) => {

    button.addEventListener("mouseenter", function () {

        this.style.transform = "translateY(-2px)";

    });

    button.addEventListener("mouseleave", function () {

        this.style.transform = "translateY(0px)";

    });

});


// ==========================================
// Empty State Button Animation
// ==========================================

const startPredictionBtn = document.querySelector(".empty-history .btn");

if (startPredictionBtn) {

    startPredictionBtn.addEventListener("mousedown", function () {

        this.style.transform = "scale(0.96)";

    });

    startPredictionBtn.addEventListener("mouseup", function () {

        this.style.transform = "scale(1)";

    });

}


// ==========================================
// Fade In Animation
// ==========================================

window.addEventListener("load", function () {

    const historySection = document.querySelector(".history-section");

    if (historySection) {

        historySection.style.opacity = "0";

        historySection.style.transform = "translateY(30px)";

        setTimeout(() => {

            historySection.style.transition = ".6s ease";

            historySection.style.opacity = "1";

            historySection.style.transform = "translateY(0px)";

        }, 100);

    }

});


// ==========================================
// Console
// ==========================================

console.log("History Page Loaded Successfully.");