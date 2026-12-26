"""Gera a página do Persona 5 Royal e a lista de Confidants: python3 ferramentas/gerar_p5r.py"""
import html, os, re, sys
from PIL import Image
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
from p5r_confidants import CONFIDANTS, GRUPOS  # noqa: E402
e = html.escape
SITE = os.path.join(RAIZ, 'site')
CARTAS = os.path.join(RAIZ, 'ferramentas', 'cartas_p5r')
SAIDA = os.path.join(SITE, 'img', 'cartas-p5r')
FONTES = [('Samurai Gamers', 'https://samurai-gamers.com/persona-5/confidants-list-schedule-guide/'),
          ('GamesRadar', 'https://www.gamesradar.com/persona-5-royal-confidants-guide')]


def carta(arq, slug):
    os.makedirs(SAIDA, exist_ok=True)
    im = Image.open(os.path.join(CARTAS, arq)).convert('RGB')
    w = min(240, im.width); h = round(im.height * w / im.width)
    im.resize((w, h), Image.LANCZOS).save(os.path.join(SAIDA, f'{slug}.webp'), 'WEBP', quality=85)
    return w, h


def img(p, largura):
    w, h = carta(p['carta'], p['slug'])
    return (f'<img src="/img/cartas-p5r/{p["slug"]}.webp" alt="Carta {e(p["arcana_en"])} do Persona 5 Royal" '
            f'width="{w}" height="{h}" sizes="{largura}px" loading="lazy">')


def main():
    base = open(os.path.join(SITE, 'persona-4-golden', 'index.html'), encoding='utf-8').read()
    cab = base[:base.index('<main')].replace('<body class="tema-p4">', '<body class="tema-p5">')
    rodape = base[base.index('<footer'):]

    def com(titulo, desc, og):
        x = re.sub(r'<title>.*?</title>', f'<title>{e(titulo)}</title>', cab)
        x = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(desc)}">', x)
        return re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(og)}">', x)

    # Página do jogo
    cartas_html = []
    for p in CONFIDANTS:
        arte = (f'<span class="arte com-imagem">{img(p, 160)}</span>' if p['carta']
                else f'<span class="arte" aria-hidden="true">{e(p["numero"])}</span>')
        cartas_html.append(f'      <a class="carta" href="/persona-5-royal/confidants/#{p["slug"]}">{arte}'
                           f'<span class="nome">{e(p["nome"])}</span><span class="arcana">{e(p["arcana"])}</span></a>')
    mundo = carta('image10.png', 'mundo')
    hub = com('Persona 5 Royal em português: calculadora de fusão, Confidants, aulas e provas (P5R) — Sala de Veludo',
              'Persona 5 Royal em português: calculadora de fusão, todos os Confidants, como começar cada um e o que eles dão, e as respostas das aulas e provas.',
              'Persona 5 Royal em português') + f'''<main>
  <section class="conteudo destaque">
    <div class="destaque-texto">
      <p class="chapeu">Persona 5 Royal</p>
      <h1>Persona 5 Royal em português</h1>
      <p class="sub">Calculadora de fusão, todos os Confidants e as respostas das aulas e provas. Tudo em português, inclusive o terceiro semestre.</p>
      <div class="botoes">
        <a class="botao botao-ouro" href="/persona-5-royal/confidants/">Ver os Confidants</a>
        <a class="botao botao-contorno" href="/persona-5-royal/aulas-e-provas/">Aulas e provas</a>
      </div>
    </div>
    <div class="destaque-carta">
      <img src="/img/cartas-p5r/mundo.webp" alt="Carta The World do Persona 5 Royal" width="{mundo[0]}" height="{mundo[1]}">
    </div>
  </section>

  <section class="conteudo secao" id="ferramentas">
    <h2>Ferramentas e guias</h2>
    <p class="secao-intro">Escolha por onde começar.</p>
    <div class="grade">
      <a class="ferramenta" href="/persona-5-royal/confidants/">
        <span class="num">I</span>
        <strong>Confidants</strong>
        <span class="desc">Quem é cada um, quando começa e o que libera, com as respostas rank a rank.</span>
        <span class="estado">Lista disponível</span>
      </a>
      <a class="ferramenta" href="/persona-5-royal/aulas-e-provas/">
        <span class="num">II</span>
        <strong>Aulas e provas</strong>
        <span class="desc">Todas as respostas, organizadas pela data do calendário do jogo.</span>
        <span class="estado">Disponível</span>
      </a>
      <a class="ferramenta" href="/calculadora/pt-br/p5r/personas">
        <span class="num">III</span>
        <strong>Calculadora de fusão</strong>
        <span class="desc">Descubra como criar qualquer Persona do Royal, com fusões especiais e habilidades.</span>
        <span class="estado">Disponível</span>
      </a>
      <a class="ferramenta" href="/persona-5-royal/atributos/">
        <span class="num">IV</span>
        <strong>Atributos sociais</strong>
        <span class="desc">Como aumentar Knowledge, Guts, Proficiency, Kindness e Charm, e quais Confidants pedem cada um.</span>
        <span class="estado">Disponível</span>
      </a>
      <a class="ferramenta" href="/persona-5-royal/palavras-cruzadas/">
        <span class="num">V</span>
        <strong>Palavras cruzadas</strong>
        <span class="desc">As 38 respostas, com a data de cada uma, em inglês e na tradução em português.</span>
        <span class="estado">Disponível</span>
      </a>
    </div>
  </section>

  <section class="secao-faixa" id="confidants">
    <div class="conteudo secao">
      <h2>Os Confidants do Persona 5 Royal</h2>
      <p class="secao-intro">No Persona 5, os Social Links se chamam Confidants. Cada um é ligado a uma carta do tarô. Toque num personagem para saber quem é e como começar.</p>
      <div class="cartas">
{chr(10).join(cartas_html)}
      </div>
    </div>
  </section>
</main>
''' + rodape
    os.makedirs(os.path.join(SITE, 'persona-5-royal', 'confidants'), exist_ok=True)
    open(os.path.join(SITE, 'persona-5-royal', 'index.html'), 'w', encoding='utf-8').write(hub)

    # Lista de Confidants
    blocos = []
    for g in GRUPOS:
        blocos.append(f'  <h2>{e(g)}</h2>\n  <div class="links-lista">')
        for p in [x for x in CONFIDANTS if x['grupo'] == g]:
            frente = img(p, 96) if p['carta'] else f'<span class="flip-numero">{e(p["numero"])}</span>'
            if os.path.exists(os.path.join(SITE, 'img', 'retratos-p5r', f'{p["slug"]}.webp')):
                arte = (f'<div class="sl-carta com-imagem"><button class="flip flip-pequena tem-retrato" type="button" data-auto="nao" aria-pressed="false" '
                        f'aria-label="Virar a carta e ver {e(p["nome"])}"><span class="flip-interno">'
                        f'<span class="flip-face flip-frente">{frente}</span>'
                        f'<span class="flip-face flip-verso"><img src="/img/retratos-p5r/{p["slug"]}.webp" alt="{e(p["nome"])}" loading="lazy"></span>'
                        f'</span></button></div>')
            else:
                arte = (f'<div class="sl-carta com-imagem">{img(p, 96)}</div>' if p['carta']
                        else f'<div class="sl-carta" aria-hidden="true">{e(p["numero"])}</div>')
            tag = ' <span class="tag">Romance</span>' if p['romance'] else ''
            alerta = f'\n        <p class="sl-alerta"><strong>Prazo:</strong> {e(p["alerta"])}</p>' if p['alerta'] else ''
            blocos.append(f'''    <article class="sl" id="{p["slug"]}">
      {arte}
      <div class="sl-texto">
        <h3>{e(p["nome"])}</h3>
        <p class="sl-arcana">{e(p["arcana"])} ({e(p["arcana_en"])}){tag}</p>
        <p>{e(p["desc"])}</p>
        <p class="sl-como"><strong>Como começar:</strong> {e(p["inicio"])}</p>
        <p class="sl-como"><strong>O que dá:</strong> {e(p["beneficio"])}</p>{alerta}
      </div>
    </article>''')
        blocos.append('  </div>')
    fontes = '\n'.join(f'    <li><a href="{u}" rel="nofollow noopener" target="_blank">{e(n)}</a></li>' for n, u in FONTES)
    lista = com('Confidants do Persona 5 Royal: todos os personagens, como começar e o que dão (P5R) — Sala de Veludo',
                'Lista de todos os Confidants do Persona 5 Royal em português: arcana, quando e onde começar, o que cada um libera, romances e prazos.',
                'Confidants do Persona 5 Royal') + f'''<main class="conteudo artigo">
  <p class="trilha"><a href="/persona-5-royal/">Persona 5 Royal</a> › Confidants</p>
  <p class="chapeu">Persona 5 Royal</p>
  <h1>Os Confidants do Persona 5 Royal</h1>
  <p class="lead">Quem é cada Confidant, quando e onde começar, e o que ele libera. Toque na carta para ver o personagem.</p>
  <div class="aviso"><span class="selo">Atenção</span><span>Para liberar o terceiro semestre, a parte nova do Royal, o Akechi precisa estar no rank 8 e o Maruki no rank 9 antes de 18 de novembro. A Kasumi também tem prazo: rank 5 até 18 de dezembro.</span></div>
  <p class="dica"><strong>Dica:</strong> leve uma Persona da mesma arcana nos encontros. Assim cada encontro vale mais pontos.</p>
{chr(10).join(blocos)}
  <h2>Fontes</h2>
  <ul class="fontes">
{fontes}
  </ul>
</main>
<script src="/carta.js" defer></script>
''' + rodape
    open(os.path.join(SITE, 'persona-5-royal', 'confidants', 'index.html'), 'w', encoding='utf-8').write(lista)
    print('Confidants:', len(CONFIDANTS), '| com carta:', sum(1 for p in CONFIDANTS if p['carta']))


if __name__ == '__main__':
    main()
