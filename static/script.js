document.addEventListener("DOMContentLoaded", function () {

    // Automatically hide flash messages
    const flashMessages = document.querySelectorAll(".flash-message");

    flashMessages.forEach(function (message) {
        setTimeout(function () {
            message.style.opacity = "0";
            message.style.transition = "opacity 0.5s ease";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 4000);
    });


    // Display selected symptom count
    const symptomCheckboxes = document.querySelectorAll(
        'input[name="symptoms"]'
    );

    const symptomCounter = document.getElementById("symptom-counter");

    function updateSymptomCount() {
        const selectedCount = document.querySelectorAll(
            'input[name="symptoms"]:checked'
        ).length;

        if (symptomCounter) {
            symptomCounter.textContent =
                selectedCount + " symptom(s) selected";
        }
    }

    symptomCheckboxes.forEach(function (checkbox) {
        checkbox.addEventListener("change", updateSymptomCount);
    });

    updateSymptomCount();


    // Character counter for health assistant
    const assistantInput = document.getElementById("question");
    const characterCounter = document.getElementById("character-counter");

    if (assistantInput && characterCounter) {

        function updateCharacterCount() {
            characterCounter.textContent =
                assistantInput.value.length + "/1000 characters";
        }

        assistantInput.addEventListener("input", updateCharacterCount);

        updateCharacterCount();
    }


    // Prevent accidental empty form submission
    const assistantForm = document.querySelector(".assistant-form");

    if (assistantForm && assistantInput) {
        assistantForm.addEventListener("submit", function (event) {

            if (assistantInput.value.trim() === "") {
                event.preventDefault();
                alert("Please enter a question first.");
                assistantInput.focus();
            }

        });
    }

});
