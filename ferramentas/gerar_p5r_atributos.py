"""Gera a página de atributos sociais do Persona 5 Royal: python3 ferramentas/gerar_p5r_atributos.py"""
import html, os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, 'site')
e = html.escape
C = '/persona-5-royal/confidants/'

ATRIBUTOS = [
  dict(slug='knowledge', nome='Knowledge', pt='Conhecimento', serve='Notas nas provas e algumas conversas.',
       ranks=[('Oblivious', 'Desligado', 0), ('Learned', 'Instruído', 34), ('Scholarly', 'Estudioso', 82), ('Encyclopedic', 'Enciclopédico', 126), ('Erudite', 'Erudito', 192)],
       pede=[('Makoto', 'makoto', 'nível 3 para começar'), ('Hifumi', 'hifumi', 'nível 5 para o rank 8')],
       como=['<strong>Estudar</strong> na biblioteca da escola, no restaurante (diner) da Central Street de Shibuya ou no café LeBlanc. Em dias de chuva, o diner e o LeBlanc rendem mais. Estudar perto das provas também rende mais.',
             '<strong>Responder certo nas aulas.</strong> Veja as <a href="/persona-5-royal/aulas-e-provas/">respostas das aulas e provas</a>.',
             '<strong>Palavras cruzadas</strong> no LeBlanc, à noite, sem gastar a noite. Veja as <a href="/persona-5-royal/palavras-cruzadas/">38 respostas</a>.',
             '<strong>Livros</strong> de estudo, lidos no trem ou em casa.',
             f'<strong>Encontros com a <a href="{C}hifumi/">Hifumi</a></strong>, que às vezes aumentam o Knowledge.']),
  dict(slug='guts', nome='Guts', pt='Coragem', serve='Encarar pessoas e situações assustadoras. Trava vários Confidants no começo.',
       ranks=[('Milquetoast', 'Medroso', 0), ('Bold', 'Ousado', 11), ('Staunch', 'Firme', 38), ('Dauntless', 'Destemido', 68), ('Lionhearted', 'Coração de leão', 113)],
       pede=[('Takemi', 'takemi', 'nível 2 para o rank 2'), ('Kawakami', 'kawakami', 'nível 3 para chamar pelo telefone'), ('Iwai', 'iwai', 'nível 4 para começar e nível 5 no rank 7')],
       como=['<strong>Desafio do Big Bang Burger</strong> (lanchonete de Shibuya), à noite. Quanto maior o hambúrguer, mais Guts.',
             '<strong>Filmes no cinema</strong> de Shibuya: Tanktop Millionaire (abril), Like a Dragon (julho), Pach Saw (novembro), Marry Christmess (dezembro) e Fight Kebab (janeiro).',
             '<strong>DVDs e games</strong> na TV do LeBlanc: X Folders, Running Dead, Green, Star Forneus e Power Intuition.',
             '<strong>Livros:</strong> Pirate Legend, The Gallant Rogue, Cry of Cthulhu, Ghost Encounters, Master Swordsman e The Hero with a Book (biblioteca da escola ou livrarias).',
             f'<strong>Encontros com a <a href="{C}takemi/">Takemi</a></strong> levando uma Persona da arcana Death.',
             '<strong>Bar Crossroads</strong> (trabalho em Shinjuku): conversar com clientes durões.']),
  dict(slug='proficiency', nome='Proficiency', pt='Proficiência', serve='Criar ferramentas de infiltração melhores e desviar do giz nas provas.',
       ranks=[('Bumbling', 'Desajeitado', 0), ('Decent', 'Razoável', 12), ('Skilled', 'Habilidoso', 34), ('Masterful', 'Magistral', 60), ('Transcendent', 'Transcendente', 87)],
       pede=[('Yusuke', 'yusuke', 'nível 4 para o rank 6'), ('Haru', 'haru', 'nível 5 para o rank 2')],
       como=['<strong>Criar ferramentas de infiltração</strong> à noite, no seu quarto.',
             '<strong>Centro de rebatidas</strong> de Ichigaya. Jogar bem dá bônus.',
             '<strong>Pescar</strong> no lago de Ichigaya.',
             '<strong>Trabalhar na loja de gyudon</strong> (Shibuya): acertar os pedidos rende pontos.',
             '<strong>Consertar o laptop quebrado</strong>, que aparece em Yongen-jaya em 1º de setembro.',
             '<strong>Livros:</strong> Tidying the Heart e Woman in the Dark. <strong>Cinema:</strong> Admission Possible (outubro) e March of the Sheeple (janeiro). <strong>DVDs:</strong> Guy McVer.',
             f'<strong>Encontros com o <a href="{C}iwai/">Iwai</a></strong>, que às vezes aumentam a Proficiency.']),
  dict(slug='kindness', nome='Kindness', pt='Bondade', serve='Ajudar e entender as pessoas. Trava Ann, Futaba e Sojiro.',
       ranks=[('Inoffensive', 'Inofensivo', 0), ('Considerate', 'Atencioso', 14), ('Empathetic', 'Empático', 47), ('Selfless', 'Altruísta', 94), ('Angelic', 'Angelical', 136)],
       pede=[('Ann', 'ann', 'nível 2 para o rank 2'), ('Futaba', 'futaba', 'nível 4 para o rank 2'), ('Sojiro', 'sojiro', 'nível 5 para o rank 7')],
       como=['<strong>Cuidar da planta</strong> do seu quarto no LeBlanc com adubo das lojas. Adubo mais caro rende mais. É rápido e não gasta a noite inteira.',
             '<strong>Trabalhar na floricultura</strong> do shopping subterrâneo de Shibuya. As suas escolhas dão bônus.',
             '<strong>Bar Crossroads:</strong> conversar com a mulher abatida.',
             '<strong>Cinema:</strong> The Cake Knight Rises (maio), Mes Miserables (agosto), The Duhvengers (outubro), Pop\'s Nest (novembro), Clean Hard (dezembro) e The Good Father (fevereiro).',
             '<strong>Livros:</strong> Zorro, The Outlaw, The Illusory Popess, Buchiko\'s Story e Call Me Chief. <strong>DVDs e games:</strong> Wraith, ICU e Train of Life.',
             f'<strong>Encontros com o <a href="{C}sojiro/">Sojiro</a> e o <a href="{C}oda/">Oda</a></strong>, que às vezes aumentam a Kindness.']),
  dict(slug='charm', nome='Charm', pt='Charme', serve='Impressionar as pessoas. Trava a Makoto, a Hifumi e a Takemi.',
       ranks=[('Existent', 'Existente', 0), ('Head-turning', 'Chama atenção', 6), ('Suave', 'Elegante', 52), ('Charismatic', 'Carismático', 92), ('Debonair', 'Galante', 132)],
       pede=[('Hifumi', 'hifumi', 'nível 3 para começar'), ('Takemi', 'takemi', 'nível 4 no rank 7'), ('Makoto', 'makoto', 'nível 5 para o rank 6')],
       como=['<strong>Casa de banho</strong> de Yongen-jaya, à noite. Rende mais com chuva e às segundas e quintas.',
             '<strong>Ir bem nas provas.</strong> Ficar entre os primeiros dá um bom bônus de Charm.',
             f'<strong>Encontros com a <a href="{C}ohya/">Ohya</a> e com o <a href="{C}yoshida/">Yoshida</a></strong>: cada encontro aumenta o Charm.',
             '<strong>Maid café</strong> de Akihabara.',
             '<strong>Bar Crossroads:</strong> conversar com os clientes paqueradores.',
             '<strong>Livros:</strong> The Alluring Dancer, Playing the Game e Reckless Casanova. <strong>Cinema:</strong> Like a Showtime Tiger (setembro) e Fighting Friends (janeiro).']),
]


def main():
    lista = open(os.path.join(SITE, 'persona-5-royal', 'confidants', 'index.html'), encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    cab = re.sub(r'<title>.*?</title>', '<title>Persona 5 Royal: como aumentar os atributos sociais (social stats) — Knowledge, Guts, Proficiency, Kindness e Charm — Sala de Veludo</title>', cab)
    cab = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Como aumentar Knowledge, Guts, Proficiency, Kindness e Charm no Persona 5 Royal: atividades, locais, datas, filmes e livros, e quais Confidants pedem cada atributo.">', cab)
    cab = re.sub(r'<meta property="og:title" content=".*?">', '<meta property="og:title" content="Persona 5 Royal: como aumentar os atributos sociais">', cab)
    indice = ' · '.join(f'<a href="#{a["slug"]}">{a["nome"]}</a>' for a in ATRIBUTOS)
    blocos = []
    for a in ATRIBUTOS:
        linhas = '\n'.join(f'      <tr><td>{i + 1}</td><td lang="en">{e(en)}</td><td>{e(pt)}</td><td>{pts}</td></tr>' for i, (en, pt, pts) in enumerate(a['ranks']))
        pede = ', '.join(f'<a href="{C}{s}/">{e(n)}</a> ({e(q)})' for n, s, q in a['pede'])
        como = '\n'.join(f'    <li>{x}</li>' for x in a['como'])
        blocos.append(f'''  <h2 id="{a["slug"]}">{a["nome"]} ({a["pt"]})</h2>
  <p>{e(a["serve"])}</p>
  <p class="dica"><strong>Confidants que pedem {a["nome"]}:</strong> {pede}.</p>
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
  <p class="trilha"><a href="/persona-5-royal/">Persona 5 Royal</a> › Atributos</p>
  <p class="chapeu">Persona 5 Royal</p>
  <h1>Como aumentar os atributos sociais</h1>
  <p class="lead">Os cinco atributos do protagonista (Knowledge, Guts, Proficiency, Kindness e Charm), o que cada nível pede, onde e quando treinar, e quais Confidants travam em cada um.</p>
  <div class="aviso"><span class="selo">Atenção</span><span>Quase toda atividade gasta o seu tempo livre (tarde ou noite). Priorize o que destrava Confidants: Guts e Kindness no começo, Proficiency para a Haru e Knowledge e Charm para a Makoto e a Hifumi.</span></div>
  <p class="dica"><strong>Dica:</strong> várias atividades rendem dois atributos de uma vez, e dias de chuva dão bônus em várias delas. Os pontos de cada nível são aproximados e podem variar um pouco entre as fontes.</p>
  <p class="outros"><strong>Ir para:</strong> {indice}</p>
{chr(10).join(blocos)}
  <h2>Fontes</h2>
  <p>Informações conferidas em mais de uma fonte. As traduções são da Sala de Veludo.</p>
  <ul class="fontes">
    <li><a href="https://www.rpgsite.net/feature/13328-persona-5-royal-stats-guide-increase-knowledge-guts-proficiency-kindness-and-charm-fast" rel="nofollow noopener" target="_blank">RPG Site</a></li>
    <li><a href="https://samurai-gamers.com/persona-5/human-parameters-maximize" rel="nofollow noopener" target="_blank">Samurai Gamers</a></li>
    <li><a href="https://gameriv.com/persona-5-royal-how-to-raise-social-stats-fast/" rel="nofollow noopener" target="_blank">GameRiv</a></li>
  </ul>
</main>
'''
    os.makedirs(os.path.join(SITE, 'persona-5-royal', 'atributos'), exist_ok=True)
    open(os.path.join(SITE, 'persona-5-royal', 'atributos', 'index.html'), 'w', encoding='utf-8').write(cab + corpo + rodape)
    sm = os.path.join(SITE, 'sitemap.xml'); s = open(sm).read()
    u = 'https://saladeveludo.com.br/persona-5-royal/atributos/'
    if u not in s:
        open(sm, 'w').write(s.replace('</urlset>', f'  <url><loc>{u}</loc></url>\n</urlset>'))
    print('ok')


if __name__ == '__main__':
    main()
