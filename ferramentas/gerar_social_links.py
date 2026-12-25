"""Gera as páginas de respostas dos Social Links do Persona 4 Golden.

Uso: python3 ferramentas/gerar_social_links.py
Lê dados/p4g_social_links.py e escreve site/persona-4-golden/social-links/<personagem>/index.html,
liga cada página na lista de Social Links e atualiza o sitemap.
"""
import html
import os
import re
import sys
from datetime import date

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
from p4g_social_links import PERSONAGENS as P1  # noqa: E402
from p4g_social_links_2 import PERSONAGENS_2 as P2  # noqa: E402

from p4g_especiais import ESPECIAIS  # noqa: E402

PERSONAGENS = P1 + P2

SITE = os.path.join(RAIZ, 'site')
LISTA = os.path.join(SITE, 'persona-4-golden', 'social-links', 'index.html')
HOJE = date.today().isoformat()
FONTES = [
    ('RPG Site', 'https://www.rpgsite.net/feature/9850-persona-4-golden-social-link-guide-dialogue-options-love-interests-and-full-s-link-walkthroughs'),
    ('ClutchPoints', 'https://clutchpoints.com/gaming/chie-satonaka-chariot-social-link-guide'),
    ('GameRiv', 'https://gameriv.com/persona-4-golden-max-rank-all-social-links/'),
    ('Final Weapon', 'https://finalweapon.net/2023/01/18/persona-4-golden-p4g-chie-chariot-social-link-guide'),
]
SEM_FALA = ('All choices', 'Other choices')

e = html.escape


def carta_html(slug, nome, largura):
    arq = os.path.join(SITE, 'img', 'cartas', f'{slug}-240.webp')
    if not os.path.exists(arq):
        return ''
    alt = f'Carta de tarô da arcana de {nome}'
    return (f'<img src="/img/cartas/{slug}-240.webp" srcset="/img/cartas/{slug}-240.webp 240w, '
            f'/img/cartas/{slug}-480.webp 480w" sizes="{largura}px" alt="{e(alt)}" width="{largura}" loading="lazy">')


def flip_html(p, carta):
    if not carta:
        return ''
    retrato = os.path.join(SITE, 'img', 'retratos', f'{p["slug"]}.webp')
    if os.path.exists(retrato):
        verso = f'<img src="/img/retratos/{p["slug"]}.webp" alt="{e(p["nome"])}" loading="lazy">'
        classe = ' tem-retrato'
    else:
        verso = f'<span class="flip-nome">{e(p["nome"])}</span><span class="flip-arcana">{e(p["arcana"])}</span>'
        classe = ''
    return (f'<div class="sl-topo-carta"><button class="flip{classe}" type="button" aria-pressed="false" '
            f'aria-label="Virar a carta e ver {e(p["nome"])}"><span class="flip-interno">'
            f'<span class="flip-face flip-frente">{carta}</span><span class="flip-face flip-verso">{verso}</span>'
            f'</span></button><span class="flip-dica">Toque na carta para virar</span></div>')


def momento_html(mo):
    if mo['fala'] in SEM_FALA:
        return f'      <li class="momento nota">{e(mo["obs"] or "Qualquer resposta serve.")}</li>'
    partes = ['      <li class="momento">',
              f'        <p class="fala" lang="en">“{e(mo["fala"])}”</p>',
              f'        <p class="fala-pt">{e(mo["fala_pt"])}</p>']
    if mo['escolha']:
        partes.append('        <ul class="escolhas">')
        for en, pt, efeito in mo['escolha']:
            partes.append(f'          <li><span class="resp" lang="en">{e(en)}</span> <span class="resp-pt">({e(pt)})</span> <span class="efeito">{e(efeito)}</span></li>')
        partes.append('        </ul>')
    elif mo['resp'] is None:
        partes.append('        <p class="resposta qualquer">Qualquer resposta serve.</p>')
    else:
        pts = f'<span class="pts">+{mo["pts"]}</span>' if mo['pts'] else ''
        partes.append(f'        <p class="resposta"><span class="resp" lang="en">{e(mo["resp"])}</span> {pts}</p>')
        partes.append(f'        <p class="resp-pt">{e(mo["resp_pt"])}</p>')
    if mo['obs'] and mo['fala'] not in SEM_FALA:
        partes.append(f'        <p class="obs">{e(mo["obs"])}</p>')
    partes.append('      </li>')
    return '\n'.join(partes)


def pagina(p, cab, rodape, todos):
    titulo = f'{p["nome"]} Social Link no Persona 4 Golden: respostas rank a rank (answers) — Sala de Veludo'
    desc = (f'Respostas do Social Link de {p["nome"]} ({p["arcana"]}, {p["arcana_en"]}) no Persona 4 Golden: '
            f'a melhor resposta de cada rank com os pontos, tradução em português, dias, locais e romance.')
    c = re.sub(r'<title>.*?</title>', f'<title>{e(titulo)}</title>', cab)
    c = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(desc)}">', c)
    c = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(p["nome"])}: respostas do Social Link">', c)
    info = [('Como começa', p['inicio']), ('Dias', p['dias']), ('Onde encontrar', p['local']), ('Rank 10', p['recompensa'])]
    if p.get('romance'):
        info.append(('Romance', p['romance_nota']))
    linhas = '\n'.join(f'      <tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in info)
    alerta = f'  <div class="aviso"><span class="selo">Atenção</span><span>{e(p["alerta"])}</span></div>\n' if p.get('alerta') else ''
    ranks = []
    rotas = p.get('rotas') or [(None, p['ranks'])]
    if p.get('rotas'):
        nomes = ' ou '.join(f'<a href="#rota-{i}">{e(r[0])}</a>' for i, r in enumerate(rotas))
        ranks.append(f'  <p class="rotas-indice">Este Social Link tem duas rotas, conforme o clube que você escolhe: {nomes}.</p>')
    for i, (rota, lista_ranks) in enumerate(rotas):
        nivel = 'h3' if rota else 'h2'
        if rota:
            ranks.append(f'  <h2 class="rota" id="rota-{i}">{e(rota)}</h2>')
        for nome, momentos in lista_ranks:
            ranks.append(f'  <section class="rank">\n    <{nivel}>Rank {e(nome)}</{nivel}>\n    <ul class="momentos">\n'
                         + '\n'.join(momento_html(mo) for mo in momentos) + '\n    </ul>\n  </section>')
    outros = ' · '.join(f'<a href="/persona-4-golden/social-links/{o["slug"]}/">{e(o["nome"])}</a>' for o in todos if o['slug'] != p['slug'])
    fontes = '\n'.join(f'    <li><a href="{u}" rel="nofollow noopener" target="_blank">{e(n)}</a></li>' for n, u in FONTES)
    carta = carta_html(p['slug'], p['nome'], 160)
    corpo = f'''<main class="conteudo artigo pagina-sl">
  <p class="trilha"><a href="/persona-4-golden/social-links/">Social Links do Persona 4 Golden</a> › {e(p["nome"])}</p>
  <div class="sl-topo">
    {flip_html(p, carta)}
    <div>
      <p class="chapeu">{e(p["numero"])} · {e(p["arcana"])} ({e(p["arcana_en"])})</p>
      <h1>{e(p["nome"])}: respostas do Social Link</h1>
      <p class="lead">A melhor resposta de cada rank, com os pontos que ela dá. As falas aparecem em inglês, como no jogo, com a tradução embaixo.</p>
    </div>
  </div>
  <div class="tabela-caixa">
  <table>
    <tbody>
{linhas}
    </tbody>
  </table>
  </div>
{alerta}  <p class="dica"><strong>Dica:</strong> leve uma Persona da arcana {e(p["arcana"])} ({e(p["arcana_en"])}) nos encontros deste Social Link. Os pontos desta página contam com isso; sem ela, você ganha menos.</p>
{chr(10).join(ranks)}
  <h2>Outros Social Links</h2>
  <p class="outros">{outros}</p>
  <h2>Fontes</h2>
  <p>Respostas e pontos conferidos em mais de uma fonte. As falas são do jogo; as traduções são da Sala de Veludo.</p>
  <ul class="fontes">
{fontes}
  </ul>
</main>
<script src="/carta.js" defer></script>
'''
    return c + corpo + rodape


def pagina_especial(p, cab, rodape, todos):
    c = re.sub(r'<title>.*?</title>', f'<title>{e(p["titulo"])} — Sala de Veludo</title>', cab)
    c = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(p["desc"])}">', c)
    c = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(p["nome"])}: Social Link">', c)
    quem = '\n'.join(f'  <p>{e(x)}</p>' for x in p['quem'])
    linhas = '\n'.join(f'      <tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in p['info'])
    cabt = ''.join(f'<th scope="col">{e(x)}</th>' for x in p['tabela_cab'])
    tab = '\n'.join('      <tr>' + ''.join(f'<td>{e(x)}</td>' for x in r) + '</tr>' for r in p['tabela'])
    outros = ' · '.join(f'<a href="/persona-4-golden/social-links/{o["slug"]}/">{e(o["nome"])}</a>' for o in todos if o['slug'] != p['slug'])
    fontes = '\n'.join(f'    <li><a href="{u}" rel="nofollow noopener" target="_blank">{e(n)}</a></li>' for n, u in p['fontes'])
    carta = carta_html(p['slug'], p['nome'], 160)
    corpo = f'''<main class="conteudo artigo pagina-sl">
  <p class="trilha"><a href="/persona-4-golden/social-links/">Social Links do Persona 4 Golden</a> › {e(p["nome"])}</p>
  <div class="sl-topo">
    {flip_html(p, carta)}
    <div>
      <p class="chapeu">{e(p["numero"])} · {e(p["arcana"])} ({e(p["arcana_en"])})</p>
      <h1>{e(p["nome"])}: Social Link</h1>
      <p class="lead">{e(p["lead"])}</p>
    </div>
  </div>
  <h2>Quem é</h2>
{quem}
  <div class="tabela-caixa">
  <table>
    <tbody>
{linhas}
    </tbody>
  </table>
  </div>
  <div class="aviso"><span class="selo">{e(p.get("selo", "Atenção"))}</span><span>{e(p["alerta"])}</span></div>
  <h2>{e(p["tabela_titulo"])}</h2>
  <div class="tabela-caixa">
  <table class="tabela-ranks">
    <thead><tr>{cabt}</tr></thead>
    <tbody>
{tab}
    </tbody>
  </table>
  </div>
  <p class="dica"><strong>Dica:</strong> {e(p["dica"])}</p>
  <h2>Outros Social Links</h2>
  <p class="outros">{outros}</p>
  <h2>Fontes</h2>
  <ul class="fontes">
{fontes}
  </ul>
</main>
<script src="/carta.js" defer></script>
'''
    return c + corpo + rodape


def main():
    lista = open(LISTA, encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    for x in ESPECIAIS:
        x['especial'] = True
    TODOS = PERSONAGENS + ESPECIAIS
    for p in TODOS:
        pasta = os.path.join(SITE, 'persona-4-golden', 'social-links', p['slug'])
        os.makedirs(pasta, exist_ok=True)
        with open(os.path.join(pasta, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(pagina_especial(p, cab, rodape, TODOS) if p.get('especial') else pagina(p, cab, rodape, TODOS))
        # liga a página na lista
        padrao = re.compile(r'(<article class="sl" id="' + re.escape(p['slug']) + r'">.*?<p class="sl-como">.*?</p>)(\s*<p class="sl-link">.*?</p>)?', re.S)
        texto = 'Ver a página do personagem' if p.get('especial') else 'Ver as respostas rank a rank'
        link = f'\n        <p class="sl-link"><a href="/persona-4-golden/social-links/{p["slug"]}/">{texto}</a></p>'
        lista, n = padrao.subn(lambda m: m.group(1) + link, lista)
        assert n == 1, p['slug']
    lista = lista.replace('<span>As melhores respostas de cada rank, personagem por personagem, entram nesta página.</span>',
                          '<span>As respostas rank a rank estão chegando aos poucos. Os personagens com o link "Ver as respostas rank a rank" já estão prontos.</span>')
    open(LISTA, 'w', encoding='utf-8').write(lista)
    # cartas da página inicial levam direto às respostas
    ini_arq = os.path.join(SITE, 'persona-4-golden', 'index.html')
    ini = open(ini_arq, encoding='utf-8').read()
    for p in TODOS:
        ini = ini.replace(f'href="/persona-4-golden/social-links/#{p["slug"]}"', f'href="/persona-4-golden/social-links/{p["slug"]}/"')
    open(ini_arq, 'w', encoding='utf-8').write(ini)
    # sitemap
    sm_arq = os.path.join(SITE, 'sitemap.xml')
    sm = open(sm_arq, encoding='utf-8').read()
    for p in TODOS:
        url = f'https://saladeveludo.com.br/persona-4-golden/social-links/{p["slug"]}/'
        if url not in sm:
            sm = sm.replace('</urlset>', f'  <url><loc>{url}</loc><lastmod>{HOJE}</lastmod></url>\n</urlset>')
    open(sm_arq, 'w', encoding='utf-8').write(sm)
    print('Páginas geradas:', ', '.join(p['slug'] for p in TODOS))


if __name__ == '__main__':
    main()
