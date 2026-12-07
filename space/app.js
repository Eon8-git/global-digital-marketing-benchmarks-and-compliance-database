(function () {
  var HF_BASE = "https://huggingface.co/datasets/EON8-Data/digital-marketing-benchmarks-compliance-database/resolve/main/";
  var data = { b: [], r: [] }, filt = { b: [], r: [] };
  function el(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (m) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]; }); }
  function safe(u) { return /^https:\/\//.test(u) ? u : "#"; }
  function parseCSV(t) {
    var rows = [], row = [], f = "", i = 0, q = false, ch; t = t.replace(/^\uFEFF/, "");
    for (; i < t.length; i++) {
      ch = t[i];
      if (q) { if (ch === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += ch; }
      else if (ch === '"') q = true;
      else if (ch === ",") { row.push(f); f = ""; }
      else if (ch === "\n" || ch === "\r") { if (ch === "\r" && t[i + 1] === "\n") i++; row.push(f); f = ""; if (row.length > 1 || row[0] !== "") rows.push(row); row = []; }
      else f += ch;
    }
    if (f !== "" || row.length) { row.push(f); rows.push(row); }
    var h = rows.shift() || [];
    return rows.map(function (r) { var o = {}; h.forEach(function (k, idx) { o[k] = r[idx] === undefined ? "" : r[idx]; }); return o; });
  }
  function load(fn) { return fetch(fn).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).catch(function () { return fetch(HF_BASE + fn).then(function (r) { return r.text(); }); }).then(parseCSV); }
  function dl(fn, arr) {
    if (!arr.length) return;
    var cols = Object.keys(arr[0]);
    function c(v) { var s = String(v == null ? "" : v); return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }
    var csv = [cols.map(c).join(",")].concat(arr.map(function (r) { return cols.map(function (k) { return c(r[k]); }).join(","); })).join("\n");
    var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv" })); a.download = fn; a.click();
  }
  function ver(v) { return '<span class="badge ' + (v === "verified" ? "b-green" : "b-amber") + '">' + esc(v) + "</span>"; }
  function drawB() {
    var q = el("b-q").value.toLowerCase(), sec = el("b-sec").value;
    filt.b = data.b.filter(function (r) { return (!sec || r.discipline_or_industry === sec) && (!q || JSON.stringify(r).toLowerCase().indexOf(q) >= 0); });
    el("b-rows").innerHTML = filt.b.map(function (r) {
      return '<tr><td><span class="badge b-blue">' + esc(r.discipline_or_industry) + '</span><div class="small">' + esc(r.channel_or_focus) + "</div></td>" +
        "<td><strong>" + esc(r.metric_name) + '</strong><div class="small">' + esc(r.summary) + "</div></td>" +
        "<td><strong>" + esc(r.reported_benchmark) + "</strong></td>" +
        '<td><a href="' + esc(safe(r.source_url)) + '" target="_blank" rel="noopener">' + esc(r.publisher) + "</a> (" + esc(r.publication_year) + ")</td><td>" + ver(r.verification_status) + "</td></tr>";
    }).join("");
    el("b-count").textContent = "Showing " + filt.b.length + " of " + data.b.length + " published benchmarks";
  }
  function drawR() {
    var q = el("r-q").value.toLowerCase(), sec = el("r-sec").value;
    filt.r = data.r.filter(function (r) { return (!sec || r.industry_sector === sec) && (!q || JSON.stringify(r).toLowerCase().indexOf(q) >= 0); });
    el("r-rows").innerHTML = filt.r.map(function (r) {
      return '<tr><td><span class="badge b-blue">' + esc(r.industry_sector) + '</span><div class="small">' + esc(r.jurisdiction) + "</div></td>" +
        '<td><a href="' + esc(safe(r.source_url)) + '" target="_blank" rel="noopener"><strong>' + esc(r.rule_name) + '</strong></a><div class="small">' + esc(r.summary) + "</div></td>" +
        "<td>" + esc(r.regulator_or_platform) + "</td><td>" + esc(r.preapproval_or_certification_required) + "</td><td>" + ver(r.verification_status) + "</td></tr>";
    }).join("");
    el("r-count").textContent = "Showing " + filt.r.length + " of " + data.r.length + " industry ad rules";
  }
  document.querySelectorAll(".tab").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = this.getAttribute("data-view");
      document.querySelectorAll(".tab").forEach(function (t) { t.classList.toggle("active", t.getAttribute("data-view") === v); });
      ["benchmarks", "rules"].forEach(function (p) { el("panel-" + p).classList.toggle("hidden", p !== v); });
    });
  });
  el("b-export").addEventListener("click", function () { dl("marketing-benchmarks.csv", filt.b); });
  el("r-export").addEventListener("click", function () { dl("industry-ad-rules.csv", filt.r); });
  Promise.all([load("benchmarks.csv"), load("industry_ad_rules.csv")]).then(function (res) {
    data.b = res[0]; data.r = res[1];
    Array.from(new Set(data.b.map(function (r) { return r.discipline_or_industry; }))).sort().forEach(function (v) { var o = document.createElement("option"); o.value = v; o.textContent = v; el("b-sec").appendChild(o); });
    Array.from(new Set(data.r.map(function (r) { return r.industry_sector; }))).sort().forEach(function (v) { var o = document.createElement("option"); o.value = v; o.textContent = v; el("r-sec").appendChild(o); });
    el("b-q").addEventListener("input", drawB); el("b-sec").addEventListener("change", drawB);
    el("r-q").addEventListener("input", drawR); el("r-sec").addEventListener("change", drawR);
    drawB(); drawR();
  });
})();
