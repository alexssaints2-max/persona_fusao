"""Gera a página de aulas e provas do Persona 4 Golden: python3 ferramentas/gerar_aulas.py"""
import html, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
from p4g_aulas import MESES  # noqa: E402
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


def main():
    lista = open(LISTA, encoding='utf-8').read()
    cab = lista[:lista.index('<main')]
    rodape = lista[lista.index('<footer'):]
    cab = re.sub(r'<title>.*?</title>', '<title>Persona 4 Golden: respostas das aulas e provas (classroom and exam answers) — Sala de Veludo</title>', cab)
    cab = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Todas as respostas das perguntas de aula e das provas do Persona 4 Golden, dia a dia, de abril a fevereiro, com tradução em português.">', cab)
    cab = re.sub(r'<meta property="og:title" content=".*?">', '<meta property="og:title" content="Persona 4 Golden: respostas das aulas e provas">', cab)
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
                          f'    <p class="prova-info">{e(it["datas"])}. Resultado em {e(it["resultado"])}.</p>\n    <ul class="momentos">')
            for p in it['perguntas']:
                partes.append(item(p[0], p[2], p[3], p[4] if len(p) > 4 else None, p[1]))
            partes.append(f'      <li class="momento nota"><strong>{e(it["ultimo"])}:</strong> no último dia não aparecem perguntas para responder. '
                          f'O resultado depende do seu Knowledge (Conhecimento), que precisa estar {e(it["conhecimento"])}.</li>')
            partes.append('    </ul>\n  </section>\n    <ul class="momentos">')
        partes.append('    </ul>')
    corpo = '\n'.join(partes).replace('<ul class="momentos">\n    </ul>', '')
    fontes = '\n'.join(f'    <li><a href="{u}" rel="nofollow noopener" target="_blank">{e(n)}</a></li>' for n, u in FONTES)
    pagina = cab + f'''<main class="conteudo artigo">
  <p class="trilha"><a href="/persona-4-golden/">Persona 4 Golden</a> › Aulas e provas</p>
  <p class="chapeu">Persona 4 Golden</p>
  <h1>Respostas das aulas e provas</h1>
  <p class="lead">Todas as perguntas da escola, na ordem do calendário, de abril a fevereiro. As respostas aparecem em inglês, como no jogo, com a tradução embaixo.</p>
  <div class="aviso"><span class="selo">Atenção</span><span>Estas respostas são do Persona 4 Golden. O Persona 4 original, de PS2, tem perguntas diferentes.</span></div>
  <p class="dica"><strong>Por que vale a pena:</strong> acertar na aula aumenta o seu Knowledge (Conhecimento). Quando um colega pede ajuda, acertar também aumenta o Social Link com ele. Nas provas, ficar entre os primeiros da escola aumenta todos os Social Links e rende presentes do Dojima, da Nanako e de um professor.</p>
  <p class="outros"><strong>Ir para:</strong> {indice}</p>
{corpo}
  <h2>Fontes</h2>
  <p>Respostas conferidas em mais de uma fonte. As traduções são da Sala de Veludo.</p>
  <ul class="fontes">
{fontes}
  </ul>
</main>
''' + rodape
    os.makedirs(os.path.join(SITE, 'persona-4-golden', 'aulas-e-provas'), exist_ok=True)
    open(os.path.join(SITE, 'persona-4-golden', 'aulas-e-provas', 'index.html'), 'w', encoding='utf-8').write(pagina)
    n = sum(1 for _, _, its in MESES for it in its for _ in ([1] if it['tipo'] == 'aula' else it['perguntas']))
    print('Perguntas:', n)


if __name__ == '__main__':
    main()
