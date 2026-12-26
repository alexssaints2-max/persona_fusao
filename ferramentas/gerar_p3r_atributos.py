"""Gera a página de atributos sociais do Persona 3 Reload: python3 ferramentas/gerar_p3r_atributos.py (depois de gerar_p3r.py)"""
import html, os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
e = html.escape
S = '/persona-3-reload/social-links/'

ATRIBUTOS = [
  dict(slug='academics', nome='Academics', pt='Estudos', serve='Notas nas provas e algumas conversas. Trava a Mitsuru, o Bebe e o Akinari.',
       ranks=[('Slacker', 'Preguiçoso', 0), ('Average', 'Mediano', 20), ('Above Average', 'Acima da média', 55), ('Smart', 'Esperto', 100), ('Intelligent', 'Inteligente', 155), ('Genius', 'Gênio', 230)],
       pede=[('Bebe', 'bebe', 'nível 2 para começar'), ('Akinari', 'akinari', 'nível 4 para começar'), ('Mitsuru', 'mitsuru', 'nível 6 para começar')],
       como=['<strong>Estudar</strong> à noite no seu quarto ou, depois da aula, na biblioteca da escola.',
             '<strong>Prestar atenção na aula.</strong> Em alguns dias aparece a chance de ficar acordado, que rende Academics. Veja também as <a href="/persona-3-reload/aulas-e-provas/">respostas das aulas e provas</a>.',
             '<strong>Doar no Santuário Naganaki.</strong> Quanto maior a doação, mais pontos.',
             '<strong>Comer no Wakatsu</strong> (restaurante do shopping de Iwatodai): o Prodigy Platter aumenta o Academics.',
             '<strong>Cinema Screen Shot</strong>, nos dias em que o filme é de Academics. A programação muda com os dias da semana.',
             '<strong>Fliperama Game Parade:</strong> o jogo You\'re the Answer, às quartas.',
             '<strong>Trabalhar no Be blue V</strong> (Academics e Charm) ou no cinema Screen Shot nos dias de folga (Academics e Courage).',
             '<strong>Programa Language Made Easy</strong> no computador do saguão do dormitório (compre no cyber café).',
             f'<strong>Ler com a <a href="{S}mitsuru/">Mitsuru</a></strong> no dormitório, em algumas noites, e as sessões de estudo em grupo de julho.']),
  dict(slug='charm', nome='Charm', pt='Charme', serve='Impressionar as pessoas. Trava a Yukari, a Nozomi e o Presidente Tanaka.',
       ranks=[('Plain', 'Comum', 0), ('Unpolished', 'Sem traquejo', 15), ('Confident', 'Confiante', 30), ('Smooth', 'Desenvolto', 45), ('Popular', 'Popular', 70), ('Charismatic', 'Carismático', 100)],
       pede=[('Nozomi', 'nozomi', 'nível 2 para começar'), ('Presidente Tanaka', 'tanaka', 'nível 4 para começar'), ('Yukari', 'yukari', 'nível 6 para começar')],
       como=['<strong>Café no Chagall</strong> (shopping Paulownia), de dia ou à noite.',
             '<strong>Trabalhar no Chagall</strong>, de segunda a quarta à noite (Charm e Courage), ou no Be blue V (Charm e Academics).',
             '<strong>Comer no Hagakure Ramen:</strong> o Pork Ramen aumenta o Charm.',
             '<strong>Responder certo nas aulas</strong> e ir bem nas provas: alguns dias depois da prova, o resultado também rende Charm.',
             '<strong>Cinema Screen Shot</strong>, nos dias em que o filme é de Charm.',
             '<strong>Fliperama Game Parade:</strong> o jogo High School of Youth, às segundas e quintas.',
             '<strong>Programa Lessons in Etiquette</strong> no computador do saguão do dormitório.',
             f'<strong>Assistir filmes com a <a href="{S}yukari/">Yukari</a></strong> no dormitório, em algumas noites.']),
  dict(slug='courage', nome='Courage', pt='Coragem', serve='Encarar situações difíceis. Trava a Fuuka, o Mutatsu e o Hayase.',
       ranks=[('Timid', 'Tímido', 0), ('Ordinary', 'Comum', 15), ('Determined', 'Determinado', 30), ('Tough', 'Durão', 45), ('Fearless', 'Destemido', 60), ('Badass', 'Casca-grossa', 80)],
       pede=[('Mutatsu', 'mutatsu', 'nível 2 para começar (as fontes variam)'), ('Mamoru Hayase', 'hayase', 'nível 4 para começar'), ('Fuuka', 'fuuka', 'nível 6 para começar')],
       como=['<strong>Wilduck Burger</strong> (lanchonete): os lanches aumentam o Courage. O desafio Big Eater, à noite, só vale uma vez e aumenta os três atributos.',
             '<strong>Karaokê Mandragora</strong>, no shopping Paulownia.',
             '<strong>Dormir na aula</strong> em alguns dias: perde a aula, mas ganha Courage.',
             '<strong>Remédios do Sr. Edogawa</strong>, na enfermaria, no dia seguinte a uma ida ao Tártaro.',
             '<strong>Cinema Screen Shot</strong>, nos dias em que o filme é de Courage, e trabalhar lá nos dias de folga.',
             '<strong>Fliperama Game Parade:</strong> o jogo House of the Deceased, às sextas.',
             '<strong>Programas Animal Othello e TypinGhoul</strong> no computador do saguão do dormitório.',
             '<strong>Ver DVDs de boxe com o Akihiko</strong> no dormitório, em algumas noites.']),
]


def main():
    lista = open(os.path.join(SITE, 'persona-3-reload', 'social-links', 'index.html'), encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    cab = re.sub(r'<title>.*?</title>', '<title>Persona 3 Reload: como aumentar Academics, Charm e Courage (social stats) — Sala de Veludo</title>', cab)
    cab = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Como aumentar Academics, Charm e Courage no Persona 3 Reload: níveis e pontos, atividades, locais e dias, e quais Social Links pedem cada atributo.">', cab)
    cab = re.sub(r'<meta property="og:title" content=".*?">', '<meta property="og:title" content="Persona 3 Reload: como aumentar os atributos sociais">', cab)
    indice = ' · '.join(f'<a href="#{a["slug"]}">{a["nome"]}</a>' for a in ATRIBUTOS)
    blocos = []
    for a in ATRIBUTOS:
        linhas = '\n'.join(f'      <tr><td>{i + 1}</td><td lang="en">{e(en)}</td><td>{e(pt)}</td><td>{pts}</td></tr>' for i, (en, pt, pts) in enumerate(a['ranks']))
        pede = ', '.join(f'<a href="{S}#{s}">{e(n)}</a> ({e(q)})' for n, s, q in a['pede'])
        como = '\n'.join(f'    <li>{x}</li>' for x in a['como'])
        blocos.append(f'''  <h2 id="{a["slug"]}">{a["nome"]} ({a["pt"]})</h2>
  <p>{e(a["serve"])}</p>
  <p class="dica"><strong>Social Links que pedem {a["nome"]}:</strong> {pede}.</p>
  <div class="tabela-caixa">
  <table>
    <thead><tr><th scope="col">Nível</th><th scope="col">No jogo</th><th scope="col">Em português</th><th scope="col">Pontos</th></tr></thead>
    <tbody>
{linhas}
    </tbody>
  </table>
  </div>
  <h3>Como aumentar</h3>
  <ul class="lista">
{como}
  </ul>''')
    corpo = f'''<main class="conteudo artigo">
  <p class="trilha"><a href="/persona-3-reload/">Persona 3 Reload</a> › Atributos</p>
  <p class="chapeu">Persona 3 Reload</p>
  <h1>Como aumentar os atributos sociais</h1>
  <p class="lead">Os três atributos do protagonista (Academics, Charm e Courage), os pontos de cada nível, onde e quando treinar, e quais Social Links travam em cada um.</p>
  <div class="aviso"><span class="selo">Atenção</span><span>Yukari, Mitsuru e Fuuka só começam com o atributo no nível máximo (6). O Bebe precisa ser começado até 8 de junho, com Academics nível 2. Comece cedo.</span></div>
  <p class="dica"><strong>Dica:</strong> várias atividades rendem dois atributos de uma vez (trabalhos no Chagall, no Be blue V e no cinema). Se sair a carta Temperance no Shuffle Time do Tártaro, a próxima atividade do dia rende mais: use num treino de atributo. Os nomes em português são traduções da Sala de Veludo e podem estar diferentes das legendas oficiais.</p>
  <p class="outros"><strong>Ir para:</strong> {indice}</p>
{chr(10).join(blocos)}
  <h2>Fontes</h2>
  <p>Informações conferidas em mais de uma fonte. As traduções são da Sala de Veludo.</p>
  <ul class="fontes">
    <li><a href="https://www.ggrecon.com/guides/persona-3-reload-social-stats-how-to-boost-academics-charm-courage" rel="nofollow noopener" target="_blank">GGRecon</a></li>
    <li><a href="https://www.rpgsite.net/guide/15441-persona-3-reload-social-stats-guide-how-to-increase-courage-charm-and-academics-fast" rel="nofollow noopener" target="_blank">RPG Site</a></li>
    <li><a href="https://game8.co/games/Persona-3-Reload/archives/435668" rel="nofollow noopener" target="_blank">Game8</a></li>
  </ul>
</main>
'''
    os.makedirs(os.path.join(SITE, 'persona-3-reload', 'atributos'), exist_ok=True)
    open(os.path.join(SITE, 'persona-3-reload', 'atributos', 'index.html'), 'w', encoding='utf-8').write(cab + corpo + rodape)
    sm = os.path.join(SITE, 'sitemap.xml'); s = open(sm).read()
    u = 'https://saladeveludo.com.br/persona-3-reload/atributos/'
    if u not in s:
        open(sm, 'w').write(s.replace('</urlset>', f'  <url><loc>{u}</loc></url>\n</urlset>'))
    print('ok')


if __name__ == '__main__':
    main()
