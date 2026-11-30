document.addEventListener("DOMContentLoaded", function () {

    const searchInput =
        document.getElementById("searchSymptom");

    const symptomList =
        document.getElementById("symptomList");

    const selectedSymptoms =
        document.getElementById("selectedSymptoms");

    const predictionForm =
        document.getElementById("predictionForm");

    const predictBtn =
        document.getElementById("predictBtn");


    // =====================================================
    // UPDATE SELECTED SYMPTOMS
    // =====================================================

    function updateSelectedSymptoms() {

        selectedSymptoms.innerHTML = "";

        const checkedSymptoms =
            symptomList.querySelectorAll(
                'input[type="checkbox"]:checked'
            );


        if (checkedSymptoms.length === 0) {

            selectedSymptoms.innerHTML =
                '<span class="no-symptoms">No symptoms selected</span>';

            return;
        }


        checkedSymptoms.forEach(function (checkbox) {

            const symptomName =
                checkbox.value
                .replaceAll("_", " ")
                .replace(/\b\w/g, function (letter) {
                    return letter.toUpperCase();
                });


            const symptomTag =
                document.createElement("span");


            symptomTag.className =
                "selected-symptom";


            symptomTag.textContent =
                symptomName;


            selectedSymptoms.appendChild(
                symptomTag
            );

        });

    }


    // =====================================================
    // CHECKBOX CHANGE
    // =====================================================

    const checkboxes =
        symptomList.querySelectorAll(
            'input[type="checkbox"]'
        );


    checkboxes.forEach(function (checkbox) {

        checkbox.addEventListener(
            "change",
            updateSelectedSymptoms
        );

    });


    // =====================================================
    // SEARCH SYMPTOMS
    // =====================================================

    if (searchInput) {

        searchInput.addEventListener(
            "input",
            function () {

                const searchText =
                    searchInput.value
                    .toLowerCase()
                    .trim();


                const labels =
                    symptomList.querySelectorAll(
                        "label"
                    );


                labels.forEach(function (label) {

                    const text =
                        label.textContent
                        .toLowerCase();


                    if (
                        text.includes(searchText)
                    ) {

                        label.style.display =
                            "flex";

                    } else {

                        label.style.display =
                            "none";

                    }

                });

            }
        );

    }


    // =====================================================
    // FORM SUBMISSION
    // =====================================================

    if (predictionForm) {

        predictionForm.addEventListener(
            "submit",
            function (event) {

                const checkedSymptoms =
                    symptomList.querySelectorAll(
                        'input[type="checkbox"]:checked'
                    );


                if (
                    checkedSymptoms.length === 0
                ) {

                    event.preventDefault();

                    alert(
                        "Please select at least one symptom before predicting."
                    );

                    return;
                }


                // Prevent double clicking
                if (predictBtn) {

                    predictBtn.disabled = true;

                    predictBtn.innerHTML =
                        '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';

                }

            }
        );

    }


    // =====================================================
    // INITIAL DISPLAY
    // =====================================================

    updateSelectedSymptoms();

});