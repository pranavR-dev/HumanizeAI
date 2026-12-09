const humanizeBtn = document.getElementById("humanizeBtn");

humanizeBtn.addEventListener("click", async () => {
    const inputText = document.getElementById("inputText").value;
    const outputText = document.getElementById("outputText");

    if (!inputText.trim()) {
        alert("Please enter some text!");
        return;
    }

    try {
        const response = await fetch("http://localhost:5000/humanize", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text: inputText })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        outputText.value = data.humanizedText;

    } catch (error) {
        alert("Backend connection failed: " + error.message);
    }
});