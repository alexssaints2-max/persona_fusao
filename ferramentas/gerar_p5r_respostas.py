"""Gera as páginas de respostas dos Confidants do Persona 5 Royal: python3 ferramentas/gerar_p5r_respostas.py
Rode depois de gerar_p5r.py (usa a lista de Confidants como base de cabeçalho e rodapé)."""
import html, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
from p5r_confidants import CONFIDANTS  # noqa: E402
from p5r_respostas import RESPOSTAS  # noqa: E402
e = html.escape
SITE = os.path.join(RAIZ, 'site')
BASE = os.path.join(SITE, 'persona-5-royal', 'confidants')
FONTES = [('RPG Site', 'https://www.rpgsite.net/feature/5479-persona-5-social-stats-guide-how-to-raise-knowledge-guts-proficiency-kindness-and-charm'),
          ('ClutchPoints', 'https://clutchpoints.com/gaming/ryuji-sakamoto-confidant-guide')]
# Atenção: rode gerar_p5r.py antes deste script.


def momento(m):
    if m.get('livre'):
        cls = 'momento nota requisito' if m.get('req') else 'momento nota'
        return f'      <li class="{cls}">{e(m["situacao"])}</li>'
    out = ['      <li class="momento">']
    if m['lig']:
        out.append('        <p class="aula-data">Ligação (só no Royal)</p>')
    if m['fala']:
        out.append(f'        <p class="fala" lang="en">“{e(m["fala"])}”</p>')
        out.append(f'        <p class="fala-pt">{e(m["fala_pt"])}</p>')
    else:
        out.append(f'        <p class="aula-pergunta">{e(m["fala_pt"])}</p>')
    if m['escolha']:
        out.append('        <ul class="escolhas">')
        for en, pt, efeito in m['escolha']:
            out.append(f'          <li><span class="resp" lang="en">{e(en)}</span> <span class="resp-pt">({e(pt)})</span> <span class="efeito">{e(efeito)}</span></li>')
        out.append('        </ul>')
    else:
        out.append(f'        <p class="resposta"><span class="resp" lang="en">{e(m["resp"])}</span> <span class="pts">+{m["pts"]}</span></p>')
        out.append(f'        <p class="resp-pt">{e(m["resp_pt"])}</p>')
        if m['alt']:
            out.append(f'        <p class="obs">{e(m["alt"])}</p>')
    out.append('      </li>')
    return '\n'.join(out)


def main():
    lista = open(os.path.join(BASE, 'index.html'), encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    feitos = [c for c in CONFIDANTS if c['slug'] in RESPOSTAS]
    for p in feitos:
        d = RESPOSTAS[p['slug']]
        titulo = f'{p["nome"]} Confidant no Persona 5 Royal: respostas rank a rank (answers) — Sala de Veludo'
        desc = (f'Respostas do Confidant de {p["nome"]} ({p["arcana"]}, {p["arcana_en"]}) no Persona 5 Royal: a melhor resposta de cada rank, '
                f'com os pontos, tradução em português, dias, locais e recompensa.')
        c = re.sub(r'<title>.*?</title>', f'<title>{e(titulo)}</title>', cab)
        c = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(desc)}">', c)
        c = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(p["nome"])}: respostas do Confidant">', c)
        info = [('Como começa', d['inicio']), ('Dias', d['dias']), ('Onde encontrar', d['local']), ('Rank 10', d['recompensa'])]
        if d.get('romance'):
            info.append(('Romance', d['romance']))
        linhas = '\n'.join(f'      <tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in info)
        alerta = f'  <div class="aviso"><span class="selo">Atenção</span><span>{e(d["alerta"])}</span></div>\n' if d.get('alerta') else ''
        partes, spoiler = [], []
        for item in d['ranks']:
            n, ms = item[0], item[1]
            titulo_rank = f'Rank {n}' if n[0].isdigit() else n
            bloco = f'  <section class="rank">\n    <h2>{e(titulo_rank)}</h2>\n    <ul class="momentos">\n' + '\n'.join(momento(m) for m in ms) + '\n    </ul>\n  </section>'
            (spoiler if len(item) > 2 else partes).append(bloco)
        if spoiler:
            partes.append('  <details class="spoiler">\n    <summary>Mostrar os ranks do terceiro semestre (contém spoilers)</summary>\n' + '\n'.join(spoiler) + '\n  </details>')
        ranks = '\n'.join(partes)
        frente = f'<img src="/img/cartas-p5r/{p["slug"]}.webp" alt="Carta {e(p["arcana_en"])} do Persona 5 Royal" width="160" loading="lazy">'
        verso = f'<img src="/img/retratos-p5r/{p["slug"]}.webp" alt="{e(p["nome"])}" loading="lazy">'
        flip = (f'<div class="sl-topo-carta"><button class="flip tem-retrato" type="button" aria-pressed="false" aria-label="Virar a carta e ver {e(p["nome"])}">'
                f'<span class="flip-interno"><span class="flip-face flip-frente">{frente}</span><span class="flip-face flip-verso">{verso}</span></span></button>'
                f'<span class="flip-dica">Toque na carta para virar</span></div>')
        outros = ' · '.join(f'<a href="/persona-5-royal/confidants/{o["slug"]}/">{e(o["nome"])}</a>' for o in feitos if o['slug'] != p['slug'])
        fontes = '\n'.join(f'    <li><a href="{u}" rel="nofollow noopener" target="_blank">{e(n)}</a></li>' for n, u in FONTES)
        corpo = f'''<main class="conteudo artigo pagina-sl">
  <p class="trilha"><a href="/persona-5-royal/confidants/">Confidants do Persona 5 Royal</a> › {e(p["nome"])}</p>
  <div class="sl-topo">
    {flip}
    <div>
      <p class="chapeu">{e(p["numero"])} · {e(p["arcana"])} ({e(p["arcana_en"])})</p>
      <h1>{e(p["nome"])}: respostas do Confidant</h1>
      <p class="lead">A melhor resposta de cada rank, com os pontos que ela dá. As falas e as respostas aparecem em inglês, como no jogo original, com a tradução em português embaixo, para quem joga com o mod de legendas em português ou tem dificuldade com o inglês das ruas.</p>
    </div>
  </div>
  <div class="tabela-caixa">
  <table>
    <tbody>
{linhas}
    </tbody>
  </table>
  </div>
{alerta}  <p class="dica"><strong>Dica:</strong> leve uma Persona da arcana {e(p["arcana"])} ({e(p["arcana_en"])}) nos encontros. Os pontos desta página contam com isso. As ligações só existem no Royal e acontecem à noite, depois de alguns encontros. Em muitos encontros aparecem outras perguntas além das listadas aqui: nelas, qualquer resposta serve, porque não mudam os pontos.</p>
{ranks}
  <h2>Outros Confidants com respostas</h2>
  <p class="outros">{outros or 'Em breve.'}</p>
  <h2>Fontes</h2>
  <p>Respostas e pontos conferidos em mais de uma fonte. As respostas são do jogo; as traduções são da Sala de Veludo.</p>
  <ul class="fontes">
{fontes}
  </ul>
</main>
<script src="/carta.js" defer></script>
'''
        os.makedirs(os.path.join(BASE, p['slug']), exist_ok=True)
        open(os.path.join(BASE, p['slug'], 'index.html'), 'w', encoding='utf-8').write(c + corpo + rodape)
    # liga as páginas na lista e no sitemap
    t = open(os.path.join(BASE, 'index.html'), encoding='utf-8').read()
    for p in feitos:
        bloco = re.search(r'(<article class="sl" id="' + p['slug'] + r'">.*?)(\n      </div>\n    </article>)', t, re.S)
        if bloco and 'sl-link' not in bloco.group(1):
            t = t.replace(bloco.group(0), bloco.group(1) + f'\n        <p class="sl-link"><a href="/persona-5-royal/confidants/{p["slug"]}/">Ver as respostas rank a rank</a></p>' + bloco.group(2))
    open(os.path.join(BASE, 'index.html'), 'w', encoding='utf-8').write(t)
    sm = os.path.join(SITE, 'sitemap.xml'); s = open(sm).read()
    for p in feitos:
        u = f'https://saladeveludo.com.br/persona-5-royal/confidants/{p["slug"]}/'
        if u not in s:
            s = s.replace('</urlset>', f'  <url><loc>{u}</loc></url>\n</urlset>')
    open(sm, 'w').write(s)
    print('Páginas:', ', '.join(p['slug'] for p in feitos))


if __name__ == '__main__':
    main()
