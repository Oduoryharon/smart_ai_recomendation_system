function goToNearby() {
    const query = document.getElementById("searchInput").value;
    window.location.href = `nearby.html?query=${encodeURIComponent(query)}`;
}
