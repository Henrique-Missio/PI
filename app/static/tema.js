(function () {
    var LUA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
    var SOL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  
    function atual() {
      return document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
    }
  
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "tema-toggle";
    btn.setAttribute("aria-label", "Alternar tema escuro");
  
    function icone() {
      btn.innerHTML = atual() === "dark" ? SOL : LUA;
    }
  
    btn.onclick = function () {
      var novo = atual() === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", novo);
      try { localStorage.setItem("tema", novo); } catch (e) {}
      icone();
      window.dispatchEvent(new Event("temamudou"));
    };
  
    icone();
    var header = document.querySelector(".header");
    if (header) {
      var auth = header.querySelector(".header-auth");
      header.insertBefore(btn, auth);
    }
  })();