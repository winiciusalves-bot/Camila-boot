# Gera as páginas internas do site (serviços, parceiros, privacidade), o sitemap.xml e o robots.txt.
# Uso (na pasta do repositório):  python ferramentas/gerar_paginas.py
# Para trocar o endereço do site (ex.: domínio próprio), mude BASE abaixo e rode de novo.
# O conteúdo de cada página fica em ferramentas/paginas_conteudo.py (texto conferido, com fonte e data).
import datetime, html, json, os, re, sys, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paginas_conteudo import PAGINAS, CONFERIDO_EM, CONFERIDO_DESDE  # noqa: E402

BASE = 'https://origemconsultoriaambiental.netlify.app'
VERSAO = '20261130'          # muda quando CSS/JS mudam (força o navegador a buscar de novo)
WHATSAPP = '5521999972926'
EMAIL = 'origemconsultoriaambiental@gmail.com'
EMPRESA = 'Origem Consultoria Ambiental'
SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')


def wa(msg):
    return 'https://wa.me/' + WHATSAPP + '?text=' + urllib.parse.quote(msg, safe='')


def botao_wa(msg, rotulo, classe='btn btn-wa'):
    return ('<a class="%s js-wa" data-msg="%s" href="%s" target="_blank" rel="noopener">'
            '<svg aria-hidden="true" viewBox="0 0 24 24" class="ic"><use href="#ic-wa"/></svg> %s</a>'
            % (classe, html.escape(msg), html.escape(wa(msg)), rotulo))


def ld(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


PROVEDOR = {'@type': 'Organization', 'name': EMPRESA, 'url': BASE + '/', 'telephone': '+55-21-99997-2926',
            'email': EMAIL, 'areaServed': {'@type': 'State', 'name': 'Rio de Janeiro'}}

# Ícone do WhatsApp e quadro de prazos: copiados da página inicial a cada geração (uma fonte só, sem cópia à mão).
with open(os.path.join(SITE, 'index.html'), encoding='utf-8') as _f:
    _HOME = _f.read()
_m = re.search(r'<symbol id="ic-wa"[\s\S]*?</symbol>', _HOME)
if not _m:
    sys.exit('ERRO: ícone ic-wa não encontrado em site/index.html')
SIMBOLO_WA = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + _m.group(0) + '</svg>'
_m = re.search(r'id="prazos"[\s\S]*?(<div class="tabela-wrap">\s*<table class="tabela">[\s\S]*?</table>\s*</div>)', _HOME)
if not _m:
    sys.exit('ERRO: quadro de prazos (id="prazos") não encontrado em site/index.html')
TABELA_PRAZOS = re.sub(r'\n\s*', '\n', _m.group(1))


def pagina(p):
    url = BASE + '/' + p['arquivo']
    grafo = [{'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': BASE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': p['migalha'], 'item': url}]}]
    if p.get('servico'):
        grafo.append({'@type': 'Service', 'name': p['servico'], 'serviceType': p['servico'], 'url': url,
                      'areaServed': {'@type': 'State', 'name': 'Rio de Janeiro'}, 'provider': PROVEDOR})
    if p.get('faq'):
        grafo.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in p['faq']]})
    resumo = ''
    if p.get('resumo'):
        resumo = ('<aside class="pg-resumo revela" aria-label="Em resumo"><h2>Em resumo</h2><ul>' +
                  ''.join('<li><b>%s</b><span>%s<small>%s</small></span></li>' % (n, t, f) for n, t, f in p['resumo']) + '</ul></aside>')
    faq = ''
    if p.get('faq'):
        faq = '<h2>Perguntas frequentes</h2>' + ''.join('<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), html.escape(r)) for q, r in p['faq'])
    fontes = ''.join('<li>%s</li>' % f for f in p['fontes'])
    corpo = p['corpo'].replace('{{TABELA_PRAZOS}}', TABELA_PRAZOS)
    menu = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == p['arquivo'] else '', t) for h, t in [
        ('licenciamento-ambiental-rj.html', 'Licenciamento'), ('renovacao-de-licenca-ambiental.html', 'Renovação'),
        ('auto-de-infracao-ambiental.html', 'Autos e recursos'), ('./#contato', 'Contato')])
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/origem-selo.webp" type="image/webp" sizes="96x96">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#1F3B2E">
<title>{html.escape(p['titulo'])}</title>
<meta name="description" content="{html.escape(p['descricao'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{EMPRESA}">
<meta property="og:title" content="{html.escape(p['h1'])}">
<meta property="og:description" content="{html.escape(p['descricao'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/origem-logo-og.jpg">
{'<meta name="robots" content="noindex">' if p.get('noindex') else ''}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&family=Lato:wght@300;400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v=20261108">
<link rel="stylesheet" href="assets/paginas.css?v={VERSAO}">
<script type="application/ld+json">{ld({'@context': 'https://schema.org', '@graph': grafo})}</script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <div class="wrap topo-in">
    <a class="marca" href="./" aria-label="{EMPRESA}, início"><img class="marca-img" src="assets/origem-selo.webp" srcset="assets/origem-selo@2x.webp 2x" alt="" width="44" height="44"><span class="marca-txt"><span class="marca-nome">ORIGEM</span><span class="marca-sub">Consultoria Ambiental</span></span></a>
    <nav class="menu" aria-label="Principal">{menu}</nav>
    {botao_wa(p['msg'], 'WhatsApp', 'btn btn-wa btn-sm pg-topo-wa')}
  </div>
</header>

<main id="conteudo">
<section class="pg-cab">
  <div class="wrap pg-cab-in">
    <div>
      <p class="migalha"><a href="./">Início</a> › {html.escape(p['migalha'])}</p>
      <p class="sobre">{p['sobre']}</p>
      <h1>{p['h1']}</h1>
      <p class="lead">{p['lead']}</p>
      <div class="pg-cta-topo">{botao_wa(p['msg'], p.get('rotulo', 'Solicitar avaliação'))}<a class="btn btn-linha" href="mailto:{EMAIL}">Enviar e-mail</a></div>
    </div>
    {resumo}
  </div>
</section>

<section class="pg-corpo">
  <div class="wrap pg-texto">
{corpo}
{faq}
  </div>
</section>

<section class="pg-cta" id="fale">
  <div class="wrap pg-cta-in">
    <div>
      <h2>{p.get('cta_tit', 'Avaliação inicial e proposta sem compromisso')}</h2>
      <p>{p.get('cta_txt', 'Envie o CNPJ, a atividade e o município. Indicamos o caminho técnico, os documentos necessários e o prazo estimado.')}</p>
      <small>Atendimento a empresas em todo o Estado do Rio de Janeiro.</small>
    </div>
    <div class="pg-cta-bts">{botao_wa(p['msg'], 'Falar pelo WhatsApp')}<a class="btn btn-linha" href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
</section>

<section class="pg-fontes">
  <div class="wrap pg-texto">
    <h2>Fontes</h2>
    <ul class="fontes">{fontes}</ul>
    <p class="nota">Normas conferidas entre {CONFERIDO_DESDE} e {CONFERIDO_EM}. Conteúdo informativo: não substitui a análise do caso concreto nem a orientação jurídica, quando necessária.</p>
  </div>
</section>
</main>

<footer class="rodape">
  <div class="wrap rodape-in">
    <div>
      <img class="rodape-logo" src="assets/origem-logo-p.webp" alt="{EMPRESA}" width="140" height="140" loading="lazy">
      <p>Engenharia e consultoria ambiental no Estado do Rio de Janeiro: licenciamento, renovação de licenças, regularização, laudos, defesa técnica e recursos administrativos.</p>
      <p class="pequeno" id="crea-rodape" hidden></p>
    </div>
    <div>
      <p><strong>WhatsApp:</strong> <span id="tel-rodape">(21) 99997-2926</span></p>
      <p><strong>E-mail:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <ul class="rodape-links">
        <li><a href="licenciamento-ambiental-rj.html">Licenciamento no RJ</a></li>
        <li><a href="renovacao-de-licenca-ambiental.html">Renovação de licença</a></li>
        <li><a href="licenca-de-operacao-corretiva.html">Regularização (LOC)</a></li>
        <li><a href="ctf-rapp-ibama.html">CTF e RAPP</a></li>
        <li><a href="auto-de-infracao-ambiental.html">Autos de infração</a></li>
        <li><a href="parceiros.html">Parceiros</a></li>
        <li><a href="privacidade.html">Privacidade</a></li>
      </ul>
      <p class="pequeno">As informações deste site são gerais e não substituem a análise do caso concreto. Tratamento de dados conforme a LGPD (Lei 13.709/2018).</p>
    </div>
  </div>
</footer>

<a class="wa-flutua js-wa" data-msg="{html.escape(p['msg'])}" href="{html.escape(wa(p['msg']))}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp"><svg aria-hidden="true" viewBox="0 0 24 24"><use href="#ic-wa"/></svg></a>
{SIMBOLO_WA}
<script src="assets/config.js?v={VERSAO}"></script>
<script src="assets/app.js?v={VERSAO}"></script>
<script src="assets/medicao.js?v={VERSAO}"></script>
{p.get('script', '')}
</body>
</html>
'''


def lastmod_anteriores():
    """Datas do sitemap.xml atual, por endereço (para só mudar a data da página que mudou de verdade)."""
    try:
        with open(os.path.join(SITE, 'sitemap.xml'), encoding='utf-8') as f:
            return dict(re.findall(r'<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>', f.read()))
    except OSError:
        return {}


def main():
    hoje = datetime.date.today().isoformat()
    antes, datas = lastmod_anteriores(), {}
    for p in PAGINAS:
        destino = os.path.join(SITE, p['arquivo'])
        novo = pagina(p).replace('\n\n\n', '\n\n')
        try:
            with open(destino, encoding='utf-8') as f:
                igual = f.read() == novo
        except OSError:
            igual = False
        loc = '%s/%s' % (BASE, p['arquivo'])
        # lastmod verdadeiro: a data só muda quando o HTML gerado muda (revisão de 30/11/2026)
        datas[p['arquivo']] = antes.get(loc, hoje) if igual else hoje
        if not igual:
            with open(destino, 'w', encoding='utf-8', newline='\n') as f:
                f.write(novo)
        print('ok' if not igual else 'igual', p['arquivo'])
    # A página inicial (index.html) não é gerada aqui: vai sem lastmod, para não informar data falsa.
    urls = [('', '1.0')] + [(p['arquivo'], p.get('prioridade', '0.7')) for p in PAGINAS if not p.get('noindex')]
    with open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u, pr in urls:
            lm = datas.get(u)
            f.write('  <url><loc>%s/%s</loc>%s<priority>%s</priority></url>\n' % (BASE, u, '<lastmod>%s</lastmod>' % lm if lm else '', pr))
        f.write('</urlset>\n')
    with open(os.path.join(SITE, 'robots.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('User-agent: *\nAllow: /\nDisallow: /area-restrita/\n\nSitemap: %s/sitemap.xml\n' % BASE)
    print('ok sitemap.xml, robots.txt')


if __name__ == '__main__':
    main()
