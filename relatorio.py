"""Gera a documentação viva (relatorio.html) a partir dos resultados do Behave.

Uso:
    behave -f json -o resultados.json
    python relatorio.py resultados.json relatorio.html
"""
import html
import json
import os
import sys
from datetime import datetime


def estado_cenario(cenario):
    estados = [p.get("result", {}).get("status", "skipped") for p in cenario.get("steps", [])]
    if any(e in ("failed", "error", "undefined") for e in estados):
        return "failed"
    if estados and all(e == "passed" for e in estados):
        return "passed"
    return cenario.get("status", "skipped")


def main(entrada, saida):
    with open(entrada, encoding="utf-8") as f:
        features = json.load(f)

    total = passou = 0
    blocos = []
    linhas_md = []
    for feat in features:
        tags = " ".join("@" + t for t in feat.get("tags", []))
        cenarios_html = []
        for c in feat.get("elements", []):
            if c.get("type") == "background":
                continue
            estado = estado_cenario(c)
            total += 1
            passou += estado == "passed"
            icone = "✅" if estado == "passed" else "❌"
            passos = "".join(
                f'<li class="{p.get("result", {}).get("status", "skipped")}">'
                f'<b>{html.escape(p["keyword"])}</b> {html.escape(p["name"])}</li>'
                for p in c.get("steps", [])
            )
            cenarios_html.append(
                f'<div class="cen {estado}"><h3>{icone} {html.escape(c["name"])}</h3><ul>{passos}</ul></div>'
            )
            linhas_md.append(f"| {tags} | {c['name']} | {icone} |")
        descricao = "<br>".join(html.escape(l) for l in feat.get("description", []))
        blocos.append(
            f'<section><p class="tag">{html.escape(tags)}</p><h2>{html.escape(feat["name"])}</h2>'
            f'<p class="desc">{descricao}</p>{"".join(cenarios_html)}</section>'
        )

    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    pagina = f"""<!DOCTYPE html>
<html lang="pt"><head><meta charset="utf-8"><title>Documentação viva · Reserva de salas</title>
<style>
body{{font-family:system-ui,sans-serif;max-width:820px;margin:40px auto;padding:0 20px;color:#1d1d1f}}
.resumo{{font-size:1.1em;padding:12px 16px;border-radius:8px;background:#f2f2f5}}
.tag{{color:#6b4fbb;font-weight:600;margin-bottom:0}} .desc{{color:#555}}
.cen{{border-left:6px solid #999;padding:4px 14px;margin:14px 0;background:#fafafa}}
.cen.passed{{border-color:#2e9d4f}} .cen.failed{{border-color:#d33}}
li.passed{{color:#2e7d32}} li.failed{{color:#c62828;font-weight:600}} li.skipped,li.untested{{color:#999}}
h3{{margin:8px 0}} ul{{list-style:none;padding-left:4px}}
</style></head><body>
<h1>Documentação viva · Reserva de salas</h1>
<p class="resumo"><b>{passou} de {total}</b> cenários passam · gerado a {agora}</p>
{''.join(blocos)}
</body></html>"""
    with open(saida, "w", encoding="utf-8") as f:
        f.write(pagina)

    # No GitHub Actions, escreve também um resumo na página da execução
    resumo = os.environ.get("GITHUB_STEP_SUMMARY")
    if resumo:
        with open(resumo, "a", encoding="utf-8") as f:
            f.write(f"## Documentação viva: {passou} de {total} cenários passam\n\n")
            f.write("| Story | Cenário | Estado |\n|---|---|---|\n")
            f.write("\n".join(linhas_md) + "\n")

    print(f"Relatório gerado em {saida}: {passou} de {total} cenários passam")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "resultados.json",
         sys.argv[2] if len(sys.argv) > 2 else "relatorio.html")
