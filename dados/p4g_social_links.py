# Respostas dos Social Links do Persona 4 Golden.
# Cada rank tem uma lista de momentos. Cada momento é um dicionário:
#   fala / fala_pt: o que o personagem diz (texto do jogo, em inglês) e a tradução
#   resp / resp_pt: a melhor resposta (texto do jogo) e a tradução; None = qualquer resposta serve
#   pts: pontos da melhor resposta (com uma Persona da mesma arcana)
#   obs: observação opcional (requisitos, alternativas)
#   escolha: lista de (opção_en, opção_pt, efeito) para escolhas de caminho (romance ou amizade)
# Fontes cruzadas: RPG Site, ClutchPoints, GameRiv, Final Weapon, TheGamer.

def m(fala, fala_pt, resp=None, resp_pt=None, pts=None, obs=None, escolha=None):
    return dict(fala=fala, fala_pt=fala_pt, resp=resp, resp_pt=resp_pt, pts=pts, obs=obs, escolha=escolha)

QUALQUER = None

PERSONAGENS = [
{
 'slug': 'chie', 'nome': 'Chie Satonaka', 'arcana': 'A Carruagem', 'arcana_en': 'Chariot', 'numero': 'VII',
 'romance': True,
 'inicio': 'Começa automaticamente em 18 de abril, com a história.',
 'dias': 'Segunda, terça, quinta e sábado. Não aparece em dias de chuva.',
 'local': 'Dias de aula: terraço da escola. Domingos e feriados: lado sul da área comercial.',
 'recompensa': 'No rank 10 você recebe a Wristband, que libera a fusão de Suzuka Gongen e Futsunushi.',
 'romance_nota': 'O romance é decidido no rank 8 para 9.',
 'ranks': [
  ('1 → 2', [
    m("Still, now's the time to train, right?", 'Mesmo assim, agora é hora de treinar, né?', 'Right.', 'Isso mesmo.', 3),
    m('...No?', '...Não?', "I'm cool with it.", 'Por mim, tudo bem.', 3),
  ]),
  ('2 → 3', [
    m('But me, I totally lose it! Kinda funny, huh?', 'Mas eu fico toda descontrolada! Meio engraçado, né?', "It's very feminine.", 'É bem feminino.', 3,
      obs="Alternativa: \"It's cute.\" (é fofo), também +3, mas exige Coragem nível 3."),
  ]),
  ('3 → 4', [
    m('W-well...', 'B-bem...', 'Quit bagging on her.', 'Para de falar mal dela.', 3, obs='Exige Coragem nível 3.'),
    m('What should you do?', 'O que você faz?', 'Crack a joke.', 'Fazer uma piada.', 3,
      obs="Alternativa: \"Hold Chie's hand.\" (segurar a mão da Chie), também +3, mas exige Coragem nível 3."),
  ]),
  ('4 → 5', [
    m('Mmm… The meat and rice just flow through my veins...', 'Hmm… A carne e o arroz correm pelas minhas veias...', 'Looks delicious.', 'Parece delicioso.', 3),
    m("I hope she's not straining herself. Makes you worry, huh?", 'Espero que ela não esteja se esforçando demais. Dá preocupação, né?', "I'll look out for her.", 'Vou ficar de olho nela.', 3),
  ]),
  ('5 → 6', [
    m('What cowards, ganging up on the weak like that!', 'Que covardes, se juntando contra os mais fracos!', 'Exactly.', 'Exatamente.', 3),
    m("We'll grab 'em and make them apologize! Right?", 'Vamos pegar eles e fazer pedirem desculpa! Né?', 'Of course.', 'Claro.', 3),
  ]),
  ('6 → 7', [
    m("Things aren't looking good…", 'As coisas não estão nada bem…', QUALQUER, obs='Qualquer opção serve. A primeira exige Coragem nível 4.'),
    m('I charged in by myself… Caused you trouble...', 'Eu fui sozinha com tudo… Te causei problema...', "It's not trouble.", 'Não foi problema nenhum.', 2),
  ]),
  ('7 → 8', [
    m('I feel like I missed the point...', 'Sinto que não entendi o principal...', "That's the first step.", 'Esse é o primeiro passo.', 3),
  ]),
  ('8 → 9', [
    m("Things aren't looking good…", 'As coisas não estão nada bem…', QUALQUER),
    m('...was that stupid of me?', '...isso foi burrice da minha parte?', 'You protected that kid.', 'Você protegeu aquela criança.', 3),
    m('What to do?', 'O que fazer?', escolha=[
      ('Will you be my girlfriend?', 'Quer namorar comigo?', 'Caminho do romance'),
      ("I'm counting on you.", 'Conto com você.', 'Caminho da amizade')]),
  ]),
  ('9 → 10', [
    m('Oh w-well, how did the room you had back home look?', 'Ah, b-bem, como era o seu quarto na sua antiga casa?', 'It was messier.', 'Era mais bagunçado.', 3, obs='Só no caminho do romance.'),
    m('I was thinking… maybe both of us together…', 'Eu estava pensando… talvez nós dois juntos…', 'That sounds good.', 'Parece uma boa.', 3, obs='Só no caminho do romance.'),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='No caminho da amizade, as escolhas não valem pontos.'),
  ]),
 ]},
{
 'slug': 'yukiko', 'nome': 'Yukiko Amagi', 'arcana': 'A Sacerdotisa', 'arcana_en': 'Priestess', 'numero': 'II',
 'romance': True,
 'inicio': 'Começa em 17 de maio, com a história.',
 'dias': 'Segunda a quinta e alguns domingos. Não aparece em dias de chuva.',
 'local': 'Dias de aula: 1º andar do prédio das salas de aula. Fins de semana e feriados: lado sul da área comercial.',
 'recompensa': 'No rank 10 você recebe o Shrine Charm, que libera a fusão de Amaterasu e Scathach.',
 'romance_nota': 'O romance é decidido no rank 8 para 9.',
 'ranks': [
  ('1 → 2', [
    m('Sensei recommended this book to me because it has details on a bunch of different job licenses...', 'O professor me indicou este livro porque ele explica um monte de licenças profissionais...', 'Going to apply for one?', 'Vai tentar alguma?', 3),
    m('I was thinking something along the lines of an interior decorator… what do you think?', 'Eu estava pensando em algo como decoradora de interiores… o que você acha?', "Sounds good.", 'Parece bom.', 3),
  ]),
  ('2 → 3', [
    m('Even eggs come in so many varieties...', 'Até os ovos têm tantos tipos...', 'Making dinner at the inn?', 'Vai fazer o jantar na pousada?', 3),
    m("So I'm going to get some practice while I can!", 'Então vou praticar enquanto posso!', 'Good luck.', 'Boa sorte.', 3),
    m('W-will… you?', 'V-você… vai?', 'Count me in!', 'Pode contar comigo!', 3, obs='Exige Coragem nível 4.'),
  ]),
  ('3 → 4', [
    m('For some reason, an unusually pungent smell hangs in the air.', 'Por algum motivo, um cheiro forte e estranho paira no ar.', "Let's eat!", 'Vamos comer!', 3, obs='Exige Coragem nível 3.'),
    m('Yukiko looks sad...', 'A Yukiko parece triste...', "There's always next time.", 'Sempre tem uma próxima vez.', 3),
    m("Umm… I'm sorry to drag you around...", 'Hum… desculpa ficar te arrastando por aí...', "I'm having fun.", 'Estou me divertindo.', 3),
  ]),
  ('4 → 5', [
    m('Then the furniture department. I want to look at the desk. Those and the lamps...', 'Depois a seção de móveis. Quero ver a escrivaninha. Ela e as luminárias...', "What's all this for?", 'Para que é tudo isso?', 3),
    m('Those people are from some TV station. They wanted to cover the Amagi Inn.', 'Aquelas pessoas são de uma emissora de TV. Queriam fazer uma reportagem sobre a pousada Amagi.', QUALQUER),
    m("...I'd feel better about leaving.", '...eu me sentiria melhor indo embora.', QUALQUER),
  ]),
  ('5 → 6', [
    m("I wrote down everything I need, so this shouldn't take that long.", 'Anotei tudo o que preciso, então não deve demorar.', 'Gotten any better yet?', 'Já melhorou um pouco?', 2),
    m("But it's not turning out quite like it does in the book, even though I'm following the directions.", 'Mas não está ficando igual ao livro, mesmo seguindo as instruções.', 'Keep practicing.', 'Continue praticando.', 3),
    m('Are they that worried about my cooking…?', 'Eles estão tão preocupados assim com a minha comida…?', 'They care for you.', 'Eles se importam com você.', 3),
  ]),
  ('6 → 7', [
    m("Once I leave this town… I won't be able to come here again, will I…?", 'Quando eu sair desta cidade… não vou poder voltar aqui, né…?', QUALQUER),
    m("They all have the wrong idea… I'm really sorry...", 'Todos entenderam errado… Me desculpa mesmo...', "It's okay.", 'Tudo bem.', 3),
  ]),
  ('7 → 8', [
    m("I'm sorry, I have to go.", 'Desculpa, eu preciso ir.', QUALQUER),
    m('W-was I scary?', 'E-eu fui assustadora?', 'You were cool.', 'Você foi incrível.', 3),
  ]),
  ('8 → 9', [
    m('Are you going to wish for something?', 'Você vai fazer um pedido?', 'For everyone…', 'Por todo mundo…', 3),
    m('I-is it okay… for me to ask…?', 'T-tudo bem… eu perguntar…?', escolha=[
      ('I really like you.', 'Eu gosto muito de você.', 'Caminho do romance'),
      ("You're my friend.", 'Você é minha amiga.', 'Caminho da amizade')]),
  ]),
  ('9 → 10', [
    m('All choices', 'Todas as escolhas', QUALQUER, obs='Tanto no romance quanto na amizade, as escolhas não valem pontos.'),
  ]),
 ]},
{
 'slug': 'rise', 'nome': 'Rise Kujikawa', 'arcana': 'Os Amantes', 'arcana_en': 'Lovers', 'numero': 'VI',
 'romance': True,
 'inicio': 'Começa automaticamente em 23 de julho, depois que a Rise aparece na história.',
 'dias': 'Sexta, sábado e domingo. Não aparece em dias de chuva.',
 'local': 'Dias de aula: 1º andar do prédio das salas de aula. Fins de semana e feriados: lado sul da área comercial.',
 'recompensa': 'No rank 10 você recebe a Signed Photo, que libera a fusão de Kanzeon e Ishtar.',
 'romance_nota': 'O romance é decidido no rank 7 para 8.',
 'ranks': [
  ('1 → 2', [
    m("But it's a little embarrassing to show up alone, you know?", 'Mas é meio vergonhoso aparecer sozinha, sabe?', 'So you don\'t eat out?', 'Então você não come fora?', 3),
  ]),
  ('2 → 3', [
    m("It'll take time to get back, so let's walk around quick!", 'Vai demorar para voltar, então vamos dar uma volta rápida!', 'What are you looking for?', 'O que você está procurando?', 3),
  ]),
  ('3 → 4', [
    m('Rise is worried...', 'A Rise está preocupada...', 'Grab her hand and run.', 'Pegar a mão dela e correr.', 3),
    m('Rise looks desperate…', 'A Rise parece desesperada…', 'Go along with her.', 'Entrar no jogo dela.', 3),
    m("I'm sorry… Lying about marrying you and all…", 'Desculpa… Mentir que ia casar com você e tal…', "I don't mind.", 'Não me importo.', 3),
  ]),
  ('4 → 5', [
    m("Senpai, have you ever thought that you're pushing yourself too far, or that you were just acting…?", 'Senpai, você já sentiu que está se forçando demais, ou que só estava fingindo…?', 'Sometimes.', 'Às vezes.', 3),
    m("You're with me right now because I'm Risette, yeah?", 'Você está comigo agora porque eu sou a Risette, né?', 'No.', 'Não.', 3),
  ]),
  ('5 → 6', [
    m('A fan letter came, you see...', 'Chegou uma carta de fã, sabe...', QUALQUER),
    m('To think I trusted him… I feel betrayed!', 'E eu que confiei nele… Me sinto traída!', QUALQUER),
    m("I gave up on being Risette. I can't meet her expectations…", 'Eu desisti de ser a Risette. Não consigo corresponder às expectativas dela…', 'Having second thoughts?', 'Está repensando?', 3,
      obs="Alternativa: \"She'll understand.\" (ela vai entender), também +3, mas exige Compreensão nível 5."),
    m("Doesn't that sound fun? H-how about it? Haha… ha…", 'Não parece divertido? Q-que tal? Haha… ha…', 'Sounds great.', 'Parece ótimo.', 3),
  ]),
  ('6 → 7', [
    m('She was cute, so I figured she would sell.', 'Ela era bonitinha, então achei que ia vender.', QUALQUER),
    m("You like having such a cute underclassman, right? I'm an ex-idol, after all.", 'Você gosta de ter uma caloura tão fofa, né? Afinal, eu sou ex-idol.', "That part doesn't matter.", 'Isso não importa.', 3),
    m('Rise looks helpless…', 'A Rise parece perdida…', 'Cheer her up.', 'Animar ela.', 3),
  ]),
  ('7 → 8', [
    m("Senpai… I… I don't know why I'm crying...", 'Senpai… eu… eu não sei por que estou chorando...', QUALQUER),
    m("...You sense this is an important moment. There's no turning back.", '...Você sente que este é um momento importante. Não tem volta.', escolha=[
      ('Hold her.', 'Abraçar ela.', 'Caminho do romance'),
      ('Stand there.', 'Ficar parado.', 'Caminho da amizade')]),
  ]),
  ('8 → 9', [
    m('And yet… I felt so angry about it… why do you think that is?', 'E mesmo assim… fiquei com tanta raiva… por que você acha?', 'Risette is Rise, too.', 'A Risette também é a Rise.', 3),
  ]),
  ('9 → 10', [
    m("I'll ask the man himself! So - where do you hide them?", 'Vou perguntar direto pra você! Então, onde você esconde?', QUALQUER, obs='Só no caminho do romance. Na amizade, não há escolhas.'),
  ]),
 ]},
{
 'slug': 'naoto', 'nome': 'Naoto Shirogane', 'arcana': 'A Fortuna', 'arcana_en': 'Fortune', 'numero': 'X',
 'romance': True,
 'inicio': 'Só pode começar depois de 21 de outubro. Fale com a Naoto, depois vá à área comercial norte e fale com um homem de preto perto do restaurante Aiya, escolhendo a primeira opção (exige Conhecimento nível 5). Volte e fale com a Naoto de novo (exige Coragem nível 5).',
 'dias': 'Segunda, terça, quarta, sábado e domingo. Não aparece em dias de chuva.',
 'local': 'Dias de aula: 1º andar do prédio das salas de aula. Domingos e feriados: margem do rio Samegawa.',
 'recompensa': 'No rank 10 você recebe o Detective Badge, que libera a fusão de Yamato-Takeru e Norn.',
 'romance_nota': 'O romance depende de três escolhas: no rank 5 para 6 ("I\'m glad you\'re a girl."), no rank 7 para 8 ("Protect Naoto.") e logo depois ("Because I love you.").',
 'alerta': 'É o Social Link mais apertado do jogo: começa tarde e precisa chegar ao rank 10 antes do prazo do fim de novembro.',
 'ranks': [
  ('1 → 2', [
    m("I'd chalk it up as a prank.", 'Eu consideraria uma brincadeira.', "I'm still worried about you.", 'Mesmo assim, me preocupo com você.', 3),
    m('……….', '……….', QUALQUER),
    m("I don't know about those, but my belongings aren't of any particular value, so…", 'Não sei sobre isso, mas as minhas coisas não têm nenhum valor especial, então…', 'You should be careful.', 'É bom tomar cuidado.', 3),
  ]),
  ('2 → 3', [
    m('Naoto is holding a sealed letter...', 'A Naoto está segurando uma carta lacrada...', 'A challenge for a duel?', 'Um desafio para um duelo?', 3),
    m('How misleading… A sealed letter at a time like this...', 'Que enganoso… Uma carta lacrada numa hora dessas...', QUALQUER),
  ]),
  ('3 → 4', [
    m('Naoto is holding a card.', 'A Naoto está segurando um cartão.', "That 'Card' again?", "Aquele 'cartão' de novo?", 3),
    m("I haven't the time to waste on this...", 'Não tenho tempo para perder com isso...', QUALQUER),
    m('But… to ignore it only makes me angry!', 'Mas… ignorar só me deixa com raiva!', "Let's catch him together.", 'Vamos pegar ele juntos.', 3),
  ]),
  ('4 → 5', [
    m('Sigh… What should I do…?', 'Ai… O que eu faço…?', 'Burn it.', 'Queime isso.', 3, obs='Essa pergunta pode não aparecer, dependendo do andamento da história.'),
    m('Eating letters with a red face…? This is...?', 'Comendo cartas com a cara vermelha…? Isso é...?', 'A mailbox.', 'Uma caixa de correio.', 3),
    m('Grampa had this? Why did he keep it…?', 'O vovô tinha isso? Por que ele guardou…?', 'Good, you got it back.', 'Que bom, você recuperou.', 3),
    m('I, er… I think I\'ll let this lay out… And, umm, if possible…', 'Eu, hã… acho que vou deixar isso de lado… E, hum, se possível…', "Let's do it.", 'Vamos nessa.', 3),
  ]),
  ('5 → 6', [
    m('Why you, though…?', 'Mas por que você…?', 'Because I looked reliable.', 'Porque eu pareço confiável.', 3),
    m('When the banks close, the fruit tree grows. By the large seven at the third is the spot I chose.', 'Quando os bancos fecham, a árvore frutífera cresce. Junto ao grande sete, no terceiro, é o lugar que escolhi.', 'The numbers are important.', 'Os números são importantes.', 3),
    m('……...', '……...', "Your gender doesn't matter.", 'O seu gênero não importa.', 3,
      obs="Para o romance, escolha \"I'm glad you're a girl.\" (que bom que você é menina). Sem essa escolha, o romance fica impossível."),
  ]),
  ('6 → 7', [
    m("Perhaps the 'minus' part is important...", "Talvez a parte do 'menos' seja importante...", "Subtract '40' and '4'?", "Subtrair '40' e '4'?", 3),
    m("I feel that… I'm undergoing a change.", 'Sinto que… estou passando por uma mudança.', "Don't be afraid.", 'Não tenha medo.', 3),
  ]),
  ('7 → 8', [
    m('We may be able to catch him in the act.', 'Talvez a gente consiga pegar ele no flagra.', 'You seem happy.', 'Você parece feliz.', 3),
    m('The man brandished a knife.', 'O homem saca uma faca.', escolha=[
      ('Protect Naoto.', 'Proteger a Naoto.', 'Necessário para o romance'),
      ('Run with Naoto.', 'Fugir com a Naoto.', 'Caminho da amizade')]),
    m('Why…!?', 'Por quê…!?', escolha=[
      ('Because I love you.', 'Porque eu te amo.', 'Caminho do romance'),
      ("Because we're friends.", 'Porque somos amigos.', 'Caminho da amizade')]),
  ]),
  ('8 → 9', [
    m("A place I'd be fond of…?", 'Um lugar de que eu gostaria…?', 'Somewhere high.', 'Um lugar alto.', 3),
    m("Next, what I 'can't stand' to do. There are several possibilities, but…", "Agora, o que eu 'não suporto' fazer. Tem várias possibilidades, mas…", 'Throwing things away?', 'Jogar coisas fora?', 3),
  ]),
  ('9 → 10', [
    m('All choices', 'Todas as escolhas', QUALQUER, obs='As escolhas não valem pontos. No romance, responder "I like it higher." libera uma roupa extra da Naoto no encontro de Natal.'),
  ]),
 ]},
{
 'slug': 'marie', 'nome': 'Marie', 'arcana': 'Éon', 'arcana_en': 'Aeon', 'numero': '✦',
 'romance': True,
 'inicio': 'Pode começar a qualquer momento depois de 18 de abril, visitando a Velvet Room. Se houver outro evento no mesmo dia, saia e entre de novo.',
 'dias': 'Quarta, sábado, domingo e feriados. Não aparece em dias de chuva.',
 'local': 'Encontre a Marie na Velvet Room.',
 'recompensa': 'No rank 10 você recebe o Bamboo Comb, que libera a fusão de Kaguya, e acesso a uma dungeon secreta extra.',
 'romance_nota': 'O romance é decidido no rank 8 para 9.',
 'alerta': 'O rank 4 para 5 só fica disponível depois que a Rise entra no grupo, em 24 de julho. Para liberar a dungeon extra do Golden, chegue ao rank 10 antes de 23 de dezembro.',
 'ranks': [
  ('1 → 2', [
    m('All choices', 'Todas as escolhas', QUALQUER, obs='Há muitas escolhas, mas nenhuma vale pontos.'),
  ]),
  ('2 → 3', [
    m('Hey, what do you do in the city?', 'Ei, o que você faz na cidade?', 'People watch.', 'Fico olhando as pessoas.', 3),
    m('Huh? Me too?', 'Hã? Eu também?', "You're not going?", 'Você não vai?', 3),
  ]),
  ('3 → 4', [
    m("You don't get tired of it?", 'Você não cansa disso?', "It's fun.", 'É divertido.', 3),
  ]),
  ('4 → 5', [
    m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.'),
  ]),
  ('5 → 6', [
    m('...will this help?', '...isso vai ajudar?', "It's made of bamboo.", 'É feito de bambu.', 3),
  ]),
  ('6 → 7', [
    m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.'),
  ]),
  ('7 → 8', [
    m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.'),
  ]),
  ('8 → 9', [
    m('Hey, can we make more? More memories...', 'Ei, a gente pode fazer mais? Mais lembranças...', "I'll help.", 'Eu te ajudo.', 3),
    m('...why?', '...por quê?', escolha=[
      ('Because I love you.', 'Porque eu te amo.', 'Caminho do romance'),
      ("Because you're my friend.", 'Porque você é minha amiga.', 'Caminho da amizade')]),
    m("...I won't believe just words.", 'Só palavras não vão me convencer.', escolha=[
      ('Hug her.', 'Abraçar ela.', 'Confirma o romance'),
      ("Don't hug her.", 'Não abraçar.', 'Volta para a amizade')]),
  ]),
  ('9 → 10', [
    m('Marie is looking around your room...', 'A Marie está olhando o seu quarto...', "What's wrong?", 'O que foi?', 3, obs='Só no caminho do romance.'),
    m("Memories so fun, I won't care about the past any more.", 'Lembranças tão boas que eu nem vou ligar mais para o passado.', 'Leave it to me.', 'Pode deixar comigo.', 3, obs='Só no caminho do romance.'),
    m("...I wouldn't have been able to do that on my own. I only realized that because of you.", '...eu não teria conseguido sozinha. Só percebi isso por sua causa.', 'It was fun.', 'Foi divertido.', 3, obs='Só no caminho da amizade.'),
  ]),
 ]},
{
 'slug': 'ai', 'nome': 'Ai Ebihara', 'arcana': 'A Lua', 'arcana_en': 'Moon', 'numero': 'XVIII',
 'romance': True,
 'inicio': 'Leve o Social Link da Força (Kou ou Daisuke) até o rank 4. Depois disso, a Ai te chama para matar aula (exige Coragem nível 3).',
 'dias': 'Quarta, quinta e sexta.',
 'local': '1º andar do prédio das salas de aula.',
 'recompensa': 'No rank 10 você recebe o Compact, que libera a fusão de Sandalphon.',
 'romance_nota': 'No rank 5 para 6, você escolhe entre o caminho normal e o de "namoro temporário". O namoro temporário termina mal; o caminho normal mantém o romance de verdade no rank 10. Cuidado: este Social Link pode ser quebrado para sempre.',
 'ranks': [
  ('1 → 2', [
    m("Hmm, doesn't look like they've gotten anything new in...", 'Hmm, parece que não chegou nada novo...', "We'll have to come back.", 'A gente volta outro dia.', 3),
    m('Buy me an iced latte.', 'Me compra um café gelado.', 'Buy it yourself.', 'Compra você.', 3),
    m('They should get rid of all the salespeople...', 'Deviam se livrar de todos os vendedores...', QUALQUER),
  ]),
  ('2 → 3', [
    m('What should we do instead?', 'O que a gente faz então?', "Let's just chill.", 'Vamos só relaxar.', 3),
    m('Looking at it from your perspective...', 'Olhando do seu ponto de vista...', QUALQUER),
  ]),
  ('3 → 4', [
    m('The conversation is getting more and more vulgar…', 'A conversa está ficando cada vez mais grosseira…', 'Stop them.', 'Fazer eles pararem.', 3),
    m('…….', '…….', "Hey, let's go.", 'Ei, vamos embora.', 3),
  ]),
  ('4 → 5', [
    m('Th-thank you for that, last time...', 'O-obrigada por aquilo, da outra vez...', "You're welcome.", 'De nada.', 2),
    m("Do you think maybe I'm his type?...", 'Você acha que eu faço o tipo dele?...', 'Have a little confidence.', 'Tenha um pouco de confiança.', 3),
    m("All I need you to do is… ask him what's his type.", 'Só preciso que você… pergunte qual é o tipo dele.', 'No problem.', 'Sem problema.', None, obs='Não vale pontos, mas faz o Social Link avançar.'),
  ]),
  ('5 → 6', [
    m("But if I can't be loved, then what's the point?!", 'Mas se ninguém pode me amar, qual é o sentido?!', QUALQUER),
    m("It's not like I have any other redeeming qualities…", 'Até parece que eu tenho alguma outra qualidade…', QUALQUER),
    m('Haha, just kidding...', 'Haha, brincadeira...', escolha=[
      ('……', '(ficar em silêncio)', 'Caminho normal (recomendado)'),
      ("I'll be your boyfriend.", 'Eu namoro você.', 'Namoro temporário')]),
    m("Hey… why don't you and I just go out?", 'Ei… por que a gente não namora?', escolha=[
      ('Are you sure about that?', 'Tem certeza disso?', 'Caminho normal (recomendado)'),
      ('Sounds good.', 'Parece bom.', 'Namoro temporário')]),
  ]),
  ('6 → 7', [
    m("I'm sorry. I don't mean to keep making you hang out with me...", 'Desculpa. Não quero ficar te obrigando a sair comigo...', "I don't mind.", 'Não me importo.', 3, obs='Caminho normal.'),
    m('I wonder why…?', 'Por que será…?', "Because we're friends.", 'Porque somos amigos.', 3, obs='Caminho normal.'),
  ]),
  ('7 → 8', [
    m('He was just.. A normal, good guy...', 'Ele era só… um cara normal e legal...', 'Happens all the time.', 'Isso acontece o tempo todo.', 3, obs='Caminho normal.'),
  ]),
  ('8 → 9', [
    m("Things don't look good… you feel Ai is in danger.", 'As coisas não estão boas… você sente que a Ai está em perigo.', 'Help her.', 'Ajudar ela.', None, obs='Caminho normal.'),
    m('Uh… sorry, was that unnecessary?', 'Hã… desculpa, aquilo foi desnecessário?', 'Are you alright?', 'Você está bem?', 3, obs='Caminho normal.'),
  ]),
  ('9 → 10', [
    m('What will you do?', 'O que você vai fazer?', escolha=[
      ('Accept it.', 'Aceitar.', 'Caminho do romance'),
      ('Reject her.', 'Recusar.', 'Caminho da amizade')]),
  ]),
 ]},
]
