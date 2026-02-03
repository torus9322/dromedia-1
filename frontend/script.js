async function executeGoal() {
    const goal = document.getElementById("goal").value;
    const response = await fetch("http://127.0.0.1:8000/api/execute", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ goal: goal })
    });
    const data = await response.json();
    document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}
