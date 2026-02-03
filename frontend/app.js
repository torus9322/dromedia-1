async function run() {
  const goal = document.getElementById("goal").value;
  document.getElementById("result").innerText = "Analyse en cours...";

  const res = await fetch("https://TON-URL.onrender.com/api/execute", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ goal })
  });

  const data = await res.json();
  document.getElementById("result").innerText =
    JSON.stringify(data, null, 2);
}
