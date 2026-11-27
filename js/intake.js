/* The intake on the coaching page.
   Nothing is sent or stored anywhere: the answers stay in this page until the
   visitor chooses to email them. All wording lives in the HTML (tools/build.py). */
(function () {
  var form = document.getElementById("intake-form");
  if (!form) return;

  var fields = Array.prototype.slice.call(form.querySelectorAll("fieldset.q[data-name]"));
  var result = document.getElementById("intake-result");
  var bars = document.getElementById("intake-bars");
  var strong = document.getElementById("intake-strong");
  var tend = document.getElementById("intake-tend");
  var even = document.getElementById("intake-even");
  var uneven = document.getElementById("intake-uneven");
  var missing = document.getElementById("intake-missing");
  var summary = document.getElementById("intake-summary");
  var send = document.getElementById("intake-send");
  var copy = document.getElementById("intake-copy");
  var copied = document.getElementById("intake-copied");
  var L = form.dataset;

  function scores() {
    return fields.map(function (f) {
      var picked = f.querySelector("input:checked");
      return { name: f.dataset.name, value: picked ? Number(picked.value) : 0 };
    });
  }

  function colon(label) {
    return /[?!.]$/.test(label) ? label : label + ":";
  }

  function text(id) {
    var el = document.getElementById(id);
    return el ? el.value.trim() : "";
  }

  function buildSummary(s) {
    var lines = [L.greeting, ""];
    var name = text("intake-name");
    if (name) lines.push(colon(L.labelName) + " " + name);
    var where = form.querySelector('input[name="where"]:checked');
    if (where) lines.push(colon(L.labelWhere) + " " + where.value);
    lines.push("");
    s.forEach(function (x) { lines.push(x.name + ": " + x.value + "/5"); });
    var hope = text("intake-hope");
    if (hope) { lines.push(""); lines.push(colon(L.labelHope)); lines.push(hope); }
    return lines.join("\n");
  }

  function show(s) {
    bars.textContent = "";
    var max = Math.max.apply(null, s.map(function (x) { return x.value; }));
    var min = Math.min.apply(null, s.map(function (x) { return x.value; }));
    s.forEach(function (x) {
      var row = document.createElement("div");
      row.className = "bar" + (x.value === max && max !== min ? " is-strong" : "") + (x.value === min && max !== min ? " is-tend" : "");
      var label = document.createElement("span");
      label.className = "bar-name";
      label.textContent = x.name;
      var track = document.createElement("span");
      track.className = "bar-track";
      var fill = document.createElement("span");
      fill.className = "bar-fill";
      fill.style.width = (x.value * 20) + "%";
      track.appendChild(fill);
      var num = document.createElement("span");
      num.className = "bar-num";
      num.textContent = x.value + "/5";
      row.appendChild(label); row.appendChild(track); row.appendChild(num);
      bars.appendChild(row);
    });
    var isEven = max === min;
    even.hidden = !isEven;
    uneven.hidden = isEven;
    if (!isEven) {
      strong.textContent = s.filter(function (x) { return x.value === max; }).map(function (x) { return x.name; }).join(", ");
      tend.textContent = s.filter(function (x) { return x.value === min; }).map(function (x) { return x.name; }).join(", ");
    }
    var body = buildSummary(s);
    summary.value = body;
    send.href = "mailto:" + L.email + "?subject=" + encodeURIComponent(L.subject) + "&body=" + encodeURIComponent(body);
    result.hidden = false;
    result.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var s = scores();
    var first = null;
    fields.forEach(function (f, i) {
      var empty = s[i].value === 0;
      f.classList.toggle("is-missing", empty);
      if (empty && !first) first = f;
    });
    missing.hidden = !first;
    if (first) {
      result.hidden = true;
      var input = first.querySelector("input");
      if (input) input.focus();
      return;
    }
    show(s);
  });

  form.addEventListener("change", function (e) {
    var f = e.target.closest ? e.target.closest("fieldset.q[data-name]") : null;
    if (f) f.classList.remove("is-missing");
    if (!result.hidden) {
      var s = scores();
      if (s.every(function (x) { return x.value > 0; })) {
        var body = buildSummary(s);
        summary.value = body;
        send.href = "mailto:" + L.email + "?subject=" + encodeURIComponent(L.subject) + "&body=" + encodeURIComponent(body);
      }
    }
  });
  form.addEventListener("input", function (e) {
    if (result.hidden) return;
    if (e.target.id === "intake-name" || e.target.id === "intake-hope") {
      var body = buildSummary(scores());
      summary.value = body;
      send.href = "mailto:" + L.email + "?subject=" + encodeURIComponent(L.subject) + "&body=" + encodeURIComponent(body);
    }
  });

  copy.addEventListener("click", function () {
    summary.select();
    var done = function () { copied.hidden = false; };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(summary.value).then(done, function () { document.execCommand("copy"); done(); });
    } else {
      document.execCommand("copy"); done();
    }
  });
})();
