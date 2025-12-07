async function loadNearby() {
    const params = new URLSearchParams(window.location.search);
    const query = params.get("query");

    document.getElementById("queryTitle").innerText = `Results for: ${query}`;

    navigator.geolocation.getCurrentPosition(async (pos) => {
        const lat = pos.coords.latitude;
        const lng = pos.coords.longitude;

        const data = await apiGet("/search/nearby-geoapify", {
            query,
            lat,
            lng,
            radius: 15000
        });

        const container = document.getElementById("results");

        data.recommendations.forEach(item => {
            container.innerHTML += `
                <div class="item-card">
                    <h3>${item.metadata?.name || "Unnamed Place"}</h3>
                    <p>${item.document}</p>
                </div>
            `;
        });
    });
}

loadNearby();
