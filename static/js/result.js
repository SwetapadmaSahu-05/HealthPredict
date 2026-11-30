document.addEventListener("DOMContentLoaded", function () {

    // =====================================================
    // RESULT PAGE LOADED
    // =====================================================

    const confidenceCircle =
        document.querySelector(
            ".confidence-circle"
        );


    // =====================================================
    // SIMPLE CONFIDENCE ANIMATION
    // =====================================================

    if (confidenceCircle) {

        confidenceCircle.style.opacity = "0";


        setTimeout(function () {

            confidenceCircle.style.transition =
                "opacity 0.6s ease";

            confidenceCircle.style.opacity = "1";

        }, 150);

    }


    // =====================================================
    // DOWNLOAD BUTTON
    // =====================================================

    const downloadButtons =
        document.querySelectorAll(
            'a[href="/download-report"]'
        );


    downloadButtons.forEach(function (button) {

        button.addEventListener(
            "click",
            function () {

                const originalText =
                    button.innerHTML;


                button.innerHTML =
                    '<i class="fa-solid fa-spinner fa-spin"></i> Preparing Report...';


                setTimeout(function () {

                    button.innerHTML =
                        originalText;

                }, 1500);

            }
        );

    });

});
document.addEventListener("DOMContentLoaded", function () {
    const confidenceFill = document.querySelector(".confidence-fill");

    if (confidenceFill) {
        const confidence = parseFloat(
            confidenceFill.getAttribute("data-confidence")
        ) || 0;

        const safeConfidence = Math.max(0, Math.min(100, confidence));

        confidenceFill.style.width = safeConfidence + "%";
    }
});