"""Gera docs/biblioteca/index.html: a vitrine da biblioteca Origem UI num arquivo só.

Junta site/assets/origem-ui.css + vitrine.src.html + ícones + gráficos SVG.
Rodar da raiz do repositório:  python docs/biblioteca/gerar_vitrine.py
Todos os dados da vitrine são FICTÍCIOS (CNPJs com dígito verificador inválido).
"""
from pathlib import Path
import re

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent

ICONES = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "filter": '<path d="M3 5h18l-7 8v6l-4 2v-8z"/>',
    "download": '<path d="M12 4v11m0 0-4-4m4 4 4-4M5 20h14"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
    "file": '<path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "alert": '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17.5v.01"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "inbox": '<path d="M3 13h5l1 3h6l1-3h5"/><path d="M5 5h14l2 8v6H3v-6z"/>',
    "refresh": '<path d="M20 11A8 8 0 0 0 5.5 6.5L3 9M4 13a8 8 0 0 0 14.5 4.5L21 15"/><path d="M3 4v5h5M21 20v-5h-5"/>',
    "more": '<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "trash": '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
    "copy": '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
    "star": '<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
    "columns": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16M15 4v16"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "moon": '<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18c1 0 1.5-.8 1.5-1.5 0-1.2-1-1.5-1-2.5s.8-1.5 1.8-1.5H17a4 4 0 0 0 4-4c0-4.7-4-8.5-9-8.5z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
    "cursor": '<path d="m5 3 14 7-6 2-2 6z"/>',
    "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="8" cy="8" r="1.5"/>',
    "trend": '<path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "table": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 10v10"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "book": '<path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4zM20 4h-6a3 3 0 0 0-3 3"/><path d="M20 4v14h-7"/>',
}


def sprite():
    s = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONES.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{s}</svg>'


def marca():
    svg = (RAIZ / "site/assets/origem-marca.svg").read_text(encoding="utf-8")
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    svg = svg.replace(' xmlns:c2pa="http://c2pa.org/manifest"', "")
    svg = svg.replace("<svg ", '<svg width="30" height="30" style="background:#F5F0E8;border-radius:50%;padding:2px" ', 1)
    return re.sub(r"\s*\n\s*", "", svg)


def spark(vals, w=220, h=36):
    lo, hi = min(vals), max(vals)
    pts = [(i * w / (len(vals) - 1), h - 3 - (v - lo) / ((hi - lo) or 1) * (h - 8)) for i, v in enumerate(vals)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    a = d + f" L{w},{h} L0,{h} Z"
    x, y = pts[-1]
    return (f'<svg class="o-spark" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
            f'<path class="a" d="{a}"/><path class="l" d="{d}" vector-effect="non-scaling-stroke"/></svg>')


def barras():
    meses = ["dez", "jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov"]
    a = [212, 248, 231, 290, 305, 276, 262, 318, 341, 297, 322, 360]
    b = [120, 98, 131, 140, 118, 152, 160, 149, 171, 166, 158, 184]
    W, H, L, B, T = 560, 220, 34, 24, 10
    mx = 400
    ch = H - B - T
    g = []
    for v in (0, 100, 200, 300, 400):
        y = T + ch - v / mx * ch
        g.append(f'<line x1="{L}" x2="{W}" y1="{y:.1f}" y2="{y:.1f}"/><text x="{L-6}" y="{y+3:.1f}" text-anchor="end">{v}</text>')
    slot = (W - L) / 12
    bw = slot * 0.32
    bars, ax = [], []
    for i, (m, va, vb) in enumerate(zip(meses, a, b)):
        x0 = L + i * slot + slot * 0.16
        ha, hb = va / mx * ch, vb / mx * ch
        bars.append(f'<rect class="bar" x="{x0:.1f}" y="{T+ch-ha:.1f}" width="{bw:.1f}" height="{ha:.1f}" rx="2"><title>{m}: IBAMA {va}</title></rect>')
        bars.append(f'<rect class="bar b2" x="{x0+bw+2:.1f}" y="{T+ch-hb:.1f}" width="{bw:.1f}" height="{hb:.1f}" rx="2"><title>{m}: INEA {vb}</title></rect>')
        ax.append(f'<text x="{L+i*slot+slot/2:.1f}" y="{H-6}" text-anchor="middle">{m}</text>')
    lx = L + 11 * slot + slot * 0.16 + bw / 2
    lbl = f'<text class="lbl" x="{lx:.1f}" y="{T+ch-360/mx*ch-5:.1f}" text-anchor="middle">360</text>'
    return (f'<svg class="o-chart" viewBox="0 0 {W} {H}" role="img" aria-label="Autuações por mês, IBAMA e INEA">'
            f'<g class="grid">{"".join(g)}</g>{"".join(bars)}{lbl}<g class="axis">{"".join(ax)}</g></svg>')


def linha():
    v = [6, 9, 7, 12, 10, 14, 11, 16, 13, 18, 15, 21]
    m = [8, 8.5, 8.7, 9.2, 9.6, 10.4, 11.0, 11.9, 12.4, 13.6, 14.0, 15.6]
    W, H, L, B, T = 560, 220, 30, 24, 14
    mx = 24
    ch = H - B - T
    sx = (W - L - 10) / (len(v) - 1)
    P = lambda i, val: (L + i * sx, T + ch - val / mx * ch)
    g = []
    for t in (0, 8, 16, 24):
        y = T + ch - t / mx * ch
        g.append(f'<line x1="{L}" x2="{W}" y1="{y:.1f}" y2="{y:.1f}"/><text x="{L-6}" y="{y+3:.1f}" text-anchor="end">{t}</text>')
    d = "M" + " L".join("%.1f,%.1f" % P(i, x) for i, x in enumerate(v))
    d2 = "M" + " L".join("%.1f,%.1f" % P(i, x) for i, x in enumerate(m))
    area = d + f" L{P(len(v)-1,0)[0]:.1f},{T+ch} L{L},{T+ch} Z"
    pts = "".join('<circle class="pt" cx="%.1f" cy="%.1f" r="3"/>' % P(i, x) for i, x in enumerate(v))
    ax = "".join(f'<text x="{P(i,0)[0]:.1f}" y="{H-6}" text-anchor="middle">S{i+37}</text>' for i in range(0, len(v), 2))
    xe, ye = P(len(v) - 1, v[-1])
    return (f'<svg class="o-chart" viewBox="0 0 {W} {H}" role="img" aria-label="Empresas novas por semana">'
            f'<g class="grid">{"".join(g)}</g><path class="area" d="{area}"/><path class="line l2" d="{d2}"/>'
            f'<path class="line" d="{d}"/>{pts}<text class="lbl" x="{xe-4:.1f}" y="{ye-9:.1f}" text-anchor="end">21 nesta semana</text>'
            f'<g class="axis">{ax}</g></svg>')


AUTOS = [
    ("EX-0009871", "27/11/2026", "Exemplo Logística Portuária Ltda", "12.345.678/0001-00", "Operar sem licença", "Itaguaí", 250000, ("err", "Embargo"), "fato"),
    ("EX-0009865", "25/11/2026", "Cerâmica Modelo do Norte Ltda", "98.765.432/0001-00", "Poluição atmosférica", "Campos dos Goytacazes", 88000, ("warn", "Prazo de defesa"), "fato"),
    ("EX-0009850", "21/11/2026", "Pedreira Demonstração S.A.", "45.123.987/0001-00", "Descumprir condicionante", "Nova Iguaçu", 35200, ("info", "Em análise"), "fato"),
    ("EX-0009841", "18/11/2026", "Exemplo Logística Portuária Ltda", "12.345.678/0001-00", "Operar sem licença", "Itaguaí", 140000, ("warn", "Prazo de defesa"), "fato"),
    ("EX-0009822", "12/11/2026", "Posto Fictício Serra Verde Ltda", "31.415.926/0001-00", "Armazenar combustível irregular", "Petrópolis", 12000, ("ok", "Defesa protocolada"), "fato"),
    ("EX-0009807", "06/11/2026", "Laticínio Teste Rio Ltda", "27.182.818/0001-00", "Lançar efluente sem tratamento", "Resende", 54000, ("info", "Em análise"), "indicio"),
    ("EX-0009799", "02/11/2026", "Transportadora Amostra Ltda", "16.180.339/0001-00", "Transportar produto perigoso", "Duque de Caxias", 70000, ("err", "Inscrito em dívida"), "fato"),
    ("EX-0009788", "29/10/2026", "Areal Hipotético ME", "14.142.135/0001-00", "Extração mineral sem licença", "Macaé", 22500, ("info", "Em análise"), "indicio"),
]


def brl(v):
    return "R$ " + f"{v:,.0f}".replace(",", ".")


def linhas_autos():
    prova = {"fato": '<span class="o-proof o-proof-fato">Fato</span>', "indicio": '<span class="o-proof o-proof-indicio">Indício</span>'}
    out = []
    for n, dt, emp, cnpj, enq, mun, val, (tipo, st), pv in AUTOS:
        out.append(
            f'<tr><td class="m-full"><span class="o-mono" style="font-weight:700">{n}</span></td>'
            f'<td data-l="Data" class="o-num">{dt}</td>'
            f'<td class="m-full" data-l="Autuado"><div class="o-cell-main">{emp}</div><div class="o-cell-sub o-mono">{cnpj}</div></td>'
            f'<td data-l="Enquadramento">{enq}</td><td data-l="Município">{mun}</td>'
            f'<td class="r" data-l="Valor"><span class="o-money">{brl(val)}</span></td>'
            f'<td data-l="Situação"><span class="o-badge o-badge-{tipo} o-badge-dot">{st}</span></td><td data-l="Prova">{prova[pv]}</td></tr>')
    return "".join(out)


def timeline():
    itens = [
        ("next", "calendar" if False else "clock", "Ligar de novo", "05/12/2026", "Prazo combinado com o gerente. Levar resumo dos 2 autos.", None),
        ("ok", "check", "Respondeu por e-mail", "28/11/2026 15:42", "Pediu proposta para regularizar a licença de operação.", "“Podem mandar orçamento para LO corretiva e defesa do auto de 27/11.”"),
        ("info", "phone", "Ligação · atendeu a recepção", "26/11/2026 10:05", "Passaram o e-mail do setor de meio ambiente.", None),
        ("warn", "mail", "E-mail sem resposta", "19/11/2026 09:30", "Primeiro contato pelo e-mail da Receita.", None),
        ("", "building", "Entrou no radar", "18/11/2026 06:14", "Coleta automática: auto EX-0009841 (IBAMA).", None),
    ]
    out = ['<ol class="o-timeline">']
    for cls, ic, t, when, body, note in itens:
        n = f'<div class="o-tl-note">{note}</div>' if note else ""
        c = f" o-tl-{cls}" if cls else ""
        out.append(f'<li class="o-tl{c}"><span class="o-tl-dot"><svg class="o-ic"><use href="#i-{ic}"/></svg></span>'
                   f'<div><div class="o-tl-hd"><span class="o-tl-t">{t}</span><span class="o-tl-when">{when}</span></div>'
                   f'<div class="o-tl-body">{body}</div>{n}</div></li>')
    out.append("</ol>")
    return "".join(out)


def fontes():
    f = [
        ("IBAMA · Dados abertos de autos de infração", "https://dadosabertos.ibama.gov.br/", "Coleta automática diária · 01/12/2026 06:14", "Leitura do CSV oficial, filtro UF=RJ"),
        ("INEA · Diário Eletrônico", "https://www.inea.rj.gov.br/", "Coleta no computador do escritório · 30/11/2026", "Leitura da edição diária, busca por CNPJ"),
        ("Receita Federal · Cadastro CNPJ", "https://solucoes.receita.fazenda.gov.br/", "Consulta em 01/12/2026", "CNPJ conferido pelo dígito verificador"),
    ]
    return "".join(
        f'<div class="o-source"><svg class="o-ic"><use href="#i-link"/></svg><div><a href="{u}" rel="noopener" target="_blank">{t}</a>'
        f'<div>{q}</div><div class="o-faint">Método: {m} · <span class="v-fake">exemplo</span></div></div></div>' for t, u, q, m in f)


def cartoes_cel():
    out = []
    for n, dt, emp, cnpj, enq, mun, val, (tipo, st), pv in AUTOS[:4]:
        ch = "alta" if val >= 80000 else "media"
        nome = "Alta" if ch == "alta" else "Média"
        out.append(
            f'<div class="o-card" style="padding:12px 14px;display:grid;gap:8px">'
            f'<div class="o-row" style="justify-content:space-between;flex-wrap:nowrap"><div style="min-width:0"><div class="o-cell-main" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{emp}</div>'
            f'<div class="o-cell-sub">{mun} · <span class="o-mono">{cnpj}</span></div></div>'
            f'<span class="o-chance o-chance-{ch}"><i><b></b><b></b><b></b></i>{nome}</span></div>'
            f'<div class="o-row" style="justify-content:space-between"><span class="o-badge o-badge-{tipo} o-badge-dot">{st}</span><span class="o-money o-small">{brl(val)}</span></div></div>')
    return "".join(out)


def main():
    css = (RAIZ / "site/assets/origem-ui.css").read_text(encoding="utf-8")
    html = (AQUI / "vitrine.src.html").read_text(encoding="utf-8")
    trocas = {
        "{{CSS}}": css,
        "{{SPRITE}}": sprite(),
        "{{MARCA}}": marca(),
        "{{SPARK_HERO}}": spark([980, 1010, 1032, 1060, 1101, 1094, 1130, 1162, 1175, 1201, 1226, 1248]),
        "{{SPARK_2}}": spark([52, 58, 55, 61, 64, 70, 68, 72, 75, 79, 83, 87]),
        "{{SPARK_3}}": spark([120, 128, 141, 150, 139, 146, 152, 149, 146, 146, 146, 146]),
        "{{SPARK_4}}": spark([212, 248, 231, 290, 305, 276, 262, 318, 341, 297, 322, 360]),
        "{{SPARK_5}}": spark([140, 131, 152, 160, 149, 171, 166, 158, 150, 142, 138, 134]),
        "{{CHART_BARRAS}}": barras(),
        "{{CHART_LINHA}}": linha(),
        "{{LINHAS_AUTOS}}": linhas_autos(),
        "{{TIMELINE}}": timeline(),
        "{{FONTES}}": fontes(),
        "{{CARTOES_CEL}}": cartoes_cel(),
    }
    for k, v in trocas.items():
        html = html.replace(k, v)
    falta = re.findall(r"\{\{[A-Z_0-9]+\}\}", html)
    if falta:
        raise SystemExit(f"Marcadores sem valor: {falta}")
    destino = AQUI / "index.html"
    destino.write_text(html, encoding="utf-8")
    print(f"OK: {destino} ({len(html)/1024:.0f} KB)")


if __name__ == "__main__":
    main()
