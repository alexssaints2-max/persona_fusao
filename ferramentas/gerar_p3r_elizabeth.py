"""Gera a página dos pedidos da Elizabeth (P3R): python3 ferramentas/gerar_p3r_elizabeth.py (depois de gerar_p3r.py)"""
import html, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
from p3r_elizabeth import P, NOMES_PT  # noqa: E402
e = html.escape


def item(rec):
    t = e(rec)
    nomes = dict(NOMES_PT)
    for m in re.finditer(r"([A-Z][a-z]+) Gem\b", rec):
        nomes.setdefault(m.group(0), f'Gema de {m.group(1).lower()}')
    for en, pt in nomes.items():
        if en in rec:
            t = t.replace(e(en), f'{e(pt)} <span class="en" lang="en">({e(en)})</span>', 1)
            break
    return t

GRUPOS = [('maio', 'A partir de 10 de maio', range(1, 18)), ('junho', 'A partir de 13 de junho', range(18, 30)),
          ('julho', 'A partir de 9 de julho', range(30, 51)), ('agosto', 'A partir de 8 de agosto', range(51, 65)),
          ('setembro', 'A partir de 10 de setembro', range(65, 73)), ('outubro', 'A partir de 6 de outubro', range(73, 84)),
          ('novembro', 'A partir de novembro', range(84, 98)), ('final', 'Os últimos pedidos', range(98, 102))]


def main():
    lista = open(os.path.join(SITE, 'persona-3-reload', 'social-links', 'index.html'), encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    cab = re.sub(r'<title>.*?</title>', '<title>Persona 3 Reload: todos os pedidos da Elizabeth (requests) em português — Sala de Veludo</title>', cab)
    cab = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Os 101 pedidos (requests) da Elizabeth no Persona 3 Reload em português: como cumprir cada um, quando liberam, prazos dos que podem ser perdidos e recompensas.">', cab)
    cab = re.sub(r'<meta property="og:title" content=".*?">', '<meta property="og:title" content="Persona 3 Reload: os pedidos da Elizabeth">', cab)
    d = {p[0]: p for p in P}
    perdiveis = [p for p in P if p[5]]
    resumo = ', '.join(f'<a href="#pedido-{p[0]}">nº {p[0]}</a> (até {e(p[5])})' for p in perdiveis)
    indice = ' · '.join(f'<a href="#{s}">{e(t)}</a>' for s, t, _ in GRUPOS)
    blocos = []
    for slug, titulo, faixa in GRUPOS:
        linhas = []
        for n in faixa:
            _, en, pt, como, libera, prazo, rec = d[n]
            cls = ' class="perdivel"' if prazo else ''
            pz = f'<strong>até {e(prazo)}</strong>' if prazo else 'sem prazo'
            linhas.append(f'      <tr id="pedido-{n}"{cls}><td>{n}</td><td><strong>{e(pt)}</strong><br><span class="en" lang="en">{e(en)}</span></td><td>{e(como)}<br><span class="libera">Libera: {e(libera)}</span></td><td>{pz}</td><td>{item(rec)}</td></tr>')
        blocos.append(f'''  <h2 id="{slug}">{e(titulo)}</h2>
  <div class="tabela-caixa">
  <table class="tabela-pedidos">
    <thead><tr><th scope="col">Nº</th><th scope="col">Pedido</th><th scope="col">Como cumprir</th><th scope="col">Prazo</th><th scope="col">Recompensa</th></tr></thead>
    <tbody>
{chr(10).join(linhas)}
    </tbody>
  </table>
  </div>''')
    corpo = f'''<main class="conteudo artigo">
  <p class="trilha"><a href="/persona-3-reload/">Persona 3 Reload</a> › Pedidos da Elizabeth</p>
  <p class="chapeu">Persona 3 Reload</p>
  <h1>Os pedidos da Elizabeth</h1>
  <p class="lead">Os 101 pedidos (requests) que a Elizabeth faz na Velvet Room: como cumprir cada um, quando ele libera, o prazo dos que podem ser perdidos e a recompensa.</p>
  <div class="aviso"><span class="selo">Atenção</span><span>Os pedidos com prazo somem se você não entregar a tempo. Eles estão destacados nas tabelas: {resumo}.</span></div>
  <p class="dica"><strong>Como funciona:</strong> os pedidos começam na noite de 10 de maio, depois da luta contra a Priestess. Fale com a Elizabeth na Velvet Room para aceitar. Dá para aceitar vários de uma vez, e muitos só aparecem depois que você entrega o anterior. A maioria é no Tártaro, mas vários pedem itens dos colegas do dormitório: fale com eles à noite. Os itens aparecem com o nome oficial em português e, entre parênteses, o nome em inglês. Os que ainda estão só em inglês são os que ainda não confirmamos na versão em português. Os títulos dos pedidos em português são tradução da Sala de Veludo e podem estar um pouco diferentes do jogo.</p>
  <p class="outros"><strong>Ir para:</strong> {indice}</p>
{chr(10).join(blocos)}
  <p>Para os pedidos de fusão, use a <a href="/calculadora/pt-br/p3r/personas">calculadora de fusão do P3R</a>.</p>
  <h2>Fontes</h2>
  <p>Informações conferidas em mais de uma fonte. Os textos em português são da Sala de Veludo.</p>
  <ul class="fontes">
    <li><a href="https://www.powerpyx.com/persona-3-reload-elizabeth-request-guide/" rel="nofollow noopener" target="_blank">PowerPyx</a></li>
    <li><a href="https://www.rpgsite.net/guide/15324-persona-3-reload-elizabeth-requests-guide-solutions-rewards-for-every-quest" rel="nofollow noopener" target="_blank">RPG Site</a></li>
  </ul>
</main>
'''
    os.makedirs(os.path.join(SITE, 'persona-3-reload', 'pedidos-da-elizabeth'), exist_ok=True)
    open(os.path.join(SITE, 'persona-3-reload', 'pedidos-da-elizabeth', 'index.html'), 'w', encoding='utf-8').write(cab + corpo + rodape)
    sm = os.path.join(SITE, 'sitemap.xml'); s = open(sm).read()
    u = 'https://saladeveludo.com.br/persona-3-reload/pedidos-da-elizabeth/'
    if u not in s:
        open(sm, 'w').write(s.replace('</urlset>', f'  <url><loc>{u}</loc></url>\n</urlset>'))
    print(len(P), 'pedidos;', len(perdiveis), 'com prazo')


if __name__ == '__main__':
    main()
