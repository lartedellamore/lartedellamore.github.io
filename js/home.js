/* L'arte dell'amore · the home page: the opening, the photo tunnel, and the rooms' photo previews. */
(function () {
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* the opening: once per visit, skippable by click, tap or Escape */
  var intro = document.getElementById("intro");
  if (intro) {
    var seen = false;
    try { seen = sessionStorage.getItem("lda-intro") === "1"; } catch (e) {}
    var end = function () {
      intro.hidden = true;
      try { sessionStorage.setItem("lda-intro", "1"); } catch (e) {}
      document.removeEventListener("keydown", onKey);
    };
    var onKey = function (e) { if (e.key === "Escape") end(); };
    if (!seen && !still) {
      intro.hidden = false;
      intro.addEventListener("click", end);
      intro.addEventListener("animationend", function (e) { if (e.animationName === "intro-out") end(); });
      document.addEventListener("keydown", onKey);
    }
  }

  /* the tunnel: rings of framed photographs on the wall of a cylinder; the view drifts forward */
  var tube = document.getElementById("tube");
  if (tube) {
    var photos = (tube.getAttribute("data-photos") || "").split(",").filter(Boolean);
    var small = window.matchMedia("(max-width: 760px)").matches;
    var R = small ? 240 : 300, per = 8, gap = small ? 220 : 300, rings = small ? 8 : 10;
    tube.style.setProperty("--period", (gap * 2) + "px");
    var frag = document.createDocumentFragment();
    for (var r = 0; r < rings; r++) {
      for (var i = 0; i < per; i++) {
        var a = (360 / per) * i + (r % 2) * (180 / per);
        var tile = document.createElement("div");
        tile.className = "tile" + ((i + r) % 3 === 0 ? " oval" : "");
        tile.style.transform = "translateZ(" + (-r * gap) + "px) rotate(" + a + "deg) translateY(" + (-R) + "px)";
        var img = document.createElement("img");
        img.src = photos[(i * 3 + (r % 2) * 5) % photos.length];
        img.alt = "";
        img.decoding = "async";
        if (r > 2) img.loading = "lazy";
        tile.appendChild(img);
        frag.appendChild(tile);
      }
    }
    tube.appendChild(frag);
  }

  /* the rooms: on a computer, a framed photograph follows the cursor */
  if (window.matchMedia("(hover: hover) and (min-width: 721px)").matches) {
    var peek = document.createElement("div");
    peek.className = "peek";
    peek.setAttribute("aria-hidden", "true");
    var pimg = document.createElement("img");
    pimg.alt = "";
    peek.appendChild(pimg);
    document.body.appendChild(peek);
    document.querySelectorAll(".index li[data-img]").forEach(function (li) {
      li.addEventListener("mouseenter", function () { pimg.src = li.getAttribute("data-img"); peek.classList.add("on"); });
      li.addEventListener("mouseleave", function () { peek.classList.remove("on"); });
      li.addEventListener("mousemove", function (e) {
        var x = Math.min(e.clientX + 140, window.innerWidth - 115);
        peek.style.left = x + "px";
        peek.style.top = e.clientY + "px";
      });
    });
  }
})();
