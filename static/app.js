/* ── Dark mode toggle ──────────────────────────────────────── */
const toggle = document.getElementById("theme-toggle");
const saved = localStorage.getItem("theme");

if (saved === "dark" || (!saved && window.matchMedia("(prefers-color-scheme: dark)").matches)) {
  document.documentElement.setAttribute("data-theme", "dark");
  toggle.checked = true;
}

toggle.addEventListener("change", () => {
  const dark = toggle.checked;
  document.documentElement.setAttribute("data-theme", dark ? "dark" : "light");
  localStorage.setItem("theme", dark ? "dark" : "light");
});

/* ── Quicksort form ────────────────────────────────────────── */
document.getElementById("sort-btn").addEventListener("click", async () => {
  const raw = document.getElementById("numbers-input").value.trim();
  const resultEl = document.getElementById("result");

  if (!raw) return;

  const items = raw.split(",").map(s => s.trim()).filter(s => s !== "");

  if (items.length === 0) {
    showError("Please enter a comma-separated list of strings (e.g. banana, apple, cherry).");
    return;
  }

  try {
    const res = await fetch("/sort", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items }),
    });
    const data = await res.json();

    if (!res.ok) {
      showError(data.error || "An error occurred.");
      return;
    }

    resultEl.className = "visible";
    resultEl.innerHTML = `
      <div class="result-box">
        <div class="label">Sorted result</div>
        <div class="chips">${data.sorted.map(n => `<span class="chip">${n}</span>`).join("")}</div>
      </div>`;
  } catch {
    showError("Could not reach the server.");
  }
});

document.getElementById("numbers-input").addEventListener("keydown", e => {
  if (e.key === "Enter") document.getElementById("sort-btn").click();
});

function showError(msg) {
  const resultEl = document.getElementById("result");
  resultEl.className = "visible";
  resultEl.innerHTML = `<div class="error-box">${msg}</div>`;
}
