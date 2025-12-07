async function getAIRecommendations() {
    const query = document.getElementById("recInput").value;

    const data = await apiPost("/recommend", { query });

    const container = document.getElementById("recResults");
    container.innerHTML = "";

    data.forEach(item => {
        container.innerHTML += `
            <div class="item-card">
                <h3>${item.metadata?.name || "Unnamed"}</h3>
                <p>${item.document}</p>
                <small>Score: ${item.score.toFixed(3)}</small>
            </div>
        `;
    });
}
