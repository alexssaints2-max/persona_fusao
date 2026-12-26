"""Respostas rank a rank dos Social Links do Persona 3 Reload. Mesmo formato de p5r_respostas.py.
lig: data da ligação (texto) ou True. Fontes cruzadas: RPG Site e ClutchPoints."""

def r(fala, fala_pt, resp, resp_pt, pts, alt=None, lig=False):
    return dict(fala=fala, fala_pt=fala_pt, resp=resp, resp_pt=resp_pt, pts=pts, alt=alt, escolha=None, lig=lig)

def e(fala, fala_pt, escolha):
    return dict(fala=fala, fala_pt=fala_pt, resp=None, resp_pt=None, pts=None, alt=None, escolha=escolha, lig=False)

def livre(situacao='Nenhuma resposta muda os pontos neste rank.'):
    return dict(situacao=situacao, livre=True)

def req(texto):
    return dict(situacao='Requisito: ' + texto, livre=True, req=True)

RESPOSTAS = {
'yukari': dict(
  dias='Segunda, quarta, quinta e sábado, depois da aula (só em dia de aula).',
  local='Sala 2-F, na Gekkoukan.',
  inicio='A partir de 25 de julho, depois da viagem a Yakushima. Exige Charm (Charme) no nível máximo (6, Charismatic).',
  recompensa='No rank 10 você ganha a Yukari\'s Strap, que libera a fusão de Cybele.',
  romance='O romance é decidido no rank 9.',
  alerta='Assistir a um filme com a Yukari à noite, no dormitório, rende pontos extras com ela e aumenta o Charm.',
  ranks=[
    ('1', [req('Charm (Charme) nível 6 (Charismatic).'), livre('Qualquer resposta serve no rank 1.')]),
    ('1 → 2', [
      r("I think I'll go with the gerberas. What color do you think should I get?", 'Acho que vou levar as gérberas. Que cor você acha que eu devo pegar?', 'Cute pink.', 'Rosa fofo.', 3),
      r("Oh, wait, you've never seen my room, have you?", 'Ah, espera, você nunca viu o meu quarto, né?', "That's mean.", 'Que maldade.', 1),
    ]),
    ('2 → 3', [livre()]),
    ('3 → 4', [r('Sorry.', 'Desculpa.', 'Are you okay?', 'Você está bem?', 3)]),
    ('4 → 5', [r("I didn't need your help!", 'Eu não precisava da sua ajuda!', "I'm sorry.", 'Desculpa.', 3, 'As escolhas no Wilduck Burger e na briga antes disso não mudam os pontos.')]),
    ('5 → 6', [
      r('Thanks for your help back then. I really appreciate it.', 'Obrigada pela ajuda daquela vez. Agradeço muito.', "You're quite welcome.", 'Não há de quê.', 1, '"Anytime." (quando precisar) e "Thank you, too." (obrigado a você também) também dão +1.'),
      r('Y\'know, if people assumed we were dating…', 'Sabe, se as pessoas achassem que a gente está namorando…', "I wouldn't mind.", 'Eu não me importaria.', 1),
    ]),
    ('6 → 7', [r("We could have lunch outdoors. Maybe we'll see a deer or something.", 'A gente podia almoçar ao ar livre. Talvez até veja um cervo.', "Let's go just the two of us.", 'Vamos só nós dois.', 3, '"Sounds good." (parece bom) também dá +3.')]),
    ('7 → 8', [r("Why don't you come help me pick something out?", 'Por que você não vem me ajudar a escolher uma coisa?', 'All right.', 'Tudo bem.', 3)]),
    ('8 → 9', [
      r('……', '……', '……', '(Ficar em silêncio.)', 3),
      e('What do you really think of me?', 'O que você realmente pensa de mim?', [('I love you.', 'Eu te amo.', 'começa o romance'), ("You're a precious friend.", 'Você é uma amiga preciosa.', 'caminho de amizade')]),
    ]),
    ('9 → 10', [r("Wait, I didn't mean it like that! Don't get the wrong idea, okay!?", 'Espera, não foi isso que eu quis dizer! Não vá entender errado, tá!?', 'Too late.', 'Tarde demais.', 3, 'No caminho de amizade, em "If only someone would come with me…" (se alguém fosse comigo…), responda "I\'ll go." (eu vou), +2.')]),
    ('Ligações', [
      r(None, 'Ela pergunta se você gosta de azuki daifuku.', 'I love it.', 'Adoro.', 3, lig='13/9'),
      r(None, 'Ela fala sobre manter o namoro em segredo.', 'Probably not.', 'Provavelmente não.', 3, '"Some people do." (algumas pessoas fazem isso) também dá +3.', lig='25/10'),
    ]),
  ]),
'mitsuru': dict(
  dias='Terça, quinta e sábado, depois da aula (só em dia de aula).',
  local='1º andar da Gekkoukan, perto da sala dos professores.',
  inicio='A partir de 21 de novembro. Exige Academics (Estudos) no nível máximo (6, Genius).',
  recompensa='No rank 10 você ganha a Motorcycle Key (chave da moto), que libera a fusão de Alilat.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [req('Academics (Estudos) nível 6 (Genius).'), livre('Qualquer resposta serve no rank 1.')]),
    ('1 → 2', [livre()]),
    ('2 → 3', [
      r('Sometimes my own ignorance truly astounds me…', 'Às vezes a minha própria ignorância me espanta…', 'Why not give it a try?', 'Por que não experimenta?', 1),
      r("Maybe he's just maturing…", 'Talvez ele só esteja amadurecendo…', 'Are you happy?', 'Você está feliz?', 3),
      r("It's the most peculiar feeling.", 'É a sensação mais estranha.', "Maybe you're anxious.", 'Talvez você esteja ansiosa.', 1),
    ]),
    ('3 → 4', [
      r("In just a short while, we'll be looking back on…", 'Daqui a pouco, a gente vai olhar para trás e…', 'Did something happen?', 'Aconteceu alguma coisa?', 1),
      r('What does marriage mean to you?', 'O que o casamento significa para você?', "It's all for love.", 'É tudo por amor.', 3),
    ]),
    ('4 → 5', [
      r('It seems a lot of thought goes into the design…', 'Parece que pensaram muito no design…', 'Glad you enjoyed it.', 'Que bom que você gostou.', 3),
      r("I don't regret it. Even now, I spend my time…", 'Não me arrependo. Até hoje, passo o meu tempo…', "Let's go for a ride.", 'Vamos dar uma volta.', 3),
    ]),
    ('5 → 6', [r("So… I won't run from my fate.", 'Então… não vou fugir do meu destino.', "I'll do something about it.", 'Eu vou dar um jeito nisso.', 3, 'Nas outras perguntas deste rank, "Need some help?" (precisa de ajuda?) e "Is it really?" (é mesmo?) dão +1.')]),
    ('6 → 7', [r('Or… is that too selfish a request?', 'Ou… é um pedido egoísta demais?', "I don't mind at all.", 'Não me importo nem um pouco.', 3)]),
    ('7 → 8', [
      r('Talking to you has become something of an outlet…', 'Conversar com você virou uma espécie de desabafo…', 'Vent all you want.', 'Desabafa o quanto quiser.', 1),
      r('How dare you say that!?', 'Como você ousa dizer isso!?', "Don't insult her father!", 'Não insulte o pai dela!', 3),
      r('Please excuse me.', 'Com licença.', "Don't give in.", 'Não desista.', 3),
    ]),
    ('8 → 9', [
      r("I'm sorry for what happened last time.", 'Desculpe pelo que aconteceu da última vez.', 'It made me happy.', 'Aquilo me deixou feliz.', 3),
      e("…I feel like I'm going to die of embarrassment.", '…Sinto que vou morrer de vergonha.', [('I love you too.', 'Eu também te amo.', 'começa o romance'), ("I'm sorry, but…", 'Desculpe, mas…', 'caminho de amizade')]),
    ]),
    ('9 → 10', [r("When this is all over, let's take this motorcycle and…", 'Quando tudo isso acabar, vamos pegar esta moto e…', 'Great idea.', 'Ótima ideia.', 2, 'Caminho de amizade. No romance, "I\'m fine with the back." (pode ser na garupa) dá +1.')]),
  ]),
'fuuka': dict(
  dias='Segunda, sexta e sábado, depois da aula (só em dia de aula).',
  local='Corredor do 2º andar da Gekkoukan.',
  inicio='A partir de meados de junho, depois de começar o Social Link do clube de artes (Keisuke, Fortune). Exige Courage (Coragem) no nível máximo (6, Badass).',
  recompensa='No rank 10 você ganha os Headphones (fones de ouvido), que liberam a fusão de Scathach.',
  romance='O caminho do romance se abre no rank 7 e é decidido no rank 9.',
  ranks=[
    ('1', [req('Courage (Coragem) nível 6 (Badass) e o Social Link do Keisuke (Fortune) já começado.'), livre('Qualquer resposta serve no rank 1.')]),
    ('1 → 2', [
      r('Maybe I should give him some food. What do you think?', 'Talvez eu devesse dar comida para ele. O que você acha?', 'Sure.', 'Claro.', 3),
      r("I don't think I can do this alone. Can I… count on you to help?", 'Acho que não consigo sozinha. Posso… contar com a sua ajuda?', 'Sure thing.', 'Pode contar.', 3),
    ]),
    ('2 → 3', [
      r("I still don't have a feel for how much salt to add.", 'Ainda não sei direito quanto sal colocar.', 'Just a dash or two.', 'Só uma pitadinha.', 3),
      r("O-Oh, sorry. I know you're just trying to help me…", 'A-Ah, desculpa. Sei que você só está tentando me ajudar…', 'Just take it slow.', 'Vai com calma.', 3),
    ]),
    ('3 → 4', [
      r("And it's not like I have any other redeeming qualities.", 'E não é como se eu tivesse outras qualidades.', "You're a hard worker.", 'Você é esforçada.', 1),
      r("Not to mention that I'm kind of embarrassed about it all.", 'Sem falar que tenho um pouco de vergonha disso tudo.', "That's not true.", 'Isso não é verdade.', 3),
    ]),
    ('4 → 5', [
      r('W-Well… How is it?', 'E-E aí… Como está?', 'You did a great job.', 'Você mandou muito bem.', 3),
      r("Because, I don't think I could have made it this far without you.", 'Porque acho que eu não teria chegado até aqui sem você.', "I'm glad I could help.", 'Que bom que pude ajudar.', 1),
      r('That might be the reason why I made such good rice balls.', 'Talvez por isso eu tenha feito bolinhos de arroz tão bons.', 'Can you make more sometime?', 'Faz mais um dia desses?', 3),
    ]),
    ('5 → 6', [
      r("I promise I'm going to do the best I can. So can I count on you?", 'Prometo que vou dar o meu melhor. Então posso contar com você?', 'Of course.', 'Claro.', 3),
      r("I know I don't seem very reliable, but I want to make myself a useful member of the team.", 'Sei que não pareço muito confiável, mas quero ser útil para a equipe.', "That's the spirit.", 'É assim que se fala.', 3),
    ]),
    ('6 → 7', [
      r('She even threatened to show my parents…', 'Ela até ameaçou mostrar para os meus pais…', "That's messed up.", 'Isso é muito errado.', 1),
      e("I'm sure it's because you're our leader.", 'Com certeza é porque você é o nosso líder.', [('Is that the only reason?', 'É só por isso?', 'abre o caminho do romance'), ("That's probably it.", 'Deve ser isso.', 'caminho de amizade')]),
    ]),
    ('7 → 8', [livre('Qualquer resposta serve: todas dão +1.')]),
    ('8 → 9', [e('……', '……', [('I love you, Fuuka.', 'Eu te amo, Fuuka.', 'começa o romance, +3'), ("We'll always be friends.", 'Sempre seremos amigos.', 'caminho de amizade')])]),
    ('9 → 10', [
      r("As long as I have you… I don't think I'll lose my way.", 'Enquanto eu tiver você… acho que não vou me perder.', "I'm always here for you.", 'Estou sempre aqui por você.', 3, 'Só no romance.'),
      r('So… what do you think?', 'E então… o que você acha?', 'I love them!', 'Adorei!', 3, 'No caminho de amizade, a mesma resposta vale depois de "Remember how I told you I was pretty good with machines?" (lembra que eu disse que sou boa com máquinas?).'),
    ]),
    ('Ligações', [
      r('Do you like sweets?', 'Você gosta de doces?', 'I do.', 'Gosto.', 3, '"Never thought about it." (nunca pensei nisso) também dá +3.', lig='28/6'),
      r('What do you usually do on your days off?', 'O que você costuma fazer nos dias de folga?', 'Spend time with friends.', 'Passo o tempo com os amigos.', 3, '"Stay in my room." (fico no quarto) também dá +3.', lig='3/8'),
    ]),
  ]),
'kenji': dict(
  dias='Terça, quinta e sexta, depois da aula. Não aparece nas semanas de prova.',
  local='Sala 2-F, na Gekkoukan.',
  inicio='Começa sozinho em 22 de abril, com a história. Não tem como perder.',
  recompensa='No rank 10 você ganha o Handmade Choker (gargantilha feita à mão), que libera a fusão de Futsunushi.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Qualquer resposta serve.')]),
    ('1 → 2', [
      r("Can you, like just waltz on into Takeba-san's room…", 'Você pode, tipo, entrar no quarto da Takeba-san assim…', "That's a secret.", 'É segredo.', 1, '"No way." (de jeito nenhum) também dá +1.'),
      r("I'm more into older women. How 'bout you?", 'Eu curto mais mulheres mais velhas. E você?', 'I like them all!', 'Gosto de todas!', 1, '"I\'m into older women, too." (também curto mais velhas) também dá +1.'),
    ]),
    ('2 → 3', [
      r("Maaan… I'm so sick of this, dude.", 'Caaara… tô de saco cheio disso, mano.', 'What, of life?', 'Do quê, da vida?', 3),
      r("Okay, that settles it. I'm gonna get myself a…", 'Pronto, decidido. Vou arrumar uma…', 'Good luck!', 'Boa sorte!', 1),
    ]),
    ('3 → 4', [r("I'm gonna go ask Ms. Kanou out! Like, right now!", 'Vou chamar a professora Kanou para sair! Tipo, agora!', 'Good luck!', 'Boa sorte!', 3)]),
    ('4 → 5', [r("Yeah, good-looking people just flock together, y'know?", 'É, gente bonita anda junto, sabe?', 'Okay…', 'Tá bom…', 3)]),
    ('5 → 6', [r("I mean, getting into college is pretty important, don't ya think?", 'Tipo, entrar na faculdade é bem importante, não acha?', "I've got plans already.", 'Já tenho planos.', 3)]),
    ('6 → 7', [
      r("I can't eat…", 'Não consigo comer…', 'What happened?', 'O que aconteceu?', 1),
      r("I saw a magazine in Emiri's room. Guess what it was?", 'Vi uma revista no quarto da Emiri. Adivinha qual era?', 'Bride-to-Be?', 'Revista de noivas?', 1),
      r("You think that's a good plan?", 'Você acha que é um bom plano?', 'Congrats!', 'Parabéns!', 1),
    ]),
    ('7 → 8', [
      r('Hey man. Sorry to make you come here. I um…', 'E aí, cara. Foi mal te fazer vir aqui. Eu, é…', 'Are you in trouble?', 'Você está encrencado?', 3),
      r("And now she's being transferred to a school in Kyushu.", 'E agora ela vai ser transferida para uma escola em Kyushu.', 'You should go with her.', 'Você devia ir com ela.', 1, '"You two should talk it out." (vocês deviam conversar) também dá +1.'),
    ]),
    ('8 → 9', [r('I was so excited about going with her that I…', 'Eu estava tão animado de ir com ela que…', 'Let me handle this!', 'Deixa comigo!', 3)]),
    ('9 → 10', [r("Man, it's always a blast hanging out with you.", 'Cara, é sempre muito bom sair com você.', 'Want me to find you a girl?', 'Quer que eu arrume uma garota para você?', 3)]),
    ('Ligações', [
      r('Well? Whaddaya think? Perfect Plan, right?', 'E aí? Que tal? Plano perfeito, né?', "I've got a better plan…", 'Tenho um plano melhor…', 3, lig='26/4'),
      r(None, 'Ele acha que a garota está com medo de pegar a doença dele.', "No, it's not.", 'Não, não é isso.', 3, lig='5/5'),
      r('Do you think I can make her happy?', 'Você acha que eu consigo fazer ela feliz?', "You'll do fine.", 'Você vai se sair bem.', 3, lig='24/5'),
      r('Can you just… forget that ever happened?', 'Dá para você… esquecer que isso aconteceu?', 'Sure.', 'Claro.', 3, 'Só com o rank 8 ou mais. "Forget what happened?" (esquecer o quê?) também dá +3.', lig='5/8'),
    ]),
  ]),
'aigis': dict(
  dias='Depois da aula, na sala 2-F. As fontes não concordam sobre os dias da semana; a sexta-feira aparece em todas.',
  local='Sala 2-F, na Gekkoukan.',
  inicio='A partir de 8 de janeiro, depois da aula. Não tem requisito.',
  recompensa='No rank 10, libera a fusão de Metatron.',
  romance='O caminho do romance se abre no rank 8 e é decidido no rank 9.',
  alerta='Comece logo em 8 de janeiro: sobra pouco tempo no calendário para chegar ao rank 10.',
  ranks=[
    ('1', [livre('Qualquer resposta serve no rank 1.')]),
    ('1 → 2', [r('What about you? Do you…like it here?', 'E você? Você… gosta daqui?', 'I like it here.', 'Gosto daqui.', 3)]),
    ('2 → 3', [r('……', '……', "That's not true.", 'Isso não é verdade.', 1)]),
    ('3 → 4', [r('Being separated from a loved one can be very distressing…', 'Ficar longe de quem a gente ama pode ser muito angustiante…', 'All right.', 'Tudo bem.', 3)]),
    ('4 → 5', [r("It seems that living is something that can't be done alone.", 'Parece que viver é algo que não se faz sozinho.', 'You might be right.', 'Talvez você tenha razão.', 3)]),
    ('5 → 6', [r('Did I do something wrong?', 'Eu fiz algo errado?', 'He thought I was your boyfriend.', 'Ele achou que eu era seu namorado.', 3)]),
    ('6 → 7', [livre()]),
    ('7 → 8', [
      r('I was just curious.', 'Só fiquei curiosa.', "I'm doing it now.", 'Estou fazendo isso agora.', 3),
      e('Why are you so important to me?', 'Por que você é tão importante para mim?', [("It's love.", 'É amor.', 'abre o caminho do romance'), ("Because we're friends.", 'Porque somos amigos.', 'caminho de amizade')]),
    ]),
    ('8 → 9', [
      r('January 31st…', '31 de janeiro…', "You're right.", 'Você tem razão.', 3),
      e("I love you so much… that I feel like I'm going to break down somehow…", 'Eu te amo tanto… que sinto que vou quebrar de algum jeito…', [('I love you, too.', 'Eu também te amo.', 'começa o romance'), ("Sorry, but I can't…", 'Desculpa, mas não posso…', 'caminho de amizade')]),
    ]),
    ('9 → 10', [livre()]),
  ]),
}
