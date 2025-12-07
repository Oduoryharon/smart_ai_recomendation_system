const BASE_URL = "http://127.0.0.1:8000";

async function apiGet(path, params = {}) {
    const url = new URL(BASE_URL + path);

    Object.keys(params).forEach(key =>
        url.searchParams.append(key, params[key])
    );

    const res = await fetch(url);
    return res.json();
}

async function apiPost(path, body = {}) {
    const res = await fetch(BASE_URL + path, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });
    return res.json();
}
