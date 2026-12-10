// TeleWETJ-47 browser behavior.
// Replaces the original tkinter bind() calls (keys) and after() calls (clock, ERR delay).
(function () {
  const tv = document.querySelector(".tv");
  const current = Number(tv.dataset.page);
  const row1 = Array.from(document.querySelectorAll('.row[data-row="1"] span'));
  let buffer = "";

  // Original write_row(), for row 1 only (the only row the original changes live).
  function writeRow1(col, text, fg) {
    text = text.slice(0, 40 - col);
    for (let i = 0; i < text.length; i++) {
      const cell = row1[col + i];
      cell.textContent = text[i];
      cell.className = "f-" + fg + " b-black";
    }
  }

  function loadPage(n) {
    // The server applies the same wrap rule as the original load_page().
    window.location.href = "/page/" + n;
  }

  // Original on_key(): collect 3 digits, show them as P12-, then jump.
  document.addEventListener("keydown", function (event) {
    if (event.target.tagName === "INPUT") return;      // typing in the Page box
    if (event.key === "ArrowRight") { loadPage(current + 1); return; }
    if (event.key === "ArrowLeft") { loadPage(current - 1); return; }
    if (!/^[0-9]$/.test(event.key)) return;
    buffer += event.key;
    writeRow1(0, "P" + buffer.padEnd(3, "-"), "yellow");
    if (buffer.length === 3) {
      const target = Number(buffer);
      buffer = "";
      if (target >= 100 && target <= 299) {
        loadPage(target);
      } else {
        writeRow1(0, "ERR ", "red");
        setTimeout(function () { loadPage(current); }, 700);
      }
    }
  });

  // The /go form showed ERR: return to the page after 700 ms, like the original.
  if (tv.dataset.error) {
    setTimeout(function () { loadPage(current); }, 700);
  }

  // Original update_clock(): HH:MM:SS at row 1, column 32, every second.
  function tick() {
    const now = new Date();
    const pad = function (n) { return String(n).padStart(2, "0"); };
    writeRow1(32, pad(now.getHours()) + ":" + pad(now.getMinutes()) + ":" + pad(now.getSeconds()), "yellow");
  }
  setInterval(tick, 1000);
})();
