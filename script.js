document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");
    form.addEventListener("submit", function () {
        const button = form.querySelector("input[type='submit']");
        button.value = "Classifying...";
        button.disabled = true;
    });

    // Fade in result if it exists
    const result = document.getElementById("result");
    if (result) {
        result.style.opacity = 1;
    }
});

function showSpinner() {
    document.getElementById("spinner").style.display = "block";
}

function insertSample() {
    document.querySelector("textarea").value = "NASA scientists have discovered signs of ancient microbial life on Mars, sparking excitement in the global science community...";
}
