// =========================================================
// HEALTHPREDICT ADMIN DASHBOARD JAVASCRIPT
// =========================================================


document.addEventListener(
    "DOMContentLoaded",
    function () {


        // =================================================
        // ELEMENTS
        // =================================================

        const sidebar =
            document.getElementById("adminSidebar");

        const menuToggle =
            document.getElementById("menuToggle");

        const sidebarOverlay =
            document.getElementById("sidebarOverlay");

        const profileToggle =
            document.getElementById("profileToggle");

        const profileDropdown =
            document.getElementById("profileDropdown");

        const currentDate =
            document.getElementById("currentDate");

        const logoutButton =
            document.getElementById("logoutButton");


        // =================================================
        // CURRENT DATE
        // =================================================

        if (currentDate) {

            const today = new Date();

            const options = {
                weekday: "short",
                day: "numeric",
                month: "short",
                year: "numeric"
            };

            currentDate.textContent =
                today.toLocaleDateString(
                    "en-IN",
                    options
                );

        }


        // =================================================
        // MOBILE SIDEBAR
        // =================================================

        function openSidebar() {

            if (!sidebar) {
                return;
            }

            sidebar.classList.add("open");

            if (sidebarOverlay) {

                sidebarOverlay.classList.add("show");

            }

        }


        function closeSidebar() {

            if (!sidebar) {
                return;
            }

            sidebar.classList.remove("open");

            if (sidebarOverlay) {

                sidebarOverlay.classList.remove("show");

            }

        }


        if (menuToggle) {

            menuToggle.addEventListener(
                "click",
                function () {

                    if (
                        sidebar.classList.contains("open")
                    ) {

                        closeSidebar();

                    } else {

                        openSidebar();

                    }

                }
            );

        }


        if (sidebarOverlay) {

            sidebarOverlay.addEventListener(
                "click",
                closeSidebar
            );

        }


        // =================================================
        // NAVIGATION
        // =================================================

        const navigationItems =
            document.querySelectorAll(
                ".nav-item"
            );


        navigationItems.forEach(
            function (item) {

                item.addEventListener(
                    "click",
                    function () {

                        navigationItems.forEach(
                            function (nav) {

                                nav.classList.remove(
                                    "active"
                                );

                            }
                        );


                        /*
                         * Dashboard stays active when
                         * clicking the dashboard link.
                         *
                         * Other sections are placeholders
                         * until their Flask routes are added.
                         */

                        if (
                            item.getAttribute("href") ===
                            "#"
                        ) {

                            item.classList.add(
                                "active"
                            );

                        }


                        // Close mobile sidebar

                        closeSidebar();

                    }
                );

            }
        );


        // =================================================
        // PROFILE DROPDOWN
        // =================================================

        if (profileToggle) {

            profileToggle.addEventListener(
                "click",
                function (event) {

                    event.stopPropagation();

                    if (profileDropdown) {

                        profileDropdown.classList.toggle(
                            "show"
                        );

                    }

                }
            );

        }


        // Close dropdown when clicking outside

        document.addEventListener(
            "click",
            function () {

                if (profileDropdown) {

                    profileDropdown.classList.remove(
                        "show"
                    );

                }

            }
        );


        // Prevent dropdown clicks from closing
        // before link navigation

        if (profileDropdown) {

            profileDropdown.addEventListener(
                "click",
                function (event) {

                    event.stopPropagation();

                }
            );

        }


        // =================================================
        // QUICK ACTIONS
        // =================================================

        const quickActions =
            document.querySelectorAll(
                ".quick-action"
            );


        quickActions.forEach(
            function (button) {

                button.addEventListener(
                    "click",
                    function () {

                        const target =
                            button.dataset.target;

                        if (!target) {
                            return;
                        }


                        const section =
                            document.getElementById(
                                target
                            );


                        if (section) {

                            section.scrollIntoView({
                                behavior: "smooth",
                                block: "start"
                            });

                        }

                    }
                );

            }
        );


        // =================================================
        // PERIOD SELECT
        // =================================================

        const periodSelect =
            document.getElementById(
                "periodSelect"
            );


        if (periodSelect) {

            periodSelect.addEventListener(
                "change",
                function () {

                    console.log(
                        "Selected period:",
                        this.value,
                        "days"
                    );

                    /*
                     * Later this will load real
                     * prediction statistics from Flask.
                     */

                }
            );

        }


        // =================================================
        // LOGOUT CONFIRMATION
        // =================================================

        if (logoutButton) {

            logoutButton.addEventListener(
                "click",
                function (event) {

                    const confirmed =
                        confirm(
                            "Are you sure you want to logout?"
                        );


                    if (!confirmed) {

                        event.preventDefault();

                    }

                }
            );

        }


        // =================================================
        // ESC KEY
        // =================================================

        document.addEventListener(
            "keydown",
            function (event) {

                if (event.key === "Escape") {

                    closeSidebar();

                    if (profileDropdown) {

                        profileDropdown.classList.remove(
                            "show"
                        );

                    }

                }

            }
        );


    }
);