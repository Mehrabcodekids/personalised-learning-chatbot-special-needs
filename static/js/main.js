// Validate user input and show error if empty
function validateInput(inputId) {
    const input = document.getElementById(inputId);
    if (!input || input.value.trim() === "") {
        alert("Error: Input cannot be empty!");
        return false;
    }
    return true;
}

// Handle form submissions (example for chat input)
document.addEventListener("DOMContentLoaded", function () {
    const chatInput = document.getElementById("chat-input");
    if (chatInput) {
        chatInput.addEventListener("submit", function (e) {
            if (!validateInput("chat-input")) {
                e.preventDefault();
            }
        });
    }
});
