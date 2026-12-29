"""Gera a página do Persona 3 Reload e a lista de Social Links: python3 ferramentas/gerar_p3r.py"""
import html, os, re, sys
from PIL import Image
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'dados'))
from p3r_social_links import SOCIAL_LINKS, GRUPOS  # noqa: E402
e = html.escape
SITE = os.path.join(RAIZ, 'site')
CARTAS = os.path.join(RAIZ, 'ferramentas', 'cartas_p3r')
SAIDA = os.path.join(SITE, 'img', 'cartas-p3r')
BASE = os.path.join(SITE, 'persona-3-reload')


def carta(arq, slug):
    os.makedirs(SAIDA, exist_ok=True)
    im = Image.open(os.path.join(CARTAS, arq)).convert('RGB')
    im.save(os.path.join(SAIDA, f'{slug}.webp'), 'WEBP', quality=88)
    return im.size


def img(p, largura):
    w, h = carta(p['carta'], p['slug'])
    return f'<img src="/img/cartas-p3r/{p["slug"]}.webp" alt="Carta {e(p["arcana_en"])} do Persona 3 Reload" width="{w}" height="{h}" sizes="{largura}px" loading="lazy">'


def flip(p, largura):
    frente = img(p, largura)
    if not os.path.exists(os.path.join(SITE, 'img', 'retratos-p3r', f'{p["slug"]}.webp')):
        return f'<div class="sl-carta com-imagem">{frente}</div>'
    return (f'<div class="sl-carta com-imagem"><button class="flip flip-pequena tem-retrato" type="button" data-auto="nao" aria-pressed="false" '
            f'aria-label="Virar a carta e ver {e(p["nome"])}"><span class="flip-interno"><span class="flip-face flip-frente">{frente}</span>'
            f'<span class="flip-face flip-verso"><img src="/img/retratos-p3r/{p["slug"]}.webp" alt="{e(p["nome"])}" loading="lazy"></span></span></button></div>')


def main():
    base = open(os.path.join(SITE, 'persona-5-royal', 'index.html'), encoding='utf-8').read()
    cab = base[:base.index('<main')].replace('<body class="tema-p5">', '<body class="tema-p3">')
    rodape = base[base.index('<footer'):]

    def com(titulo, desc, og):
        x = re.sub(r'<title>.*?</title>', f'<title>{e(titulo)}</title>', cab)
        x = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(desc)}">', x)
        return re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(og)}">', x)

    cartas_html = '\n'.join(f'      <a class="carta" href="/persona-3-reload/social-links/#{p["slug"]}"><span class="arte com-imagem">{img(p, 160)}</span>'
                            f'<span class="nome">{e(p["nome"])}</span><span class="arcana">{e(p["arcana"])}</span></a>' for p in SOCIAL_LINKS)
    mundo = carta('world.png', 'mundo')
    hub = com('Persona 3 Reload em português: calculadora de fusão, Social Links, aulas e provas (P3R) — Sala de Veludo',
              'Persona 3 Reload em português: calculadora de fusão, todos os Social Links, como começar cada um, e as respostas das aulas e provas.',
              'Persona 3 Reload em português') + f'''<main>
  <section class="conteudo destaque">
    <div class="destaque-texto">
      <p class="chapeu">Persona 3 Reload</p>
      <h1>Persona 3 Reload em português</h1>
      <p class="sub">Calculadora de fusão, Social Links com as respostas de cada rank, atributos e as respostas das aulas e provas. Tudo em português. Tudo em português.</p>
      <div class="botoes">
        <a class="botao botao-ouro" href="/persona-3-reload/social-links/">Ver os Social Links</a>
        <a class="botao botao-contorno" href="/calculadora/pt-br/p3r/personas">Calculadora de fusão</a>
      </div>
    </div>
    <div class="destaque-carta">
      <img src="/img/cartas-p3r/mundo.webp" alt="Carta The World do Persona 3 Reload" width="{mundo[0]}" height="{mundo[1]}">
    </div>
  </section>

  <section class="conteudo secao" id="ferramentas">
    <h2>Ferramentas e guias</h2>
    <p class="secao-intro">Escolha por onde começar.</p>
    <div class="grade">
      <a class="ferramenta" href="/persona-3-reload/social-links/">
        <span class="num">I</span>
        <strong>Social Links</strong>
        <span class="desc">Quem é cada um, quando começa, o que pede e as respostas rank a rank (em lotes).</span>
        <span class="estado">Disponível</span>
      </a>
      <a class="ferramenta" href="/calculadora/pt-br/p3r/personas">
        <span class="num">II</span>
        <strong>Calculadora de fusão</strong>
        <span class="desc">Descubra como criar qualquer Persona do Reload, com fusões especiais e habilidades.</span>
        <span class="estado">Disponível</span>
      </a>
      <a class="ferramenta" href="/persona-3-reload/aulas-e-provas/">
        <span class="num">III</span>
        <strong>Aulas e provas</strong>
        <span class="desc">Todas as respostas, organizadas pela data do calendário do jogo.</span>
        <span class="estado">Disponível</span>
      </a>
      <a class="ferramenta" href="/persona-3-reload/atributos/">
        <span class="num">IV</span>
        <strong>Atributos sociais</strong>
        <span class="desc">Como aumentar Academics, Charm e Courage, e quais Social Links pedem cada um.</span>
        <span class="estado">Disponível</span>
      </a>
      <a class="ferramenta" href="/persona-3-reload/pedidos-da-elizabeth/">
        <span class="num">V</span>
        <strong>Pedidos da Elizabeth</strong>
        <span class="desc">Os 101 pedidos da Velvet Room: como cumprir, prazos e recompensas.</span>
        <span class="estado">Disponível</span>
      </a>
    </div>
  </section>

  <section class="secao-faixa" id="social-links">
    <div class="conteudo secao">
      <h2>Os Social Links do Persona 3 Reload</h2>
      <p class="secao-intro">Cada amizade é ligada a uma carta do tarô. Toque num personagem para saber quem é e como começar.</p>
      <div class="cartas">
{cartas_html}
      </div>
    </div>
  </section>
</main>
''' + rodape
    os.makedirs(os.path.join(BASE, 'social-links'), exist_ok=True)
    open(os.path.join(BASE, 'index.html'), 'w', encoding='utf-8').write(hub)

    blocos = []
    for g in GRUPOS:
        blocos.append(f'  <h2>{e(g)}</h2>\n  <div class="links-lista">')
        for p in [x for x in SOCIAL_LINKS if x['grupo'] == g]:
            tag = ' <span class="tag">Romance</span>' if p['romance'] else ''
            blocos.append(f'''    <article class="sl" id="{p["slug"]}">
      {flip(p, 96)}
      <div class="sl-texto">
        <h3>{e(p["nome"])}</h3>
        <p class="sl-arcana">{e(p["arcana"])} ({e(p["arcana_en"])}){tag}</p>
        <p>{e(p["desc"])}</p>
        <p class="sl-como"><strong>Como começar:</strong> {e(p["inicio"])}</p>
        <p class="sl-como"><strong>Quando encontrar:</strong> {e(p["dias"])}</p>
        <p class="sl-como"><strong>Rank 10:</strong> {e(p["recompensa"])}</p>
      </div>
    </article>''')
        blocos.append('  </div>')
    lista = com('Social Links do Persona 3 Reload: todos os personagens, como começar e o que pedem (P3R) — Sala de Veludo',
                'Lista de todos os Social Links do Persona 3 Reload em português: arcana, quando e como começar, dias, requisitos de atributo e a Persona liberada no rank 10.',
                'Social Links do Persona 3 Reload') + f'''<main class="conteudo artigo">
  <p class="trilha"><a href="/persona-3-reload/">Persona 3 Reload</a> › Social Links</p>
  <p class="chapeu">Persona 3 Reload</p>
  <h1>Os Social Links do Persona 3 Reload</h1>
  <p class="lead">Quem é cada personagem, como começar, quando encontrar e o que o rank 10 libera. Toque na carta para ver o personagem.</p>
  <div class="aviso"><span class="selo">Atenção</span><span>Vários Social Links pedem atributos: Academics (Estudos), Charm (Charme) ou Courage (Coragem). Yukari, Mitsuru e Fuuka pedem o atributo no nível máximo.</span></div>
  <p class="dica"><strong>Dica:</strong> leve uma Persona da mesma arcana nos encontros. Assim cada encontro vale mais pontos.</p>
  <p class="dica"><strong>Os dias podem mudar:</strong> no decorrer da história o dia de encontro de alguns personagens muda, e em dia de chuva alguns não aparecem no lugar de sempre. Se alguém não estiver lá, confira no mapa da cidade quem está disponível no dia.</p>
{chr(10).join(blocos)}
  <h2>Fontes</h2>
  <ul class="fontes">
    <li><a href="https://samurai-gamers.com/persona-3-reload/p3re-social-link-list-and-guide/" rel="nofollow noopener" target="_blank">Samurai Gamers</a></li>
    <li><a href="https://www.pushsquare.com/guides/persona-3-reload-all-social-links-and-how-to-unlock-them" rel="nofollow noopener" target="_blank">Push Square</a></li>
  </ul>
</main>
<script src="/carta.js" defer></script>
''' + rodape
    open(os.path.join(BASE, 'social-links', 'index.html'), 'w', encoding='utf-8').write(lista)
    sm = os.path.join(SITE, 'sitemap.xml'); t = open(sm).read()
    for u in ['persona-3-reload/', 'persona-3-reload/social-links/']:
        if f'/{u}</loc>' not in t:
            t = t.replace('</urlset>', f'  <url><loc>https://saladeveludo.com.br/{u}</loc></url>\n</urlset>')
    open(sm, 'w').write(t)
    print('Social Links:', len(SOCIAL_LINKS))


if __name__ == '__main__':
    main()
