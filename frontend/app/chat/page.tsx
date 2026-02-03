"use client";
import { useState } from "react";

export default function Chat() {
  const [goal, setGoal] = useState("");
  const [result, setResult] = useState<any>(null);

  const run = async () => {
    const res = await fetch("http://localhost:8000/api/execute", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ goal }),
    });
    setResult(await res.json());
  };

  return (
    <div>
      <h1>dromedia-1</h1>
      <textarea onChange={e => setGoal(e.target.value)} />
      <button onClick={run}>Exécuter</button>
      <pre>{JSON.stringify(result, null, 2)}</pre>
    </div>
  );
}
