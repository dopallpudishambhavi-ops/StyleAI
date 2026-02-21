document.getElementById("styleForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const formData = new FormData(this);

    const data = Object.fromEntries(formData.entries());

    const response = await fetch("/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("textOutput").innerText = result.recommendation;
    document.getElementById("imageOutput").src = result.image;
});