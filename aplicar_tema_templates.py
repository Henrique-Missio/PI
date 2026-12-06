"""Aplica o botao de tema escuro nos templates.

Rode na raiz do projeto (pasta que contem 'app/'):
    python aplicar_tema_templates.py

- Insere o script anti-flash antes de </head>
- Insere o tema.js antes de </body>
- Preserva CRLF/LF de cada arquivo
- Pode rodar mais de uma vez (ignora arquivos ja alterados)
"""
from pathlib import Path

PASTA = Path("app/templates")

ANTI_FLASH = """<script>
  (function () {
    var t = null;
    try { t = localStorage.getItem("tema"); } catch (e) {}
    if (!t) t = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", t);
  })();
</script>"""

SCRIPT_TEMA = """<script src="{{ url_for('static', filename='tema.js') }}"></script>"""


def main():
    if not PASTA.is_dir():
        print("Pasta app/templates nao encontrada. Rode na raiz do projeto.")
        return

    for arq in sorted(PASTA.glob("*.html")):
        with open(arq, "r", encoding="utf-8", newline="") as f:
            txt = f.read()

        if "tema.js" in txt:
            print(f"pulado (ja aplicado): {arq.name}")
            continue
        if txt.count("</head>") != 1 or txt.count("</body>") != 1:
            print(f"ERRO (</head> ou </body> nao encontrado 1x): {arq.name}")
            continue

        nl = "\r\n" if "\r\n" in txt else "\n"
        flash = ANTI_FLASH.replace("\n", nl)

        txt = txt.replace("</head>", flash + nl + "</head>")
        txt = txt.replace("</body>", SCRIPT_TEMA + nl + "</body>")

        with open(arq, "w", encoding="utf-8", newline="") as f:
            f.write(txt)
        print(f"ok: {arq.name}")


if __name__ == "__main__":
    main()
