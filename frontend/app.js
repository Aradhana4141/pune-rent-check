const $ = id => document.getElementById(id);
const rs = n => "₹" + n.toLocaleString("en-IN");
let last;

async function post(url, body) {
  const res = await fetch(url, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)});
  if (!res.ok) throw new Error(res.status === 422 ? "Check the numbers you entered." : "The server or database isn’t responding.");
  return res.json();
}

$("form").onsubmit = async e => {
  e.preventDefault();
  const q = Object.fromEntries(new FormData(e.target));
  $("status").textContent = "";
  $("verdict").textContent = "";
  $("detail").textContent = "";
  try {
    const {cost, market: m} = await post("/api/check", q);
    last = q;
    $("share").disabled = false;
    $("result").hidden = false;
    $("total").textContent = `You’d pay about ${rs(cost.total)} a month`;
    $("parts").replaceChildren(...Object.entries(cost.parts).flatMap(([k, v]) =>
      [["dt", k], ["dd", rs(v)]].map(([tag, text]) => Object.assign(document.createElement(tag), {textContent: text}))));
    $("ruler").hidden = !m;
    $("nego").hidden = !m || m.demo || m.verdict !== "above";
    if (!m) return;
    const min = Math.min(m.low, +q.rent) * .9, max = Math.max(m.high, +q.rent) * 1.1;
    const pos = v => (v - min) / (max - min) * 100;
    $("band").style.left = pos(m.low) + "%";
    $("band").style.width = pos(m.high) - pos(m.low) + "%";
    $("mark").style.left = pos(+q.rent) + "%";
    $("note").textContent = `The quote of ${rs(+q.rent)} is ${m.diff_percent}% above the median of ${rs(m.median)} from ${m.count} self-reported rents for ${q.bhk} BHK flats in ${q.locality}. Could we agree on something closer to ${rs(m.high)}?`;
  } catch (err) { $("result").hidden = true; $("status").textContent = err.message; }
};

$("copy").onclick = () => navigator.clipboard.writeText($("note").textContent)
  .then(() => $("status").textContent = "Note copied", () => $("status").textContent = "Select the note and copy it.");

$("share").onclick = async () => {
  $("share").disabled = true;
  try { await post("/api/entries", last); $("status").textContent = "Rent added"; }
  catch (err) { $("share").disabled = false; $("status").textContent = err.message; }
};
