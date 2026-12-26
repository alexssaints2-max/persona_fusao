"""Gera a página de aulas e provas do Persona 4 Golden: python3 ferramentas/gerar_aulas.py"""
import html, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
import importlib  # noqa: E402
e = html.escape
SITE = os.path.join(RAIZ, 'site')
LISTA = os.path.join(SITE, 'persona-4-golden', 'social-links', 'index.html')
FONTES = [('RPG Site', 'https://www.rpgsite.net/feature/9825-persona-4-golden-classroom-answers-school-class-quiz-test-and-exam-questions-and-solutions'),
          ('SuperCheats', 'https://www.supercheats.com/persona-4-golden/walkthrough/classroom-answers'),
          ('Twinfinite', 'https://twinfinite.net/guides/persona-4-golden-all-classroom-answers/'),
          ('Push Square', 'https://www.pushsquare.com/guides/persona-4-golden-exam-answers-all-school-and-test-questions-answered')]


def item(data, pergunta, resposta, traducao, n=None):
    rot = f'{e(data)}' + (f' · pergunta {n}' if n else '')
    trad = f'\n        <p class="resp-pt">{e(traducao)}</p>' if traducao else ''
    lang = '' if resposta == 'A primeira opção' else ' lang="en"'
    return (f'      <li class="momento">\n        <p class="aula-data">{rot}</p>\n'
            f'        <p class="aula-pergunta">{e(pergunta)}</p>\n'
            f'        <p class="resposta"><span class="resp"{lang}>{e(resposta)}</span></p>{trad}\n      </li>')


JOGOS = {
    'p4g': dict(modulo='p4g_aulas', pasta='persona-4-golden', nome='Persona 4 Golden', fontes=FONTES,
                aviso='Estas respostas são do Persona 4 Golden. O Persona 4 original, de PS2, tem perguntas diferentes.',
                lead='Todas as perguntas da escola, na ordem do calendário, de abril a fevereiro. As respostas aparecem em inglês, como no jogo, com a tradução embaixo.',
                dica='acertar na aula aumenta o seu Knowledge (Conhecimento). Quando um colega pede ajuda, acertar também aumenta o Social Link com ele. Nas provas, ficar entre os primeiros da escola aumenta todos os Social Links e rende presentes do Dojima, da Nanako e de um professor.',
                desc='Todas as respostas das perguntas de aula e das provas do Persona 4 Golden, dia a dia, de abril a fevereiro, com tradução em português.'),
    'p5r': dict(modulo='p5r_aulas', pasta='persona-5-royal', nome='Persona 5 Royal',
                fontes=[('GGRecon', 'https://www.ggrecon.com/guides/persona-5-royal-answers'),
                        ('Push Square', 'https://www.pushsquare.com/guides/persona-5-royal-exam-answers-all-school-and-test-questions-answered'),
                        ('CGMagazine', 'https://www.cgmagonline.com/guides/persona-5-royal-guide-classroom-answers-including-midterms'),
                        ('RPG Site', 'https://www.rpgsite.net/feature/9602-persona-5-royal-school-answers-all-class-test-questions-solutions')],
                aviso='Estas respostas são do Persona 5 Royal. O Persona 5 original tem perguntas diferentes. As de janeiro só aparecem se você liberar o terceiro semestre.',
                lead='Todas as perguntas da escola, na ordem do calendário, de abril a janeiro. As respostas aparecem em inglês, como no jogo, com a tradução embaixo. Quando a pergunta tem várias partes, as respostas aparecem em ordem, separadas por →.',
                dica='acertar na aula aumenta o seu Knowledge (Conhecimento). Quando a Ann pede ajuda, acertar também aumenta o Charm e o Confidant dela. Para ficar em primeiro lugar nas provas, você precisa acertar todas as perguntas e estar com o Knowledge no máximo.',
                desc='Todas as respostas das perguntas de aula e das provas do Persona 5 Royal, dia a dia, de abril a janeiro, com tradução em português.'),
    'p3r': dict(modulo='p3r_aulas', pasta='persona-3-reload', nome='Persona 3 Reload', tema='tema-p3',
                fontes=[('RPG Site', 'https://www.rpgsite.net/guide/15319-persona-3-reload-school-answers-all-exam-test-solutions'),
                        ('Destructoid', 'https://www.destructoid.com/all-persona-3-reload-class-and-exam-answers/')],
                aviso='Estas respostas são do Persona 3 Reload. O Persona 3 original, o FES e o Portable têm perguntas diferentes.',
                lead='Todas as perguntas da escola, na ordem do calendário, de abril a janeiro. As respostas aparecem em inglês, como no jogo, com a tradução embaixo.',
                dica='acertar na aula aumenta o seu Academics (Estudos). Para ficar em primeiro lugar nas provas, além de acertar tudo, você precisa estar com o Academics alto. Ir bem nas provas também rende presentes da Mitsuru. Em agosto, nas férias, não tem aula.',
                desc='Todas as respostas das perguntas de aula e das provas do Persona 3 Reload, dia a dia, de abril a janeiro, com tradução em português.'),
}


def main():
    j = JOGOS[sys.argv[1] if len(sys.argv) > 1 else 'p4g']
    MESES = importlib.import_module(j['modulo']).MESES
    FONTES_J = j['fontes']
    lista = open(LISTA, encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    cab = re.sub(r'<title>.*?</title>', f'<title>{j["nome"]}: respostas das aulas e provas (classroom and exam answers) — Sala de Veludo</title>', cab)
    cab = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{j["desc"]}">', cab)
    cab = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{j["nome"]}: respostas das aulas e provas">', cab)
    if j['pasta'] != 'persona-4-golden':
        cab = cab.replace('<body class="tema-p4">', f'<body class="{j.get("tema", "tema-p5")}">')
    indice = ' · '.join(f'<a href="#{slug}">{e(nome)}</a>' for slug, nome, _ in MESES)
    partes = []
    for slug, nome, itens in MESES:
        partes.append(f'  <h2 id="{slug}">{e(nome)}</h2>\n    <ul class="momentos">')
        for it in itens:
            if it['tipo'] == 'aula':
                partes.append(item(it['data'], it['pergunta'], it['resposta'], it['traducao']))
                continue
            partes.append('    </ul>')
            partes.append(f'  <section class="prova">\n    <h3>{e(it["titulo"])}</h3>\n'
                          f'    <p class="prova-info">{e(it["datas"])}.' + (f' Resultado em {e(it["resultado"])}.' if it['resultado'] else '') + '</p>\n    <ul class="momentos">')
            for p in it['perguntas']:
                partes.append(item(p[0], p[2], p[3], p[4] if len(p) > 4 else None, p[1]))
            if it['ultimo']:
                partes.append(f'      <li class="momento nota"><strong>{e(it["ultimo"])}:</strong> no último dia não aparecem perguntas para responder. '
                          f'O resultado depende do seu Knowledge (Conhecimento), que precisa estar {e(it["conhecimento"])}.</li>')
            partes.append('    </ul>\n  </section>\n    <ul class="momentos">')
        partes.append('    </ul>')
    corpo = '\n'.join(partes).replace('<ul class="momentos">\n    </ul>', '')
    fontes = '\n'.join(f'    <li><a href="{u}" rel="nofollow noopener" target="_blank">{e(n)}</a></li>' for n, u in FONTES_J)
    pagina = cab + f'''<main class="conteudo artigo">
  <p class="trilha"><a href="/{j['pasta']}/">{j['nome']}</a> › Aulas e provas</p>
  <p class="chapeu">{j['nome']}</p>
  <h1>Respostas das aulas e provas</h1>
  <p class="lead">{j['lead']}</p>
  <div class="aviso"><span class="selo">Atenção</span><span>{j['aviso']}</span></div>
  <p class="dica"><strong>Por que vale a pena:</strong> {j['dica']}</p>
  <p class="outros"><strong>Ir para:</strong> {indice}</p>
{corpo}
  <h2>Fontes</h2>
  <p>Respostas conferidas em mais de uma fonte. As traduções são da Sala de Veludo.</p>
  <ul class="fontes">
{fontes}
  </ul>
</main>
''' + rodape
    os.makedirs(os.path.join(SITE, j['pasta'], 'aulas-e-provas'), exist_ok=True)
    open(os.path.join(SITE, j['pasta'], 'aulas-e-provas', 'index.html'), 'w', encoding='utf-8').write(pagina)
    n = sum(1 for _, _, its in MESES for it in its for _ in ([1] if it['tipo'] == 'aula' else it['perguntas']))
    print('Perguntas:', n)


if __name__ == '__main__':
    main()
