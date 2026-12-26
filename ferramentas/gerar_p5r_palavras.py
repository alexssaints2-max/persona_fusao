"""Gera a página de palavras cruzadas do P5R: python3 ferramentas/gerar_p5r_palavras.py"""
import html, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
from p5r_palavras import PALAVRAS  # noqa: E402
e = html.escape


def main():
    lista = open(os.path.join(SITE, 'persona-5-royal', 'confidants', 'index.html'), encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    cab = re.sub(r'<title>.*?</title>', '<title>Persona 5 Royal: todas as respostas das palavras cruzadas (crossword) em inglês e em português — Sala de Veludo</title>', cab)
    cab = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="As 38 respostas das palavras cruzadas do Persona 5 Royal, com a data de cada uma, a resposta em inglês e a resposta na tradução em português.">', cab)
    cab = re.sub(r'<meta property="og:title" content=".*?">', '<meta property="og:title" content="Persona 5 Royal: respostas das palavras cruzadas">', cab)
    linhas = '\n'.join(f'      <tr><td>{n}</td><td>{d}</td><td>{e(dica)}</td><td lang="en"><strong>{en}</strong></td><td><strong>{e(pt)}</strong></td></tr>'
                       for n, (d, en, dica, pt) in enumerate(PALAVRAS, 1))
    corpo = f'''<main class="conteudo artigo">
  <p class="trilha"><a href="/persona-5-royal/">Persona 5 Royal</a> › Palavras cruzadas</p>
  <p class="chapeu">Persona 5 Royal</p>
  <h1>Respostas das palavras cruzadas</h1>
  <p class="lead">As 38 palavras cruzadas do Persona 5 Royal, com a data em que cada uma aparece, a resposta no jogo em inglês e a resposta na tradução em português.</p>
  <div class="aviso"><span class="selo">Atenção</span><span>Joga com a tradução em português? Use a coluna <strong>Em português</strong>. A resposta traduzida quase nunca é a tradução direta do inglês, e por isso as listas em inglês "não batem" para quem joga traduzido.</span></div>
  <p class="dica"><strong>Onde ficam:</strong> a revista de palavras cruzadas aparece na mesa do LeBlanc, à noite. Cada uma rende Knowledge (Conhecimento) e não gasta a noite. Se perder uma data, a mesma palavra cruzada continua lá nas próximas noites livres, até você resolver. As datas são as primeiras possíveis, resolvendo cada uma assim que aparece.</p>
  <div class="tabela-caixa">
  <table>
    <thead><tr><th scope="col" style="width:3rem">Nº</th><th scope="col" style="width:4.5rem">Data</th><th scope="col">Dica (na tradução)</th><th scope="col">Em inglês</th><th scope="col">Em português</th></tr></thead>
    <tbody>
{linhas}
    </tbody>
  </table>
  </div>
  <p class="dica"><strong>Nº 16:</strong> na tradução, a resposta que entra na grade é <strong>ARTIFÍCIO</strong> (fogos de artifício). A mensagem que aparece depois de acertar mostra "FOGOS", mas a palavra que você escolhe é ARTIFÍCIO.</p>
  <p>Veja também <a href="/persona-5-royal/atributos/#knowledge">como aumentar o Knowledge</a> e as <a href="/persona-5-royal/aulas-e-provas/">respostas das aulas e provas</a>.</p>
  <h2>Fontes</h2>
  <p>Respostas em inglês conferidas em mais de uma fonte. As dicas e respostas em português são da tradução de fãs do Persona 5 Royal, conferidas nos arquivos do próprio mod.</p>
  <ul class="fontes">
    <li><a href="https://www.rpgsite.net/feature/9655-persona-5-royal-crossword-answers-guide-all-crossword-puzzle-solutions" rel="nofollow noopener" target="_blank">RPG Site</a></li>
    <li><a href="https://ggrecon.com/guides/persona-5-royal-crossword-answers" rel="nofollow noopener" target="_blank">GGRecon</a></li>
  </ul>
</main>
'''
    os.makedirs(os.path.join(SITE, 'persona-5-royal', 'palavras-cruzadas'), exist_ok=True)
    open(os.path.join(SITE, 'persona-5-royal', 'palavras-cruzadas', 'index.html'), 'w', encoding='utf-8').write(cab + corpo + rodape)
    sm = os.path.join(SITE, 'sitemap.xml'); s = open(sm).read()
    u = 'https://saladeveludo.com.br/persona-5-royal/palavras-cruzadas/'
    if u not in s:
        open(sm, 'w').write(s.replace('</urlset>', f'  <url><loc>{u}</loc></url>\n</urlset>'))
    print(len(PALAVRAS))


if __name__ == '__main__':
    main()
