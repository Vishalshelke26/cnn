const imageInput = document.getElementById("imageInput");
const previewImg = document.getElementById("previewImg");
const resultDiv = document.getElementById("result");

imageInput.addEventListener("change", () => {
    const file = imageInput.files[0];
    if (file) {
        previewImg.src = URL.createObjectURL(file);
        previewImg.style.display = "block";
        resultDiv.innerHTML = "";
    }
});

function predict() {
    const file = imageInput.files[0];

    if (!file) {
        alert("Please select an image first!");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    resultDiv.innerHTML = "⏳ Predicting...";

    fetch("/predict", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        resultDiv.innerHTML = `
            <div>${data.prediction}</div>
            <div>Confidence: ${data.confidence}%</div>
        `;
    })
    .catch(err => {
        resultDiv.innerHTML = "❌ Error during prediction";
        console.error(err);
    });
}


