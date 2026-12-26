"""Respostas rank a rank dos Confidants do Persona 5 Royal.
Cada momento: r(fala do jogo em inglês, tradução da fala, melhor resposta em inglês, tradução, pontos, outras opções, lig=ligação do Royal)
ou e(fala, tradução, [(opção_en, opção_pt, efeito)]) para escolhas de caminho.
Pontos contam com uma Persona da mesma arcana. Fontes cruzadas: RPG Site e ClutchPoints."""

def r(fala, fala_pt, resp, resp_pt, pts, alt=None, lig=False):
    return dict(fala=fala, fala_pt=fala_pt, resp=resp, resp_pt=resp_pt, pts=pts, alt=alt, escolha=None, lig=lig)

def e(fala, fala_pt, escolha):
    return dict(fala=fala, fala_pt=fala_pt, resp=None, resp_pt=None, pts=None, alt=None, escolha=escolha, lig=False)

def livre(situacao='Nenhuma resposta muda os pontos neste rank.'):
    return dict(situacao=situacao, resp=None, resp_pt=None, pts=None, alt=None, escolha=None, livre=True)

LIG = 'Ligação (só no Royal): '

def req(texto):
    return dict(situacao='Requisito: ' + texto, resp=None, resp_pt=None, pts=None, alt=None, escolha=None, livre=True, req=True)

RESPOSTAS = {
'ryuji': dict(
  dias='Todos os dias, de dia. Em dias de chuva, também à noite.',
  local='Escada do 2º andar da Shujin, perto da sua sala. Nos dias de folga, no fliperama da Central Street, em Shibuya.',
  inicio='Começa automaticamente em 12 de abril, com a história.',
  recompensa='No rank 10, libera a fusão de Chi You e a segunda evolução da Persona do Ryuji: Captain Kidd vira Seiten Taisei.',
  alerta='O rank 7 só acontece depois que o Ryuji manda uma mensagem à noite chamando você. Se a sua noite estiver livre, aceite.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      r("Plus, maybe then I'll be able to help out a little more.", 'E aí talvez eu consiga ajudar um pouco mais.', "I'm counting on you.", 'Conto com você.', 3, '"You seem pretty excited." (você parece bem animado) também dá +3.'),
      r('……', '(silêncio)', 'Do you want to go back?', 'Você quer voltar?', 2, '"Do you regret it?" (você se arrepende?) também dá +2.'),
      r("Ugh… I should've kept up my running.", 'Putz… Eu devia ter continuado correndo.', "You're already fast enough.", 'Você já é rápido o bastante.', 2, '"Are your legs okay?" e "It\'s never too late, man." também dão +2.', lig=True),
    ]),
    ('2 → 3', [
      r('……', '(silêncio)', "Let's not fight.", 'Vamos não brigar.', 2),
      r("That don't got anything to do with this…", 'Isso não tem nada a ver com essa parada…', 'Calm down, Ryuji.', 'Calma, Ryuji.', 3),
      r('I get pissed off so damn easily. I really gotta work on that.', 'Eu me irrito fácil pra caramba. Preciso mesmo dar um jeito nisso.', "I can't exactly blame you.", 'Não dá para te culpar.', 2, lig=True),
    ]),
    ('3 → 4', [
      r("But for some reason it don't look like he's gettin' along with the others.", 'Mas sei lá por quê, parece que ele não tá se dando bem com os outros.', 'Are you worried about him?', 'Você está preocupado com ele?', 3),
      r("It's good they're keepin' their heads low now though. I don't want 'em endin' up like me.", 'Ainda bem que eles tão na moita agora. Não quero que acabem que nem eu.', 'I know how you feel.', 'Sei como você se sente.', 3, '"But you\'re doing great." (mas você está indo muito bem) também dá +3.'),
    ]),
    ('4 → 5', [
      r('Oh yeah! You bring your stuff?', 'Ah, é! Trouxe as suas coisas?', 'Protein powder?', 'Proteína em pó?', 3),
      r('…Good for them.', '…Bom pra eles.', 'You seem conflicted.', 'Você parece dividido.', 2, '"Do you want to rejoin?" (quer voltar para a equipe?) também dá +2.'),
      r("But I'm still worried 'bout their advisor, Yamauchi…", 'Mas ainda tô preocupado com o técnico deles, o Yamauchi…', "So he's an asshole?", 'Então ele é um babaca?', 3),
      r("But I mean, if anything happens, I know you got my back…", 'Mas, tipo, se rolar alguma coisa, sei que você tá comigo…', "Don't worry. I gotcha.", 'Relaxa. Tô contigo.', 2, lig=True),
    ]),
    ('5 → 6', [
      r('You got any ideas?', 'Tem alguma ideia?', 'We can train at my place.', 'A gente pode treinar lá em casa.', 3),
      r("Huh? That's a load of bull!", 'Hã? Isso é papo furado!', 'You guys should trust Nakaoka.', 'Vocês deviam confiar no Nakaoka.', 3, '"This is no time for arguing." (não é hora de discutir) também dá +3.'),
      r("You get what I'm tryin' to say, yeah?", 'Sacou o que eu tô querendo dizer, né?', 'Absolutely.', 'Com certeza.', 3, '"More or less." (mais ou menos) também dá +3.'),
      r('And Nakaoka can get weirdly stubborn sometimes…', 'E o Nakaoka às vezes fica teimoso de um jeito estranho…', "So he should've punched back?", 'Então ele devia ter revidado?', 2, lig=True),
    ]),
    ('6 → 7', [
      r("If we don't do something quick, Yamauchi's gonna get rid of Takeishi too…", 'Se a gente não fizer alguma coisa rápido, o Yamauchi vai se livrar do Takeishi também…', "Let's talk to Takeishi.", 'Vamos falar com o Takeishi.', 3),
      r("I know that ain't the coolest thing to say, but it's how I feel.", 'Sei que não é a coisa mais maneira de se dizer, mas é o que eu sinto.', "I think it's cool, Ryuji.", 'Acho isso maneiro, Ryuji.', 3),
      r("Besides… I doubt those guys are gonna listen to anything I say…", 'Além disso… duvido que aqueles caras vão me ouvir…', 'Never know until you try.', 'Só dá para saber tentando.', 2, lig=True),
    ]),
    ('7 → 8', [
      r('You saw that, right? That was some serious violence!', 'Você viu, né? Aquilo foi violência pesada!', 'Things turned out for the best.', 'No fim, deu tudo certo.', 3, '"You deserved it." (você mereceu) também dá +3.'),
      r('…Thanks.', '…Valeu.', 'All I did was watch.', 'Eu só assisti.', 3),
      r("It's kinda like I was doin' a sprint… and you were runnin' next to me.", 'É tipo como se eu tivesse correndo uma prova de velocidade… e você correndo do meu lado.', "You weren't cool though.", 'Mas você não foi nada maneiro.', 3),
      r("Seein' them havin' a real heart-to-heart talk… They got a good team.", 'Ver eles conversando de coração aberto… Eles têm um time bom.', 'So. Case closed?', 'Então, caso encerrado?', 2, lig=True),
    ]),
    ('8 → 9', [
      r("Looks like they're finally walkin' their own path.", 'Parece que eles finalmente tão seguindo o próprio caminho.', 'Are you satisfied now?', 'Está satisfeito agora?', 3),
      r("Oh, and uh… they asked me to come back to the team.", 'Ah, e… eles me chamaram pra voltar pra equipe.', "Don't do it.", 'Não volta.', 3),
      r("Wherever you decide to be, that's where you belong.", 'Onde você decidir ficar, é lá que é o seu lugar.', "You're right.", 'Você tem razão.', 3, '"I never realized that." (nunca tinha pensado nisso) também dá +3.'),
      r("…I'm just glad I found it.", '…Só tô feliz por ter encontrado.', 'I agree.', 'Concordo.', 2),
      r("They're apparently keepin' Yamauchi as their advisor for now…", 'Parece que eles vão manter o Yamauchi como técnico por enquanto…', 'Congratulations.', 'Parabéns.', 2, '"Better watch out for them." (melhor ficar de olho neles) também dá +2.', lig=True),
    ]),
    ('9 → 10', [
      r('I think they might even go far in the meet.', 'Acho que eles podem até ir longe na competição.', "I'm looking forward to it.", 'Mal posso esperar.', 3, '"We can\'t lose either." (a gente também não pode perder) também dá +3.'),
    ]),
  ]),
'ann': dict(
  dias='Segunda, terça, quarta, sexta e domingo, de dia. Em dias de chuva, também à noite.',
  local='Shopping subterrâneo de Shibuya.',
  inicio='Começa em 15 de abril, com a história.',
  recompensa='No rank 10, libera a fusão de Ishtar e a segunda evolução da Persona da Ann: Carmen vira Hecate.',
  alerta='O rank 2 só acontece com Kindness (Bondade) nível 2, e depois de 6 de maio.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      req('Kindness (Bondade) nível 2, e só depois de 6 de maio.'),
      r('So, I apologized as well.', 'Então, eu também pedi desculpas.', 'Are you feeling better now?', 'Está se sentindo melhor agora?', 3, '"She\'s so strong." (ela é muito forte) também dá +3.'),
      r("…But in the end, maybe I just didn't believe in her ability.", '…Mas, no fim, talvez eu só não acreditasse na capacidade dela.', 'You might be right.', 'Talvez você tenha razão.', 3),
      r('…Thanks.', '…Obrigada.', "I couldn't just ignore you.", 'Eu não podia simplesmente te ignorar.', 3),
      r("But I'm going to find the answer, I promise.", 'Mas eu vou encontrar a resposta, prometo.', "I'll help.", 'Eu ajudo.', 3, '"Let\'s find it together." (vamos encontrar juntos) também dá +3.'),
      r("I hope you'll join me again next time!", 'Espero que você venha comigo de novo da próxima vez!', "Of course. You're my teammate.", 'Claro. Você é da minha equipe.', 2, '"Leave it to me." e "The no-refills thing again?" também dão +2.', lig=True),
    ]),
    ('2 → 3', [
      r('Uh-huh, uh-huh. What else?', 'Aham, aham. E o que mais?', 'Can we stop yet?', 'Já podemos parar?', 3),
      r("It sounds like shoots have been real hectic with all the scrambling they've had to do for substitutes.", 'Parece que as sessões de fotos andam uma loucura, com toda a correria atrás de substitutas.', 'Has that happened to you?', 'Isso já aconteceu com você?', 3),
      r('…Maybe less these days.', '…Talvez menos ultimamente.', 'That freedom sounds nice.', 'Essa liberdade parece boa.', 2),
      r('She had to have seen me, right? Do you think she thought I was cool…?', 'Ela me viu, né? Será que ela me achou legal…?', 'Could be.', 'Pode ser.', 2, lig=True),
    ]),
    ('3 → 4', [
      r("It has everything… but it feels like I can't understand any of it. It's honestly kinda scary.", 'Tem de tudo… mas parece que eu não entendo nada. Sinceramente, dá até medo.', 'I know what you mean.', 'Sei o que você quer dizer.', 3),
      r("But that was when Shiho talked to me. The first thing she said was, 'Takamaki-san, your paintings suck.'", 'Foi aí que a Shiho falou comigo. A primeira coisa que ela disse foi: "Takamaki-san, seus desenhos são horríveis."', "That's hilarious.", 'Isso é hilário.', 3),
      r('About that female thief in the anime I used to watch? Well, I thought of something!', 'Sabe aquela ladra do anime que eu assistia? Então, tive uma ideia!', 'Tell me.', 'Me conta.', 3),
      r("And that's why I'm going to try and learn from them!", 'E é por isso que eu vou tentar aprender com elas!', 'Good idea.', 'Boa ideia.', 3),
      r("I'm gonna star in action movies!", 'Vou estrelar filmes de ação!', 'Good luck with that.', 'Boa sorte com isso.', 3),
      r('Do you do anything to train your body?', 'Você faz alguma coisa para treinar o corpo?', 'I train everyday.', 'Treino todo dia.', 2, '"I carry Morgana in my bag." (carrego a Morgana na mochila) também dá +2.', lig=True),
    ]),
    ('4 → 5', [
      r('Do you think maybe Shiho would want one too?', 'Será que a Shiho ia querer um também?', 'Give it up.', 'Desiste.', 2),
      r('I really screwed that up…', 'Eu estraguei tudo mesmo…', "She's amazing, huh…", 'Ela é incrível, né…', 2),
      r("But still, wasn't Mika's fake crying pretty incredible?", 'Mas, mesmo assim, o choro fingido da Mika não foi incrível?', 'It had grace.', 'Teve classe.', 2),
    ]),
    ('5 → 6', [
      r('I guess you really just need someone to laugh at you if you want to feel better.', 'Acho que, para se sentir melhor, a gente só precisa de alguém rindo da nossa cara.', 'It seems that way.', 'Parece que sim.', 3),
      r('So I was thinking, and um…what can I do to help Shiho?', 'Então, eu estava pensando… o que eu posso fazer para ajudar a Shiho?', 'Comfort her.', 'Consolar a Shiho.', 3, '"Show her your own strength." (mostrar a sua força) também dá +3.'),
      r("But now that I saw her crying, I know I'll find something I can do for her…!", 'Mas agora que eu a vi chorando, sei que vou encontrar algo que eu possa fazer por ela…!', "Someone's motivated.", 'Alguém está motivada.', 2, '"I\'ll cheer you on." (vou torcer por você) também dá +2.', lig=True),
    ]),
    ('6 → 7', [
      r('I wonder why…', 'Por que será…', 'She admires you.', 'Ela admira você.', 2),
      r('I want to be a real model…!', 'Eu quero ser uma modelo de verdade…!', "Go get 'em, tiger.", 'Vai com tudo, campeã.', 2),
      r("Obviously that means dieting, cutting back on food, and no matter how tough it is, I'll do any workout!", 'Claro que isso significa dieta, comer menos e, por mais difícil que seja, encarar qualquer treino!', 'You got this.', 'Você consegue.', 2, lig=True),
    ]),
    ('7 → 8', [
      r('Obviously I want to cut down on my waist size too… and firm up my butt and calves!', 'Claro que também quero afinar a cintura… e firmar o bumbum e as panturrilhas!', 'You have some real guts.', 'Você tem muita garra.', 3),
      r('Huh… There has to be somewhere my vibrant charm will shine, right!?', 'Hum… Tem que ter algum lugar onde o meu charme vai brilhar, né!?', "There's no doubt in my mind.", 'Não tenho a menor dúvida.', 3, '"I hope so." e "Good luck finding it." também dão +3.'),
      r("I need to show her that I'm working hard… and that she doesn't need to worry so much about me.", 'Preciso mostrar a ela que estou me esforçando… e que ela não precisa se preocupar tanto comigo.', "She'll be happy to hear that.", 'Ela vai ficar feliz em saber disso.', 3, '"I\'m sure she already knows." (tenho certeza de que ela já sabe) também dá +3.'),
      r("…I wonder if this is how Shiho felt with her rehab?…", '…Será que foi assim que a Shiho se sentiu na fisioterapia?…', 'You can ask her yourself.', 'Você mesma pode perguntar a ela.', 2, '"That\'s probably it." (deve ser isso) também dá +2.', lig=True),
    ]),
    ('8 → 9', [
      r("Because, well… the only way I can help Shiho is to show her how hard I'm working.", 'Porque… o único jeito de ajudar a Shiho é mostrar o quanto eu me esforço.', 'Hang in there.', 'Aguenta firme.', 3, '"I believe in you, Ann." (acredito em você, Ann) também dá +3.'),
      e("I guess… I'm alone again, huh…?", 'Acho que… estou sozinha de novo, né…?', [
        ('You have me.', 'Você tem a mim.', 'Caminho do romance'),
        ('You have the others.', 'Você tem os outros.', 'Caminho da amizade')]),
    ]),
    ('9 → 10', [
      r('So… how was I?', 'E aí… como eu me saí?', 'You really gave it your all.', 'Você deu tudo de si.', 3, '"You still have a ways to go." e "Everyone was complimenting you." também dão +3.'),
      r('Just like you and Shiho are for me…', 'Assim como você e a Shiho são para mim…', "I'll be there with you.", 'Vou estar com você.', 3, '"You can do it, Ann." também dá +3.'),
      r('But… I\'m still kinda worried. Do you think you could help me?', 'Mas… ainda estou meio preocupada. Você pode me ajudar?', 'Of course.', 'Claro.', 3),
    ]),
  ]),
'yusuke': dict(
  dias='Todos os dias, de dia. Em dias de chuva, também à noite.',
  local='Passagem subterrânea da estação de Shibuya.',
  inicio='Começa em 18 de junho, com a história, na passagem subterrânea de Shibuya.',
  recompensa='No rank 10, libera a fusão de Odin e a segunda evolução da Persona do Yusuke: Goemon vira Kamu Susano-o.',
  alerta='O rank 6 só acontece com Proficiency (Proficiência) nível 4.',
  ranks=[
    ('1', [r("I know… Why don't we act as the thieves we are…", 'Já sei… Por que não agimos como os ladrões que somos…', "I'll be asking a lot.", 'Vou pedir bastante.', 3)]),
    ('1 → 2', [
      r('I would like your honest opinion…', 'Gostaria da sua opinião sincera…', "It's novel.", 'É original.', 2, '"It\'s enigmatic." (é enigmático) também dá +2.'),
      r('More importantly, it shall be the spark…', 'Mais importante, será a faísca…', "I can't wait.", 'Mal posso esperar.', 3, '"I hope you\'re right." (espero que você esteja certo) também dá +3.'),
      r("I'm on a roll right now…", 'Estou embalado agora…', "You're already doing enough.", 'Você já faz o bastante.', 2, lig=True),
    ]),
    ('2 → 3', [
      r('My work is… empty?', 'O meu trabalho é… vazio?', "Don't let it bother you.", 'Não deixa isso te abalar.', 2),
      r('What is going to happen to me now…?', 'O que vai ser de mim agora…?', "This isn't like you.", 'Isso não é a sua cara.', 3),
      r('But that is all the more reason I must break out of my slump…', 'Mas é mais um motivo para eu sair desse bloqueio…', "That's the spirit.", 'Esse é o espírito.', 2, '"How exactly?" (como, exatamente?) também dá +2.'),
      r('I will simply keep on drawing…', 'Vou simplesmente continuar desenhando…', "That's the spirit.", 'Esse é o espírito.', 2, lig=True),
    ]),
    ('3 → 4', [
      r('Thank you for your assistance today…', 'Obrigado pela ajuda hoje…', 'Why are we in a boat?', 'Por que a gente está num barco?', 2, '"I should bring a girl here." (devia trazer uma garota aqui) também dá +2.'),
      r('It seems my bias has caused me to overlook the truth…', 'Parece que o meu preconceito me fez deixar a verdade passar…', 'Love comes in all forms.', 'O amor tem muitas formas.', 3),
      r('When will I fully understand the heart?…', 'Quando vou entender de verdade o coração?…', "Don't get discouraged.", 'Não desanima.', 2, lig=True),
    ]),
    ('4 → 5', [
      r('Very well. You will have to be my model today.', 'Muito bem. Hoje você vai ter que ser o meu modelo.', 'Do you want me to strip?', 'Quer que eu tire a roupa?', 3),
      r('Do you think I will be able to capture the truth someday?', 'Você acha que algum dia vou conseguir capturar a verdade?', "I'm sure you will.", 'Tenho certeza de que vai.', 3, '"It doesn\'t look like it." (não parece) também dá +3.'),
      r('The more I think about it… the further I seem to be…', 'Quanto mais penso nisso… mais longe eu pareço estar…', "There's still hope.", 'Ainda há esperança.', 2, lig=True),
    ]),
    ('5 → 6', [
      req('Proficiency (Proficiência) nível 4.'),
      r('Hm, this place has not changed in the slightest…', 'Hum, este lugar não mudou nada…', 'It feels nostalgic.', 'Dá uma nostalgia.', 2),
      r('…Why do you think Madarame decided to take me in?', '…Por que você acha que o Madarame decidiu me acolher?', 'Maybe he was sympathetic.', 'Talvez ele tivesse compaixão.', 3, '"I couldn\'t possibly tell you." (não tenho como saber) também dá +3.'),
      r('By the way, that gentleman… Kawanabe, was it?…', 'Aliás, aquele senhor… Kawanabe, era isso?…', 'He had a certain dignity.', 'Ele tinha uma certa dignidade.', 2, lig=True),
    ]),
    ('6 → 7', [
      r('(Kawanabe) There is definitely a market for you…', '(Kawanabe) Com certeza existe um mercado para você…', 'What do you mean?', 'Como assim?', 2),
      r('Why is it that all artists talk about is money…?', 'Por que os artistas só falam de dinheiro…?', 'The truth is within you.', 'A verdade está dentro de você.', 3),
      r("I'm tainted after all…!", 'No fim das contas, eu me vendi…!', 'Calm down.', 'Calma.', 2, '"It\'s not a crime to enjoy sushi." (não é crime gostar de sushi) também dá +2.', lig=True),
    ]),
    ('7 → 8', [
      r('What subject do you think would most capture beauty?', 'Qual modelo você acha que melhor representaria a beleza?', 'It has to be Ann.', 'Tem que ser a Ann.', 2),
      r('Is this what pure passion is supposed to look like!?…', 'É assim que a paixão pura deveria ser!?…', "You've really grown, Yusuke.", 'Você cresceu muito, Yusuke.', 3),
    ]),
    ('8 → 9', [
      r("When my mother was painting the 'Sayuri'…", 'Quando a minha mãe pintava a "Sayuri"…', 'Her love for her son.', 'O amor pelo filho.', 3, '"The pain of separation." (a dor da separação) também dá +3.'),
      r('But that is why I am going to wield my brush again…', 'Mas é por isso que vou empunhar o pincel de novo…', "You've really changed, Yusuke.", 'Você mudou muito, Yusuke.', 3),
    ]),
    ('9 → 10', [
      r('Sensei…', 'Sensei… (mestre)', 'He was a good man deep down.', 'No fundo, ele era um homem bom.', 3, '"That was another aspect of him." (esse era outro lado dele) também dá +3.'),
    ]),
  ]),
'makoto': dict(
  dias='Terça, quinta, sábado e domingo, de dia. Em dias de chuva, também à noite.',
  local='3º andar da Shujin, perto da sala do grêmio. Às vezes, no portão da escola.',
  inicio='Fica disponível depois que você termina o Palace do Kaneshiro. Exige Knowledge (Conhecimento) nível 3.',
  recompensa='No rank 10, libera a fusão de Cybele e a segunda evolução da Persona da Makoto: Johanna vira Anat.',
  alerta='O rank 6 só acontece com Charm (Charme) no nível máximo. O rank 9 só aparece depois que você conversa duas vezes com o homem irritado perto da livraria de Shinjuku e pergunta pelo Tsukasa.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [req('Knowledge (Conhecimento) nível 3.'), r("I've had all kinds of new experiences today… and it's even been a little fun.", 'Tive todo tipo de experiência nova hoje… e até que foi um pouco divertido.', "Let's go again sometime.", 'Vamos de novo um dia.', 3, '"It\'s a new you." e "The red-light district next?" também dão +3.')]),
    ('1 → 2', [
      r('I heard there were quite a few brothels as well.', 'Ouvi dizer que também tem vários bordéis.', "You're very well informed.", 'Você está bem informada.', 2),
      r("If you hadn't been there to rescue me, I…", 'Se você não estivesse lá para me salvar, eu…', 'That was dangerous.', 'Isso foi perigoso.', 3),
      r('Today was exhausting, but I also learned a lot. I guess nothing beats practical experience.', 'Hoje foi cansativo, mas aprendi muito. Acho que nada supera a experiência prática.', "Couldn't agree more.", 'Concordo plenamente.', 3, lig=True),
    ]),
    ('2 → 3', [
      r("What's up with that, Miss Prez?", 'Que história é essa, senhora presidente?', 'You have the wrong idea.', 'Você entendeu errado.', 2),
      r('She thought I was a robot…', 'Ela achava que eu era um robô…', 'You can change.', 'Você pode mudar.', 3),
      r('It was crazy to see a picture of her entire collection. She even has a bunch of Buchimaru-kun emoticons!', 'Foi doido ver a foto da coleção inteira dela. Ela tem até um monte de emojis do Buchimaru-kun!', 'Sounds like you two get along.', 'Parece que vocês se dão bem.', 3, lig=True),
    ]),
    ('3 → 4', [
      r("So, my class had a practice entrance exam… and my score was significantly lower than last time. I'm concerned…", 'A minha turma fez um simulado do vestibular… e a minha nota foi bem menor que da última vez. Estou preocupada…', "That's unlike you.", 'Isso não é a sua cara.', 2),
      r("I sent her a picture… and it's apparently the same brand they use in the nurse's office at school.", 'Mandei uma foto para ela… e parece que é a mesma marca que usam na enfermaria da escola.', 'Why do you use it?', 'Por que você usa isso?', 3),
      r('I had completely forgotten about that dream, to be honest…', 'Para ser sincera, eu tinha esquecido completamente esse sonho…', "It's an amazing goal.", 'É um objetivo incrível.', 3),
    ]),
    ('4 → 5', [
      r("Since then, he's the only thing she'll talk about. She even sent me a picture of their date at Destinyland.", 'Desde então, ela só fala dele. Até me mandou uma foto do encontro deles no Destinyland.', 'He sounds suspicious.', 'Ele parece suspeito.', 3),
      r("This time, um… you'll have to play the role of my boyfriend.", 'Desta vez… você vai ter que fazer o papel de meu namorado.', 'I got this.', 'Pode deixar comigo.', 3),
      r("But if it turns out he really is toying with Eiko… what should we do…?", 'Mas se ele estiver mesmo brincando com a Eiko… o que a gente faz…?', 'Try to reach out to her.', 'Tenta falar com ela.', 3, lig=True),
    ]),
    ('5 → 6', [
      req('Charm (Charme) no nível máximo (5).'),
      r("(Tsukasa) Are you seriously datin'?", '(Tsukasa) Vocês tão namorando mesmo?', 'Love comes in many forms.', 'O amor tem muitas formas.', 3),
      r("He uses these weird symbols—I have no idea what he's saying. I want to ignore him, but I shouldn't for Eiko's sake…", 'Ele usa uns símbolos estranhos, não faço ideia do que ele quer dizer. Queria ignorar, mas não devo, pela Eiko…', "Tell him you're on a date.", 'Diz que você está num encontro.', 2, lig=True),
    ]),
    ('6 → 7', [
      r("I'm not sure any of that would have happened if not for the incident with my father…", 'Não sei se nada disso teria acontecido se não fosse o que houve com o meu pai…', "That's a horrible story.", 'Que história horrível.', 3, '"He was a noble man." (ele era um homem nobre) também dá +3.'),
      r('That was how my father chose to live his life… Trying to bring justice and order to the world around him.', 'Foi assim que o meu pai escolheu viver… Tentando levar justiça e ordem ao mundo à volta dele.', "That's admirable.", 'Isso é admirável.', 3, '"I\'m sure he was happy." (tenho certeza de que ele era feliz) também dá +3.'),
      r('And more importantly, how do I want to live…?', 'E, mais importante, como eu quero viver…?', 'Do you have an answer?', 'Você tem uma resposta?', 2, '"You can figure that out now." (dá para descobrir agora) também dá +2.'),
      r('(mensagem da Eiko) U serious abt him? / Wanna hav a double wedding?', '(mensagem da Eiko) Ce tá sério c ele? / Bora fazer casamento duplo?', "I'm game if you are.", 'Topo, se você topar.', 2, '"Refuse her, please." (recusa, por favor) também dá +2.'),
      r("I don't trust Eiko's boyfriend yet, so… can we keep this up until I can make a call one way or the other?", 'Ainda não confio no namorado da Eiko, então… a gente pode continuar com isso até eu ter certeza?', "It's the role I always hoped for.", 'É o papel que eu sempre quis.', 3, lig=True),
    ]),
    ('7 → 8', [
      r('So he calls you his special princess… What do you think?', 'Então ele te chama de princesa especial… O que você acha?', 'He says that to all his girls.', 'Ele diz isso para todas.', 2, '"That\'s how he ropes you in." (é assim que ele fisga você) também dá +2.'),
      r("She needs to realize that. You're going to help, right?", 'Ela precisa perceber isso. Você vai ajudar, né?', 'Absolutely.', 'Com certeza.', 3),
    ]),
    ('8 → 9', [
      req('converse duas vezes com o homem irritado perto da livraria de Shinjuku e pergunte pelo Tsukasa.'),
      r('(Tsukasa) I dare you!', '(Tsukasa) Duvido!', 'Get away from her!', 'Fica longe dela!', 3, '"Your fight\'s with me." e "I\'m calling the cops." também dão +3.'),
      r('People noticed what happened…', 'As pessoas perceberam o que aconteceu…', 'We should get out of here.', 'A gente devia sair daqui.', 2),
      r("I can't believe I actually hit one of my friends…", 'Não acredito que bati numa amiga…', 'That was the right move.', 'Você fez a coisa certa.', 2),
      r('How did you ever find somewhere like this…? You know so much.', 'Como você achou um lugar desses…? Você sabe de tanta coisa.', "I'm a regular here.", 'Sou cliente fiel.', 3, '"It\'s a popular meeting spot." (é um ponto de encontro famoso) também dá +3.'),
      e("I can't learn about romance by myself…", 'Não dá para aprender sobre romance sozinha…', [
        ("I'll be your study partner.", 'Eu estudo com você.', 'Caminho do romance. Depois ela pergunta "Do you… like me?" (você… gosta de mim?): responda "I do." (gosto).'),
        ("You'll find someone someday.", 'Um dia você vai encontrar alguém.', 'Caminho da amizade')]),
    ]),
    ('9 → 10', [
      r('Instead, I want to head an organization that will destroy the lawless and help rescue victims.', 'Na verdade, quero chefiar uma organização que acabe com os criminosos e ajude a resgatar as vítimas.', 'What an admirable goal.', 'Que objetivo admirável.', 3, '"Your father would be proud." (seu pai teria orgulho) também dá +3.'),
    ]),
  ]),
'futaba': dict(
  dias='Quarta, quinta, sábado e domingo, de dia. Não aparece em dias de chuva.',
  local='Sentada na frente do café LeBlanc, perto da porta.',
  inicio='Começa em 31 de agosto, à noite, com a história.',
  recompensa='No rank 10, libera a fusão de Ongyo-Ki, a habilidade Final Guard e a segunda evolução da Persona da Futaba: Necronomicon vira Prometheus.',
  alerta='O rank 2 exige Kindness (Bondade) nível 4 e só acontece depois de 2 de setembro. O rank 8 exige completar o pedido do Mementos "Daughter\'s Just a Meal Ticket", que aparece no fim do rank 7.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      req('Kindness (Bondade) nível 4, e só depois de 2 de setembro.'),
      r("But online classes are better for studying! I wouldn't even have to leave the house.", 'Mas aula on-line é melhor para estudar! Eu nem precisaria sair de casa.', "That's a great idea.", 'Ótima ideia.', 2),
      r("…Do you think I'll be able to?", '…Você acha que eu vou conseguir?', 'If we work together.', 'Se a gente fizer junto.', 3),
      r("Do you think it'd make Sojiro happy?", 'Você acha que isso deixaria o Sojiro feliz?', 'I bet it will.', 'Aposto que sim.', 2),
    ]),
    ('2 → 3', [
      r('I… I, I, I…', 'Eu… eu, eu, eu…', 'I was about to come find you.', 'Eu ia te procurar agora mesmo.', 3),
      r("But then I thought about you while I was wandering around the store, and bam!", 'Aí eu pensei em você enquanto andava pela loja, e pá!', 'Good to see you again.', 'Que bom te ver de novo.', 3),
      r("But at this pace, I'll clear it in no time…! Right?", 'Mas nesse ritmo, eu zero isso rapidinho…! Né?', "We'll both do our best.", 'A gente vai dar o nosso melhor.', 2),
    ]),
    ('3 → 4', [
      r('Can I use a Goho-M instead…?', 'Posso usar um Goho-M no lugar…?', "Let's do this together.", 'Vamos fazer isso juntos.', 3),
      r("I guess dwelling on the past is just a bad habit of mine, huh…?", 'Acho que ficar remoendo o passado é só um mau hábito meu, né…?', 'I think it\'s cute.', 'Eu acho fofo.', 3),
      r("I still think I'd run out of MP way too fast. The real world is a scary place…", 'Ainda acho que o meu MP ia acabar rápido demais. O mundo real é assustador…', "I'll help you anytime.", 'Eu te ajudo sempre que precisar.', 3),
    ]),
    ('4 → 5', [
      r("Maybe my luck stat's really high.", 'Vai ver o meu atributo de sorte é muito alto.', "I think you're right.", 'Acho que você tem razão.', 3),
      r('Nishima… Are you an NPC!?', 'Nishima… Você é um NPC!?', "He's the protagonist.", 'Ele é o protagonista.', 3),
      r("I'm a completely different person now! No more getting scared of the police! C'mon, tell me I'm cool!", 'Agora sou outra pessoa! Chega de ter medo da polícia! Vai, diz que eu sou demais!', 'You did great.', 'Você mandou muito bem.', 3),
    ]),
    ('5 → 6', [
      r("But one day, she said something to me: 'Good morning.' She started saying it every day from then on.", 'Mas um dia ela me disse uma coisa: "Bom dia." E a partir daí passou a dizer isso todo dia.', 'That must have been a shock.', 'Deve ter sido um choque.', 3),
      r("I felt terrible, but she just kept yelling at me for reading it…", 'Eu me senti péssima, mas ela só gritava comigo por ter lido…', "You didn't know any better.", 'Você não tinha como saber.', 2),
      r("I know I promised myself that I'd do this… but when I remember how angry Kana-chan got, I get so scared…", 'Eu sei que prometi a mim mesma que ia fazer isso… mas quando lembro o quanto a Kana-chan ficou brava, fico com muito medo…', 'Are you running away again?', 'Vai fugir de novo?', 2),
    ]),
    ('6 → 7', [
      r("…Apparently, they're still having her model in strange clothes. They're even selling the pictures now…", '…Parece que continuam fazendo ela posar com roupas estranhas. Agora estão até vendendo as fotos…', 'What horrible parents.', 'Que pais horríveis.', 2, '"We have to put a stop to this." (temos que acabar com isso) também dá +2.'),
      r('Please, help me save her!', 'Por favor, me ajuda a salvar ela!', "I'll do it, for you.", 'Eu faço isso, por você.', 3, '"We\'ll show them the truth." (vamos mostrar a verdade a eles) também dá +3.'),
    ]),
    ('7 → 8', [
      req('complete o pedido do Mementos "Daughter\'s Just a Meal Ticket".'),
      r("Long story short… we made up! I finally apologized to her.", 'Resumindo… a gente fez as pazes! Finalmente pedi desculpas a ela.', "That's incredible.", 'Que incrível.', 3, '"I\'m glad to hear that." (que bom ouvir isso) também dá +3.'),
      r("It's all because of you that I could do it!", 'Só consegui por sua causa!', 'You worked really hard too.', 'Você também se esforçou muito.', 3),
      r("And now I'm getting along with Kana-chan… I'm so glad I cleared that goal.", 'E agora eu e a Kana-chan estamos nos dando bem… Que bom que cumpri essa meta.', 'Congrats.', 'Parabéns.', 2, '"Want more pats?" (quer mais cafuné?) também dá +2.'),
    ]),
    ('8 → 9', [
      r("I'm gonna go back.", 'Eu vou voltar.', "You've really matured.", 'Você amadureceu muito.', 3),
      r("Then even when we're apart, I can't stop thinking about you…", 'Aí, mesmo quando a gente está longe, não consigo parar de pensar em você…', 'Are you okay, Futaba?', 'Você está bem, Futaba?', 3),
      r('…Can we skip that last promise?', '…A gente pode pular essa última promessa?', 'If you want.', 'Se você quiser.', 2, '"No way." (de jeito nenhum) também dá +2.'),
      e('Could you get specific? What kind of teammate am I to you? … Why?', 'Pode ser mais específico? Que tipo de colega eu sou para você? … Por quê?', [
        ('Because I love you.', 'Porque eu te amo.', 'Caminho do romance'),
        ('A true friend.', 'Uma amiga de verdade.', 'Caminho da amizade (+2)')]),
    ]),
    ('9 → 10', [
      r("I just hope I can change little by little… like everyone else does.", 'Só espero conseguir mudar aos pouquinhos… como todo mundo.', 'Take your time.', 'Vai no seu tempo.', 3, '"You can do this." e "We\'ll do it together." também dão +3.'),
      r("Even Kana-chan's trying to step out into the world.", 'Até a Kana-chan está tentando sair para o mundo.', "You can't lose to her.", 'Você não pode perder para ela.', 3),
    ]),
  ]),
'haru': dict(
  dias='Todos os dias, menos domingo e dias de chuva. Aos domingos, às vezes no portão da escola.',
  local='Terraço da Shujin, depois da aula.',
  inicio='Fica disponível depois de 30 de outubro, no terraço da escola.',
  recompensa='No rank 10, libera a fusão de Mother Harlot e a segunda evolução da Persona da Haru: Milady vira Astarte.',
  alerta='O rank 2 exige Proficiency (Proficiência) no nível máximo (5).',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [r("I certainly have plenty of seeds, so if you have a preference, I'll prioritize growing those first.", 'Sementes não faltam, então se você tiver alguma preferência, planto essas primeiro.', 'Sounds good.', 'Parece ótimo.', 3, '"That was our deal." e "Thanks. I\'m counting on you." também dão +3.')]),
    ('1 → 2', [
      req('Proficiency (Proficiência) no nível máximo (5).'),
      r('…Coffee beans.', '…Grãos de café.', 'You like coffee?', 'Você gosta de café?', 3, '"Are you opening a café?" (vai abrir um café?) também dá +3.'),
      r('He even offered to assist me with asset management. I fear he has an ulterior motive though…', 'Ele até se ofereceu para me ajudar a administrar os bens. Mas temo que ele tenha segundas intenções…', 'He sounds suspicious.', 'Ele parece suspeito.', 3),
      r('…At least, it\'s possible.', '…Pelo menos, é possível.', 'This is a complex issue.', 'É uma questão complicada.', 3),
    ]),
    ('2 → 3', [
      r("But um… I'm worried what the school might do if they found out about this.", 'Mas… tenho medo do que a escola faria se descobrisse.', "They won't find out.", 'Eles não vão descobrir.', 3, '"It\'ll be OK, I promise." (vai ficar tudo bem, prometo) também dá +3.'),
      r("So, um… what can I say to decline his offer…?", 'Então… o que eu posso dizer para recusar a proposta dele…?', "I don't want to go with you.", 'Não quero ir com você.', 2),
      r('Have, um… Have you ever experienced that?', 'Você… você já passou por isso?', 'Not yet.', 'Ainda não.', 3, '"Too many times to count." (vezes demais para contar) também dá +3.'),
      r('My excuse was that my friend was calling me… so here I am, away from him.', 'A minha desculpa foi que um amigo estava me ligando… então aqui estou, longe dele.', 'Smart response.', 'Resposta esperta.', 3),
    ]),
    ('3 → 4', [
      r('You see, just a single cup of the Dark Ivory coffee here costs roughly six thousand yen.', 'Sabe, uma única xícara do café Dark Ivory aqui custa uns seis mil ienes.', 'It must be amazing.', 'Deve ser incrível.', 3),
      r("Well, shall we order? I'll be paying for your cup as well.", 'Bem, vamos pedir? Eu pago a sua xícara também.', "I can't let you do that.", 'Não posso deixar você fazer isso.', 3, '"Cheers." (saúde) também dá +3.'),
      r("Apparently it's brewed using beans gathered from elephant dung.", 'Parece que ele é feito com grãos tirados do cocô de elefante.', 'You mean… poop!?', 'Você quer dizer… cocô!?', 3, 'As outras opções também dão +3.'),
      r('Speaking of cats, do you think Mona-chan would be able to…?', 'Falando em gatos, será que a Mona-chan conseguiria…?', "Let's ask him.", 'Vamos perguntar para ele.', 3),
      r('Hey, um… what did you think of him?', 'E aí… o que você achou dele?', "I'm not really sure.", 'Não tenho muita certeza.', 3),
      r("You took the time out of your schedule to hang out with me, but we ended up dealing with my own drama…", 'Você tirou um tempo para sair comigo, e a gente acabou lidando com os meus problemas…', "Let's get coffee again sometime.", 'Vamos tomar um café de novo qualquer dia.', 3),
    ]),
    ('4 → 5', [
      r("One side has to be deceiving me, correct? I'm honestly suspicious of everyone at this point…", 'Um dos lados tem que estar me enganando, certo? A essa altura, desconfio de todo mundo…', "Somebody's telling the truth.", 'Alguém está falando a verdade.', 3),
      r("Though now that I think about it… that may be my best chance to help the employees my father left behind…", 'Mas, pensando bem… talvez essa seja a minha melhor chance de ajudar os funcionários que o meu pai deixou…', 'There has to be another way.', 'Tem que haver outro jeito.', 3),
      r('Would I have just resigned myself to the fate he had made for me…?', 'Será que eu teria simplesmente aceitado o destino que ele traçou para mim…?', "I don't think so.", 'Acho que não.', 3),
      r('Once I started to imagine that again, this powerful fear came flooding back…', 'Quando comecei a imaginar isso de novo, um medo enorme voltou…', 'Pinch yourself.', 'Belisca você mesma.', 3),
    ]),
    ('5 → 6', [
      r('It says here that the type of roast you want should differ depending on how you want to drink your coffee.', 'Aqui diz que o tipo de torra muda conforme o jeito que você quer tomar o café.', "That's fascinating.", 'Que fascinante.', 3, '"Can you make some for me?" (pode fazer um para mim?) também dá +3.'),
      r("But that's where the real origin of our family business lies.", 'Mas é aí que está a verdadeira origem do negócio da nossa família.', 'I had no idea.', 'Eu não fazia ideia.', 3),
      r("I mean, Takakura-san seems to only be focused on profits… At this rate, we'll never lose our black image.", 'Quer dizer, o Takakura-san parece só pensar no lucro… Desse jeito, nunca vamos perder a imagem de empresa exploradora.', 'That would be bad.', 'Isso seria ruim.', 3, '"Black like coffee?" (preta como café?) também dá +3.'),
      r("He's going to get Okumura Foods as well as my entire inheritance… and I'm totally powerless against him…", 'Ele vai ficar com a Okumura Foods e com toda a minha herança… e eu não posso fazer nada contra ele…', 'Be strong, Haru.', 'Seja forte, Haru.', 3),
      r("The negativity felt so painful, too much to handle alone, and… before I knew it, I was already calling you.", 'A negatividade doeu tanto, era demais para aguentar sozinha, e… quando vi, já estava te ligando.', 'You can talk to me anytime.', 'Pode falar comigo sempre que quiser.', 3),
    ]),
    ('6 → 7', [
      r("In the end, I'm just not sure what to do…", 'No fim, não sei o que fazer…', 'What do you want to do?', 'O que você quer fazer?', 3),
      r("But… I don't think you can truly gain the same joy from the low-cost chain Takakura-san is suggesting.", 'Mas… não acho que dá para ter a mesma alegria com a rede barata que o Takakura-san está sugerindo.', 'You should tell him that.', 'Você devia dizer isso a ele.', 3, '"What does Takakura-san think?" e "There has to be a way." também dão +3.'),
      r("I'll make him see what I'm really thinking… and what's truly important to me.", 'Vou fazer ele entender o que eu realmente penso… e o que é importante para mim.', "That's the spirit.", 'Esse é o espírito.', 3, '"You can do it, Haru." também dá +3.'),
      r("It's thanks to your support that I can keep pushing forward.", 'É graças ao seu apoio que consigo seguir em frente.', "I'll always have your back.", 'Sempre vou estar do seu lado.', 3),
    ]),
    ('7 → 8', [
      r('The thing that will help me show Takakura-san how I really feel… is right here.', 'O que vai me ajudar a mostrar ao Takakura-san o que eu sinto… está bem aqui.', 'The soil?', 'A terra?', 3),
      r('I wonder what Takakura-san will think when he tries it…', 'O que será que o Takakura-san vai achar quando provar…', "It'll help him understand you.", 'Vai ajudar ele a te entender.', 3, '"He\'s going to love it." (ele vai adorar) também dá +3.'),
      r("But if they want to fool people with a low-quality product instead of regaining their trust… I will proudly oppose them.", 'Mas se eles quiserem enganar as pessoas com um produto ruim em vez de reconquistar a confiança delas… vou me opor com orgulho.', "I'll be cheering for you.", 'Vou torcer por você.', 3, '"You\'re amazing, Haru." também dá +3.'),
      r("I'm already testing the soil I brought home today. I can tell my coffee plants are happy.", 'Já estou testando a terra que levei para casa hoje. Dá para ver que os meus pés de café estão felizes.', 'I want some too.', 'Também quero um pouco.', 3),
    ]),
    ('8 → 9', [
      r('W-Well… um…', 'B-bem… hum…', "I'm sure you'll do great.", 'Tenho certeza de que você vai arrasar.', 3, '"Give it all you\'ve got, Haru." também dá +3.'),
      r('…Thank you.', '…Obrigada.', "You're very welcome.", 'Por nada.', 3, '"You did amazing." (você foi incrível) também dá +3.'),
      e('Why do you think…?', 'Por que você acha que…?', [
        ('I like you too, Haru.', 'Eu também gosto de você, Haru.', 'Caminho do romance'),
        ('He saw us as good friends.', 'Ele via a gente como bons amigos.', 'Caminho da amizade')]),
      r('If only you could smell it too.', 'Se você pudesse sentir o cheiro também…', 'You sound so happy.', 'Você parece tão feliz.', 3, lig=True),
    ]),
    ('9 → 10', [
      r("I think my presence angered some people at first, but in the end they all listened to my thoughts.", 'Acho que a minha presença irritou algumas pessoas no começo, mas no fim todos me ouviram.', "You've done great, Haru.", 'Você foi muito bem, Haru.', 3),
      r("It'll be a shop that people love, like Grandfather's… and like this place. What do you think?", 'Vai ser uma loja que as pessoas amam, como a do vovô… e como este lugar. O que você acha?', "I'm sure you'll succeed.", 'Tenho certeza de que vai dar certo.', 3),
    ]),
  ]),
'akechi': dict(
  dias='Quarta e sábado à noite. De meados de julho a meados de agosto, também terça e sábado.',
  local='Kichijoji, no bar de dardos e sinuca.',
  inicio='Começa em 10 de junho, com a história.',
  recompensa='No rank 10, libera a fusão de Metatron e a evolução final da Persona do Akechi, Hereward. Os ranks 9 e 10 dão as habilidades Endure e Protect a ele.',
  alerta='Chegue ao rank 8 antes de 18 de novembro. Sem isso, o Confidant trava e você perde o terceiro semestre, a parte nova do Royal.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      r('I found myself with some free time…', 'Acabei ficando com um tempo livre…', 'You always seem so busy.', 'Você sempre parece tão ocupado.', 2),
      r('How will you handle this?', 'Como você vai lidar com isso?', 'Shoot very carefully.', 'Atirar com muito cuidado.', 2, '"I\'ll go for a power shot." (vou numa tacada forte) também dá +2.'),
      r("Frankly, I didn't expect you to see through it.", 'Sinceramente, não esperava que você percebesse.', 'I see a lot of things.', 'Eu percebo muita coisa.', 3),
      r('…we could go out again sometime.', '…a gente podia sair de novo qualquer dia.', 'As rivals?', 'Como rivais?', 2, lig=True),
    ]),
    ('2 → 3', [
      r("Looks like I've been spotted.", 'Parece que fui reconhecido.', "Should've figured.", 'Era de se esperar.', 3),
      r('…too careless with my words around you.', '…descuidado demais com as palavras perto de você.', "Wasn't it fun?", 'Não foi divertido?', 2, lig=True),
    ]),
    ('3 → 4', [
      r('You get to hear some great performers here.', 'Aqui dá para ouvir uns músicos ótimos.', 'Now this is my kind of club.', 'Esse sim é o meu tipo de lugar.', 3),
      r("Well then, why don't we get some drinks?", 'Então, que tal pedirmos algo para beber?', 'Any recommendations?', 'Alguma recomendação?', 3),
      r('How relaxing. I really do like coming here.', 'Que relaxante. Gosto muito de vir aqui.', "It's a great place.", 'É um lugar ótimo.', 2),
      r('That reminds me, do you cook?', 'Por falar nisso, você cozinha?', 'Pretty frequently.', 'Com bastante frequência.', 3, '"I can use a microwave…" (sei usar o micro-ondas…) também dá +3.'),
      r("It's a euphoria like when I manage to solve a case.", 'É uma euforia, como quando consigo resolver um caso.', 'I kinda get it.', 'Meio que entendo.', 2, lig=True),
    ]),
    ('4 → 5', [
      r('What a realistic game.', 'Que jogo realista.', 'Are you used to gunplay?', 'Você está acostumado com tiroteio?', 2),
      r('All this reminded me of running around the house…', 'Tudo isso me lembrou de correr pela casa…', 'You wanted to be a hero?', 'Você queria ser um herói?', 3),
      r("I wish I'd played better.", 'Queria ter jogado melhor.', 'You did fine.', 'Você foi bem.', 2, 'As outras opções também dão +2.', lig=True),
    ]),
    ('5 → 6', [
      r("Ahh, this feels wonderful… It's been a while.", 'Ahh, que delícia… Fazia tempo.', 'A while, huh?', 'Fazia tempo, é?', 3),
      r('Whenever she had to bring a man home…', 'Sempre que ela precisava levar um homem para casa…', "…You've been through a lot.", '…Você passou por muita coisa.', 2),
      r('I know the hot water can make people dizzy…', 'Sei que a água quente pode deixar as pessoas tontas…', 'This is nothing.', 'Isso não é nada.', 3, '"I\'ll stay until you\'re ready." (fico até você estar pronto) também dá +3.'),
      r('I think I feel a little lightheaded.', 'Acho que estou meio tonto.', 'Same.', 'Eu também.', 3),
      r('I wonder why I told you? Curious indeed.', 'Por que será que eu te contei? Curioso.', 'Because we get along.', 'Porque a gente se dá bem.', 2, '"Because we\'re similar." (porque somos parecidos) também dá +2.'),
      r('We\'re both victims of the adults who unfairly impacted our lives.', 'Nós dois somos vítimas de adultos que afetaram a nossa vida de forma injusta.', "I think you're right.", 'Acho que você tem razão.', 3),
      r("…perhaps they'd say I wasn't acting like the Detective Prince.", '…talvez dissessem que eu não estava agindo como o Príncipe Detetive.', 'My bad, I guess.', 'Foi mal, acho.', 2, lig=True),
    ]),
    ('6 → 7', [
      r('You have to be indirect, but precise, to land it in the pocket…', 'Tem que ser indireto, mas preciso, para encaçapar…', "That's why it's so fun.", 'É por isso que é tão divertido.', 3),
      e(None, 'Quando ele pergunta o que vocês são um para o outro:', [
        ("You're my rival.", 'Você é meu rival.', 'A resposta certa neste momento.')]),
      r("I'm impressed that you beat me. You've become quite skilled.", 'Estou impressionado que você me venceu. Você ficou bem habilidoso.', "I couldn't let myself lose.", 'Eu não podia me deixar perder.', 3),
    ]),
    ('7 → 8', [
      r('If we had fought to the end, do you see yourself winning?', 'Se a gente tivesse lutado até o fim, você acha que venceria?', "I definitely wouldn't lose.", 'Com certeza eu não perderia.', 3),
      r("You're the one person I refuse to lose to.", 'Você é a única pessoa para quem eu me recuso a perder.', "Really hate losing, don't you?", 'Você odeia perder mesmo, né?', 2),
      e(None, 'Depois da batalha contra ele no Mementos, ele faz uma proposta:', [
        ('I accept.', 'Eu aceito.', 'Escolha esta. Sem ela, a Persona final do Akechi fica bloqueada.')]),
    ]),
    ('9 e 10', [
      livre('Os ranks 9 e 10 vêm com a história, desde que você tenha chegado ao rank 8 antes de 18 de novembro.'),
      e(None, 'Depois de garantir a rota até o tesouro do Shido:', [
        ('I want to keep our promise.', 'Quero cumprir a nossa promessa.', 'Escolha esta. Libera uma conversa extra mais tarde.')]),
      e(None, 'No terceiro semestre, em 2 de fevereiro:', [
        ("We're stopping Maruki.", 'Vamos impedir o Maruki.', 'Escolha esta para seguir até o final verdadeiro.')]),
    ]),
  ]),
'kasumi': dict(
  dias='Na hora do almoço, na escola, e depois da aula, em Kichijoji. Em junho, setembro, outubro e novembro, só às quartas. Em julho, agosto e dezembro, às vezes também às quintas e domingos.',
  local='Escola Shujin (almoço) e Kichijoji (depois da aula).',
  inicio='Começa em 30 de maio, no passeio da escola, com a história.',
  recompensa='Cada rank aumenta o HP do protagonista. O rank 10 libera a segunda evolução da Persona dela.',
  alerta='Prazo: chegue ao rank 5 até 18 de dezembro. As fontes dão datas um pouco diferentes, então não deixe para a última hora. Os ranks 6 a 10 só acontecem no terceiro semestre.',
  romance='O romance é decidido no rank 9, no terceiro semestre.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      r("It's all about the harmony between the internal and external oblique muscles... I can't get enough of it!", 'O segredo é a harmonia entre os oblíquos internos e externos... Não me canso disso!', "We're just getting started.", 'A gente só está começando.', 2, '"I\'m so done with this." (já cansei disso) também dá +2.'),
      r("I'm actually not doing so great at the moment, so I'm not sure I could manage anything too strenuous.", 'Na verdade, não estou muito bem agora, então não sei se aguento algo muito puxado.', 'Next time, then.', 'Da próxima vez, então.', 2),
      r("Then my stomach wouldn't stop growling in my meeting.", 'Aí a minha barriga não parava de roncar na reunião.', 'Impressive.', 'Impressionante.', 2, lig=True),
    ]),
    ('2 → 3', [
      r("And I figured something out! It's this!", 'E eu descobri uma coisa! É isto!', 'Making Bento?', 'Fazer bentô?', 3),
      r('Do you want it?', 'Você quer?', "I'm touched!", 'Fiquei emocionado!', 2, '"It looks delicious." (parece delicioso) também dá +2.'),
      r("Let's dig in!", 'Vamos comer!', 'Is that all for you?', 'Isso tudo é para você?', 3),
      r('You okay? Your eyes are glazing over...', 'Tudo bem? O seu olhar está perdido...', "It's definitely unique.", 'Com certeza é único.', 2),
      r('I thought it was so great when I presented it to you, and now...', 'Eu achei que estava tão bom quando te mostrei, e agora...', 'You could try again sometime?', 'Você podia tentar de novo um dia?', 3, '"Just keep at it." (continua tentando) também dá +3.'),
    ]),
    ('3 → 4', [
      r("I've been wanting to come here for a while, but I never had the chance to drop by.", 'Faz tempo que eu queria vir aqui, mas nunca tive a chance.', "You're looking to buy?", 'Você quer comprar?', 2),
      r('You look so cool! What do you think?', 'Você está tão estiloso! O que acha?', 'A pretty modern look.', 'Um visual bem moderno.', 3),
      r('Would you mind poking around with me for a bit longer?', 'Você se importa de olhar mais um pouco comigo?', 'Of course.', 'Claro.', 2),
      r("I don't know how to describe it. It just seems perfect for my dad somehow.", 'Não sei explicar. Só parece perfeito para o meu pai.', 'Good choice.', 'Boa escolha.', 2),
      r("The more I thought about it, the more... empty I felt. Like I wasn't even me anymore.", 'Quanto mais eu pensava nisso, mais... vazia eu me sentia. Como se eu nem fosse mais eu.', 'Everyone deals with that.', 'Todo mundo passa por isso.', 2),
      r('He was so happy with them!', 'Ele ficou tão feliz com eles!', "I'm glad to hear that.", 'Que bom ouvir isso.', 2, lig=True),
    ]),
    ('4 → 5', [
      r("Probably didn't expect to be meeting me at the batting center, huh?", 'Aposto que você não esperava me encontrar no centro de rebatidas, né?', "It's a surprise, yeah.", 'É uma surpresa, sim.', 2),
      r('What do you think? That could work, right?', 'O que acha? Isso pode dar certo, né?', "Go ahead. I'll watch.", 'Vai lá. Eu fico olhando.', 3),
      r('I did it, Senpai! I hit the ball!', 'Consegui, Senpai! Acertei a bola!', 'I saw!', 'Eu vi!', 3, '"Congratulations." (parabéns) também dá +3.'),
      r("I'd forgotten how it felt to work that hard on someone else's behalf...", 'Eu tinha esquecido como é se esforçar tanto por outra pessoa...', "That's important.", 'Isso é importante.', 3),
      r('Was there anything else you wanted to try, Senpai?', 'Tem mais alguma coisa que você queria tentar, Senpai?', 'Swimming.', 'Natação.', 3, '"Gymnastics." (ginástica) também dá +3.', lig=True),
    ]),
    ('5 → 6', [livre('Sem escolhas que mudem os pontos (só na ligação: "You have to face it." ou "So what if it is?", +2).')]),
    ('6 → 7', [
      r('Siiigh...', 'Aaai...', 'You okay?', 'Tudo bem?', 2),
      r("I'm just worthless after all…", 'No fim, eu não valho nada…', "That isn't true.", 'Isso não é verdade.', 3),
      r('Senpai, will you go out with me again?', 'Senpai, sai comigo de novo?', 'Of course.', 'Claro.', 3, '"Another love confession?" (outra declaração de amor?) também dá +3.'),
      r('You might be just as tough as Kasumi... Amazing.', 'Você pode ser tão durona quanto a Kasumi... Incrível.', 'I love a good challenge.', 'Adoro um bom desafio.', 2, lig=True),
    ]),
    ('7 → 8', [
      r("Well, I guess it's important to have a balanced diet...?", 'Bem, acho que é importante ter uma alimentação equilibrada...?', 'Walk up to Sumire', 'Ir até a Sumire', 3),
      r("I don't even know if I'm worth showing off, let alone how to do it...", 'Nem sei se eu mereço aparecer, quanto mais como fazer isso...', "I'm here for you.", 'Estou aqui por você.', 3),
      r('Um, what do you think?', 'Hum, o que você acha?', "I'm in love.", 'Estou apaixonado.', 3),
      r("I don't think that'd change how I feel about it.", 'Não acho que isso mudaria o que eu sinto.', 'Sounds like progress.', 'Parece um progresso.', 3),
    ]),
    ('8 → 9', [
      r("I hope it's not too much trouble.", 'Espero que não seja muito incômodo.', "It's no problem.", 'Não é problema nenhum.', 3, '"We\'ll call it holiday hours." também dá +3.'),
      r("I'd like you to be there when I do... Is that okay?", 'Queria que você estivesse lá quando eu fizer isso... Pode ser?', 'Definitely.', 'Com certeza.', 3, '"Of course." também dá +3.'),
      r('I talked about wanting you to see me, and how that helped me stop worrying?', 'Lembra que eu falei que queria que você me visse, e que isso me ajudou a parar de me preocupar?', 'Of course I do.', 'Claro que lembro.', 3),
      r('I hope I still helped Kasumi somehow...', 'Espero ter ajudado a Kasumi de algum jeito...', 'I know you did.', 'Sei que ajudou.', 3, 'As outras opções também dão +3.'),
      r('There\'s something I need to tell you, Senpai!', 'Tenho uma coisa para te dizer, Senpai!', 'Go ahead.', 'Pode falar.', 3),
      e('(ela se declara)', '(ela se declara)', [
        ('I love you too.', 'Eu também te amo.', 'Caminho do romance'),
        ("Let's stay friends, okay?", 'Vamos continuar amigos, tá?', 'Caminho da amizade')]),
    ]),
    ('9 → 10', [
      r('I genuinely can\'t thank you enough.', 'Sinceramente, não tenho como te agradecer.', 'You did all the work.', 'Você fez tudo.', 3, 'As outras opções também dão +3.'),
      r('I want to keep my promise with her.', 'Quero cumprir a minha promessa com ela.', "I'm counting on you.", 'Conto com você.', 3),
    ]),
  ]),
'maruki': dict(
  dias='Segunda, terça, quarta e sexta, de dia.',
  local='Sala do conselheiro, no 1º andar da Shujin.',
  inicio='Começa em 13 de maio, com a história.',
  recompensa='No rank 10, a habilidade Wakefulness melhora a recuperação de SP da Mindfulness (do rank 5).',
  alerta='Não passa do rank 5 antes de 19 de setembro. Chegue ao rank 9 antes de 18 de novembro. Sem isso, você perde o terceiro semestre, a parte nova do Royal.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      r('Welcome! Thank you for coming.', 'Bem-vindo! Obrigado por vir.', 'We made a deal.', 'A gente fez um acordo.', 2, '"I\'m a little nervous." (estou meio nervoso) também dá +2.'),
      r("Maybe that's a little weird for you to hear from a guy you just met, huh?", 'Talvez seja meio estranho ouvir isso de alguém que você acabou de conhecer, né?', 'But it all sounds right.', 'Mas tudo faz sentido.', 3),
      r("You can have them! They're yours!", 'Pode ficar! São seus!', 'Well, okay.', 'Bom, tá bem.', 2),
    ]),
    ('2 → 3', [
      r("I'm glad the ones who came to me have taken some steps toward recovery.", 'Fico feliz que quem me procurou deu alguns passos para se recuperar.', 'So they have, huh?', 'Deram mesmo, né?', 2, '"Thanks to you, probably." também dá +2.'),
      r('You remember how I asked you to help me with my research?', 'Lembra que eu pedi a sua ajuda na minha pesquisa?', 'Of course.', 'Claro.', 2, '"Yeah, for our deal." também dá +2.'),
      r('Do you have any thoughts on this kind of pain?', 'O que você pensa sobre esse tipo de dor?', 'That one seems necessary.', 'Essa parece necessária.', 2),
      r('You helped me realize that purpose again. Thank you.', 'Você me ajudou a lembrar desse propósito. Obrigado.', 'Did that help?', 'Isso ajudou?', 2, '"Don\'t worry about it." também dá +2.'),
      r('I thought I\'d thank you once again for your help earlier.', 'Quis agradecer de novo pela ajuda de antes.', 'Good work over there.', 'Bom trabalho lá.', 2, lig=True),
    ]),
    ('3 → 4', [
      r("I had no idea a cat's claws were so sharp...", 'Não fazia ideia de que as garras de um gato eram tão afiadas...', 'I know, right…?', 'Pois é, né…?', 3),
      r('...like putting antibiotics on a scratch.', '...como passar antibiótico num arranhão.', "Is that what you're researching?", 'É isso que você está pesquisando?', 3),
      r("We'll even be able to perform more effective treatment for those people with wounded hearts.", 'Vamos até conseguir tratar melhor as pessoas de coração ferido.', "That's a grand plan.", 'É um plano grandioso.', 2, '"You\'re so kind." também dá +2.'),
      r("I'm on a shoestring budget, so I wouldn't be able to pay you!", 'Estou com o orçamento apertado, então não teria como te pagar!', 'That sounds fun.', 'Parece divertido.', 3),
      r('Is your schoolwork being affected?', 'Os seus estudos estão sendo prejudicados?', 'I feel completely fine.', 'Estou ótimo.', 2, lig=True),
    ]),
    ('4 → 5', [
      r('Go ahead, enjoy!', 'Vai, aproveita!', 'This looks great.', 'Parece ótimo.', 3),
      r("You can see this law in action just by observing how excited people get over limited-edition merchandise.", 'Dá para ver essa lei funcionando só de observar como as pessoas ficam empolgadas com produtos de edição limitada.', "You know, you're right.", 'Sabe que você tem razão?', 3),
      r('Your unconscious desires may have changed the taste of the cookie?', 'Os seus desejos inconscientes podem ter mudado o gosto do biscoito?', 'My senses lied to me!', 'Os meus sentidos me enganaram!', 2, '"Hey, as long as it tastes good." também dá +2.'),
      r('It would have been a subjective truth of your reality.', 'Seria uma verdade subjetiva da sua realidade.', 'I guess so.', 'Acho que sim.', 2),
      r('It ended up being another big academic discussion...', 'Acabou virando outra grande discussão acadêmica...', "I really don't mind.", 'Não me importo nem um pouco.', 2, lig=True),
    ]),
    ('5 → 6', [
      req('só depois de 19 de setembro.'),
      r('This is fantastic.', 'Isso é fantástico.', 'Another cup?', 'Mais uma xícara?', 2, '"We\'ve got curry too." (também tem curry) também dá +2.'),
      r("I'd appreciate if you'd help me talk through this again.", 'Ficaria grato se você me ajudasse a pensar nisso de novo.', 'I can do that.', 'Posso fazer isso.', 3),
      r("I don't think that would be enough to finally beat trauma. And I guess that's what I ultimately realized.", 'Não acho que isso bastaria para vencer um trauma de vez. E acho que foi isso que eu percebi no fim.', 'So give up.', 'Então desiste.', 2),
      r('Sorry for... hah... rushing out... phew... so suddenly... hah... earlier...', 'Desculpa por… ufa… sair correndo… ufa… tão de repente… mais cedo…', 'Calm down.', 'Calma.', 2, lig=True),
    ]),
    ('6 → 7', [
      r("I guess I've taken an academic interest in them.", 'Acho que fiquei com um interesse acadêmico por eles.', 'You really are dedicated.', 'Você é dedicado mesmo.', 3),
      r('How is such a feat even possible? Any ideas, Joker?', 'Como uma coisa dessas é possível? Alguma ideia, Joker?', 'No idea.', 'Não faço ideia.', 3, '"As in, removing them?" (tipo, tirar elas?) também dá +3.'),
      r("You think I'm getting anywhere here?", 'Você acha que estou chegando a algum lugar?', 'Sounds pretty far-fetched.', 'Parece meio forçado.', 3, '"It\'s intriguing." (é intrigante) também dá +3.'),
    ]),
    ('7 → 8', [
      r("I know it's been a while since you've had one, too!", 'Sei que faz tempo que você não come um também!', 'What do you mean?', 'Como assim?', 3),
      r("I'd like to take you to that buffet, as my way of thanking you. How does that sound?", 'Queria te levar naquele bufê, como agradecimento. O que acha?', 'Ooh, really?', 'Opa, sério?', 3),
      r('No holding back! Eat as much as you please!', 'Sem cerimônia! Come o quanto quiser!', 'Thanks for the food!', 'Obrigado pela comida!', 3),
      r("Oh, he's uhhh... how do I put it?", 'Ah, ele é… como posso dizer?', "We've made a deal.", 'A gente fez um acordo.', 3),
      r('My paper is finally almost finished.', 'O meu artigo finalmente está quase pronto.', 'Congratulations.', 'Parabéns.', 3, '"Way to go." também dá +3.'),
      r("Don't you wanna congratulate him too?", 'Você não quer dar os parabéns para ele também?', 'I sure do.', 'Claro que quero.', 2, '"Let\'s celebrate." também dá +2.'),
      r("Maybe it's because he knows I'm a little careless, though.", 'Talvez seja porque ele sabe que sou meio descuidado.', "He's a good friend.", 'Ele é um bom amigo.', 2, lig=True),
    ]),
    ('8 → 9', [
      r("I think this'll probably be the last time I come to you about the paper.", 'Acho que esta vai ser a última vez que te procuro por causa do artigo.', 'Kind of sad...', 'Meio triste...', 3),
    ]),
    ('9 → 10', [livre('O rank 10 vem com a história, se você chegou ao rank 9 antes de 18 de novembro. Nenhuma resposta muda os pontos.')]),
  ]),
'sojiro': dict(
  dias='Todas as noites, menos quarta. Em dias de chuva, o dia todo.',
  local='Atrás do balcão do café LeBlanc.',
  inicio='Começa em 20 de abril, no café LeBlanc.',
  recompensa='No rank 10, libera a fusão de Kohryu.',
  alerta='O Confidant trava no rank 4 até passar o prazo do Palace da pirâmide. O rank 7 exige Kindness (Bondade) no nível máximo. O rank 9 exige completar o pedido do Mementos "The Money-Grubbing Uncle". Ir bem nas provas e ajudar no café (fazer café, limpar) também rende pontos.',
  ranks=[
    ('1', [r("Just keep doing what you can. And don't cause any trouble, right?", 'Só continua fazendo o que pode. E não arruma confusão, entendeu?', 'Got it.', 'Entendi.', 3)]),
    ('1 → 2', [
      r("You know what I'm talking about, right?", 'Você sabe do que estou falando, né?', 'Making coffee.', 'Fazer café.', 2),
      r("Ugh… I don't know where he caught wind of this place.", 'Argh… Não sei como ele descobriu este lugar.', 'That guy seemed suspicious.', 'Aquele cara parecia suspeito.', 2),
      r('Besides, ladies love a guy who knows his coffee…', 'Além disso, as mulheres adoram um cara que entende de café…', 'I want the ladies to love me.', 'Quero que as mulheres me adorem.', 2),
      r("Seems like you're a quick study…", 'Parece que você aprende rápido…', 'Got it.', 'Entendi.', 2),
    ]),
    ('2 → 3', [
      r("…Are you listening to me? What grind are you supposed to use?", '…Está me ouvindo? Qual moagem você tem que usar?', 'Medium-fine.', 'Média-fina.', 2),
      r('Sorry, something just came up…', 'Desculpa, surgiu um imprevisto…', 'Is it trouble?', 'É problema?', 2),
      r("But don't worry, I'll put you to work…", 'Mas relaxa, vou te dar trabalho…', "I'm ready to work.", 'Estou pronto para trabalhar.', 2, '"Thank you in advance." também dá +2.'),
    ]),
    ('3 → 4', [
      r("That's because the acidity and the bean flavor profile all depend on the bean ratio…", 'É que a acidez e o sabor do grão dependem da proporção dos grãos…', 'Tell me more.', 'Me conta mais.', 3),
      r("It looks like Sojiro's in trouble. What should I do…?", 'Parece que o Sojiro está em apuros. O que eu faço…?', "Call Sojiro's phone.", 'Ligar para o Sojiro.', 3),
      r('Just let him do his thing, and get on with the job. Got it?', 'Deixa ele fazer as coisas dele e vai trabalhar. Entendeu?', 'Understood.', 'Entendido.', 2),
    ]),
    ('4 → 5', [
      req('espere passar o prazo do Palace da pirâmide.'),
      r('And what about you?', 'E você?', "I think I'm addicted!", 'Acho que estou viciado!', 3),
      r('I thought my pick-up lines were the best in town…', 'Eu achava que as minhas cantadas eram as melhores da cidade…', "She wasn't normal, huh?", 'Ela não era normal, né?', 3),
      r('That\'s why when I took her in, I vowed to keep this recipe alive…', 'Por isso, quando eu a acolhi, jurei manter esta receita viva…', 'It really paid off in the end.', 'No fim, valeu muito a pena.', 2),
      r("…It's only a problem when she asks for it three times a day.", '…O problema é só quando ela pede três vezes por dia.', 'She needs a balanced diet.', 'Ela precisa de uma dieta equilibrada.', 2),
    ]),
    ('5 → 6', [
      r("(cliente) By the way, what are your thoughts on So-chan's life of solitude?", '(cliente) Aliás, o que você acha da vida solitária do So-chan?', 'To each his own.', 'Cada um com a sua.', 2),
      r("(homem animado) Doesn't quite seem to be the best environment for Futaba…", '(homem animado) Não parece o melhor ambiente para a Futaba…', 'Shut your mouth.', 'Cala a boca.', 3),
      r("I don't even know how he managed to find me here…", 'Nem sei como ele conseguiu me achar aqui…', 'Saving Futaba was no mistake.', 'Salvar a Futaba não foi um erro.', 2),
      r("Futaba's fast asleep… Didn't mean to get you tangled up in all this mess.", 'A Futaba está dormindo… Não queria te enfiar nessa confusão.', 'If I can help somehow…', 'Se eu puder ajudar de algum jeito…', 2),
    ]),
    ('6 → 7', [
      req('Kindness (Bondade) no nível máximo (5).'),
      r("At the end of the day, the coffee and the curry people love so much are both just… excuses.", 'No fim, o café e o curry que as pessoas adoram são só… desculpas.', 'You might be right.', 'Talvez você tenha razão.', 2),
      r("And that's only because you helped us connect, so… thanks for that.", 'E isso só aconteceu porque você ajudou a gente a se aproximar, então… valeu.', 'Feel like a real dad now?', 'Se sente um pai de verdade agora?', 2),
    ]),
    ('7 → 8', [
      r("How about you? Anything you'd wanna add to the menu?", 'E você? Quer colocar alguma coisa no cardápio?', 'Something with curry.', 'Alguma coisa com curry.', 3),
      r('God damn… What a pain in the ass…', 'Droga… Que saco…', 'I was just protecting Futaba.', 'Eu só estava protegendo a Futaba.', 2),
    ]),
    ('8 → 9', [
      req('complete o pedido do Mementos "The Money-Grubbing Uncle".'),
      r('(investigador) How is it… living with Sakura-san?', '(investigador) Como é… morar com o Sakura-san?', "It's great.", 'É ótimo.', 3),
      r('(Futaba) …Sojiro?', '(Futaba) …Sojiro?', 'You have a great daughter.', 'Você tem uma filha ótima.', 3, '"Congrats." (parabéns) também dá +3.'),
      r("God, I'm a joke. Getting all sentimental like this? At my age?", 'Nossa, que ridículo. Ficando todo sentimental assim? Na minha idade?', 'You did great.', 'Você foi ótimo.', 2, 'As outras opções também dão +2.'),
    ]),
    ('9 → 10', [r('Oh… I told her about you too.', 'Ah… Eu também contei para ela sobre você.', 'Thank you.', 'Obrigado.', 3)]),
  ]),
'chihaya': dict(
  dias='Terça, quinta, sábado e domingo, à noite. Não aparece em dias de chuva.',
  local='Rua da luz vermelha de Shinjuku.',
  inicio='A partir de 23 de junho. Visite a Chihaya duas vezes, compre a Holy Stone e, depois da terceira visita, complete o pedido do Mementos "Ending the Boyfriend\'s Abuse".',
  recompensa='No rank 10, libera a fusão de Lakshmi.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [r("I suggest you don't try to get out of it...", 'Sugiro que você não tente fugir disso...', "I'll be there.", 'Eu vou estar lá.', 3)]),
    ('1 → 2', [
      r('Fate cannot be changed. Fate is absolute…', 'O destino não pode ser mudado. O destino é absoluto…', 'Open your mind to change.', 'Abra a mente para a mudança.', 2),
      r("So I'm going to get right to my question!...", 'Então vou direto à minha pergunta!...', 'Of course I am.', 'Claro que sim.', 2),
    ]),
    ('2 → 3', [livre('Nenhuma resposta muda os pontos neste rank.')]),
    ('3 → 4', [
      r('How can I become one of those people?', 'Como eu posso virar uma dessas pessoas?', 'Trust in yourself.', 'Confie em você.', 3),
      r('But talking to you about everything...', 'Mas conversar com você sobre tudo...', "I didn't do much.", 'Não fiz muita coisa.', 2),
    ]),
    ('4 → 5', [r('This way, I can suggest new alternatives...', 'Assim posso sugerir novas alternativas...', "You're such a hard worker.", 'Você é muito esforçada.', 3)]),
    ('5 → 6', [
      r("You must think I'm weird, huh?...", 'Você deve me achar estranha, né?...', "You're just Chihaya to me.", 'Para mim, você é só a Chihaya.', 3),
      r('But whenever I face the chairman...', 'Mas sempre que eu encaro o presidente...', 'Be honest with yourself.', 'Seja honesta consigo mesma.', 2),
    ]),
    ('6 → 7', [
      r("…I'm a terrible person, huh?", '…Eu sou uma pessoa horrível, né?', "I don't think so.", 'Acho que não.', 3),
      r("I'm done turning a blind eye!", 'Cansei de fazer vista grossa!', 'Are you gonna be okay?', 'Você vai ficar bem?', 2, '"Be careful." (toma cuidado) também dá +2.'),
    ]),
    ('7 → 8', [
      r('The chairman turned himself in!...', 'O presidente se entregou!...', 'I know.', 'Eu sei.', 3),
      r("It's almost like this curse... has passed.", 'É quase como se essa maldição... tivesse passado.', "I'm glad to hear that.", 'Que bom ouvir isso.', 3, '"That\'s some good luck." e "It\'s because you\'re strong." também dão +3.'),
      r('Are you… interested in older women…?', 'Você… se interessa por mulheres mais velhas…?', 'Hell yeah I am.', 'Com certeza, demais.', 3),
      r("But I didn't. I stood firm...", 'Mas eu não fiz. Fiquei firme...', 'It was all your own will.', 'Foi tudo pela sua vontade.', 2),
    ]),
    ('8 → 9', [r('All any of us ever wanted... to avoid our fates…', 'Tudo o que a gente queria... era fugir do nosso destino…', 'Well, fate can be changed.', 'Bom, o destino pode ser mudado.', 3)]),
    ('9 → 10', [r("…That's the fate I've chosen for myself!", '…Esse é o destino que eu escolhi para mim!', 'I support you.', 'Eu te apoio.', 3, '"You have strong convictions." (você tem convicções fortes) também dá +3.')]),
  ]),
'iwai': dict(
  dias='Quinta, sábado e domingo, à noite. Em dias de chuva, o dia todo.',
  local='Loja de airsoft Untouchable, em Shibuya.',
  inicio='Depois de 6 de maio: pergunte ao Iwai sobre o saco de papel que ele te entrega.',
  recompensa='No rank 10, libera a fusão de Attis.',
  alerta='Para começar, você precisa de Guts (Coragem) nível 4. No meio do rank 7, precisa de Guts no máximo. O rank 8 exige completar o pedido do Mementos "Shady Deal in the Shadows".',
  ranks=[
    ('1', [req('Guts (Coragem) nível 4.'), r(None, 'Ele diz que você vai ter que fazer por merecer o acordo.', "So what's my first job?", 'Então, qual é o meu primeiro serviço?', 3)]),
    ('1 → 2', [r(None, 'Ele está tossindo e fala de coisas estranhas acontecendo.', 'What should I do now?', 'O que eu faço agora?', 2, '"How\'s your cold?" (como está o seu resfriado?) também dá +2.')]),
    ('2 → 3', [r(None, 'Ele fala do passado dele na yakuza.', 'I always knew you were a thug.', 'Eu sempre soube que você era bandido.', 3, '"We made a deal, didn\'t we?" (a gente fez um acordo, não fez?) também dá +3.')]),
    ('3 → 4', [r(None, 'Ele pergunta sobre a sua recompensa.', "Where's my reward?", 'Cadê a minha recompensa?', 3)]),
    ('4 → 5', [r(None, 'Ele sofre por esconder as coisas do Kaoru.', "You're pathetic.", 'Você é patético.', 3, '"I\'ll stick around for the guns." (fico pelas armas) também dá +3.')]),
    ('5 → 6', [r(None, 'O Masa pergunta do que vocês estavam falando.', 'Girls.', 'De garotas.', 3, '"That\'s a secret." e "You should buy us something." também dão +3.')]),
    ('6 → 7', [r(None, 'Ele desconfia do comportamento do Tsuda.', 'Absolutely.', 'Com certeza.', 3, '"He\'s clever." (ele é esperto) também dá +3.')]),
    ('7 (meio do rank)', [req('Guts (Coragem) no nível máximo (5).'), r(None, 'O Tsuda pergunta sobre o trabalho que você teve.', 'I did it all for Iwai.', 'Fiz tudo pelo Iwai.', 3)]),
    ('7 → 8', [req('complete o pedido do Mementos "Shady Deal in the Shadows".'), r(None, 'Ele pergunta se uma pessoa consegue mudar tão rápido.', 'I guess I could consider it.', 'Acho que posso pensar nisso.', 3, '"If you pay me well." (se me pagar bem) também dá +3.')]),
    ('8 → 9', [r(None, 'Ele fala do destino do Tsuda, do Masa e do Kaoru.', 'Tell him the truth.', 'Conta a verdade para ele.', 3, '"Are you sure he\'s still alive?", "You need to trust your son.", "Kaoru is really strong-willed." e "He\'s a cool kid, huh?" também dão +3.')]),
    ('9 → 10', [r(None, 'Ele reflete sobre o Kaoru e sobre como mudou.', "It's up to you now, Iwai.", 'Agora é com você, Iwai.', 3, '"Kaoru won\'t lose." (o Kaoru não vai perder) também dá +3.')]),
  ]),
'takemi': dict(
  dias='Todos os dias, de dia. Em dias de chuva, também à noite.',
  local='Clínica de Yongen-jaya.',
  inicio='A partir de 18 de abril: vá à clínica e peça o "remédio especial".',
  recompensa='No rank 10, libera a fusão de Alice.',
  alerta='O rank 2 exige Guts (Coragem) nível 2. No meio do rank 7, precisa de Charm (Charme) nível 4. O rank 8 exige completar o pedido do Mementos "Bad Medicine".',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [r("Based on today's results, I think I can whip up some new medicine for next time. Drop by when you're ready for it.", 'Pelos resultados de hoje, acho que consigo fazer um remédio novo para a próxima. Passa aqui quando estiver pronto.', 'Please go easy on me.', 'Por favor, pega leve comigo.', 3)]),
    ('1 → 2', [
      req('Guts (Coragem) nível 2.'),
      r("You don't seem to be sick… Are you up to something illegal!?", 'Você não parece doente… Está aprontando alguma coisa ilegal!?', 'I have a bad heart.', 'Tenho problema no coração.', 2),
      r("*sigh* I'm so over this…", '*suspiro* Já cansei disso…', 'I agree.', 'Concordo.', 2),
      r('You know how it is. Some patients get sick on their way back home.', 'Você sabe como é. Tem paciente que passa mal no caminho de volta.', "I'm totally fine.", 'Estou ótimo.', 2, '"I think I have superpowers." (acho que tenho superpoderes) também dá +2.'),
    ]),
    ('2 → 3', [
      r('Participating in clinical trials run by a doctor like that?', 'Participar de testes clínicos feitos por uma médica dessas?', "I don't mind.", 'Não me importo.', 2, '"I need the medicine." (preciso do remédio) também dá +2.'),
      r("You… haven't told anyone about my drugs, right?", 'Você… não contou para ninguém sobre os meus remédios, né?', 'Of course not.', 'Claro que não.', 2),
    ]),
    ('3 → 4', [
      r('……', '(silêncio)', 'Dr. Takemi will help.', 'A doutora Takemi vai ajudar.', 2),
      r('…Hehe.', '…Hehe.', 'You seem happy.', 'Você parece feliz.', 3),
      r("Especially after approving that girl's consultation without my permission.", 'Principalmente depois de aprovar a consulta daquela menina sem a minha permissão.', "I'll reflect on my mistakes.", 'Vou refletir sobre os meus erros.', 2),
    ]),
    ('4 → 5', [
      r("That's why it's harmless for people who don't have the disease… probably.", 'Por isso é inofensivo para quem não tem a doença… provavelmente.', "That's good.", 'Que bom.', 3),
      r("Also… sorry for the long talk today. I wasn't planning on telling you all that.", 'E… desculpa pela conversa longa hoje. Eu não pretendia te contar tudo aquilo.', 'About Miwa-chan?', 'Sobre a Miwa-chan?', 2),
    ]),
    ('5 → 6', [
      r("That's my role as the Plague. I'm not suited for all this other stuff.", 'Esse é o meu papel de Peste. Não levo jeito para esse resto.', 'It suits you.', 'Combina com você.', 3),
      r("I'll need you to stick around just a little bit longer. I hope you can handle it.", 'Vou precisar que você aguente só mais um pouco. Espero que dê conta.', 'You can count on me.', 'Pode contar comigo.', 2, '"Anything for you." (qualquer coisa por você) também dá +2.'),
    ]),
    ('6 → 7', [
      r('……', '(silêncio)', "She's a great doctor.", 'Ela é uma ótima médica.', 2, 'As outras opções também dão +2.'),
      r("I can't…", 'Não consigo…', 'Just rest for today.', 'Só descansa hoje.', 2, '"Anything I can do?" também dá +2.'),
      r("Ugh. I wish I hadn't shown you that side of me…", 'Argh. Queria não ter mostrado esse meu lado…', 'We all do sometimes.', 'Todo mundo passa por isso às vezes.', 3),
    ]),
    ('7 (meio do rank)', [req('Charm (Charme) nível 4.'), r("I'm all out of allies…", 'Fiquei sem aliados…', "I'm your ally.", 'Eu sou seu aliado.', 2)]),
    ('7 → 8', [
      req('complete o pedido do Mementos "Bad Medicine".'),
      r("So she's… she's alive…", 'Então ela… ela está viva…', "Let's get to work, doctor.", 'Vamos ao trabalho, doutora.', 3, '"It\'s not over yet." (ainda não acabou) também dá +3.'),
      r('…Sorry. Just hang in there, OK?', '…Desculpa. Só aguenta firme, tá?', "It's for Miwa-chan.", 'É pela Miwa-chan.', 3, '"It\'s for you." (é por você) também dá +3.'),
      r('Miwa-chan was fighting all that time. I have to fight for her, too.', 'A Miwa-chan lutou esse tempo todo. Eu também tenho que lutar por ela.', "I'll be cheering you on.", 'Vou torcer por você.', 2),
    ]),
    ('8 → 9', [
      r('I have to thank you again. All this is thanks to you helping me with the clinical trials.', 'Tenho que te agradecer de novo. Tudo isso é graças à sua ajuda nos testes.', 'It was rough.', 'Foi difícil.', 3),
      e("…Don't tell me you're in love with me or something.", '…Não vai me dizer que está apaixonado por mim.', [
        ('I love you.', 'Eu te amo.', 'Caminho do romance (depois, responda "It isn\'t a joke.": não é brincadeira, +3)'),
        ("I'm glad we saw it through.", 'Que bom que fomos até o fim.', 'Caminho da amizade (+2)')]),
    ]),
    ('9 → 10', [r("And to have it happen when it did… Isn't the only logical conclusion to think that it's you?", 'E acontecer bem nessa hora… A única conclusão lógica não é pensar que foi você?', 'I wonder…', 'Será…', 2)]),
  ]),
'kawakami': dict(
  dias='Sexta e sábado, à noite. Em dias de chuva, o dia todo.',
  local='Ligação do telefone amarelo do café LeBlanc (ela vem até você).',
  inicio='Depois do Palace do museu: fale com o Mishima na Central Street de Shibuya à noite e, depois, com a Kawakami no corredor do 2º andar da Shujin.',
  recompensa='No rank 10, libera a fusão de Ardha.',
  alerta='Para chamar a Kawakami pelo telefone amarelo do LeBlanc, você precisa de Guts (Coragem) nível 3. Cada chamada custa 5.000 ienes até o rank 9. O rank 9 exige completar o pedido do Mementos "A Teacher Maid to Suffer".',
  romance='O romance é decidido no rank 9, com várias respostas seguidas.',
  ranks=[
    ('1', [req('Guts (Coragem) nível 3 para usar o telefone amarelo.'), r(None, 'Ela pede para você guardar o segredo de vocês.', 'Yeah, I get it.', 'Tá, eu entendo.', 3)]),
    ('1 → 2', [
      r(None, 'Ela pergunta se não dói ver uma empregada tão fofa toda suja.', 'It does.', 'Dói sim.', 2),
      r(None, 'Ela pergunta se você esperava algo estranho dela.', 'Absolutely not!', 'De jeito nenhum!', 2),
      r(None, 'Ela pergunta se pode limpar muito mais para você.', 'You have the wrong number.', 'Foi engano.', 2, lig=True),
    ]),
    ('2 → 3', [
      r(None, 'Ela comenta que o miojo caro faz diferença.', 'Yeah, they do.', 'Faz mesmo.', 2, '"Do some real cooking." (cozinha de verdade) também dá +2.'),
      r(None, 'Ela reclama que podem cortar o salário dos professores.', "I'll request you more often.", 'Vou te chamar mais vezes.', 3),
      r(None, 'Ela diz que você precisa comer direito.', 'Thanks.', 'Obrigado.', 2, lig=True),
    ]),
    ('3 → 4', [
      r(None, 'Ela conta que um homem disse preferir mulheres mais novas.', 'How rude.', 'Que grosseria.', 2),
      r(None, 'Ela pergunta se fica bonita de empregada.', 'You need to love yourself.', 'Você precisa se amar.', 3),
    ]),
    ('4 → 5', [
      r(None, 'Ela pergunta por que você ainda a chama, sabendo do dinheiro.', "It's fun.", 'É divertido.', 2, '"Who\'s the Master here?" (quem é o patrão aqui?) também dá +2.'),
      r(None, 'Ela conta que o chefe ameaçou demiti-la se continuasse a dar aula particular.', 'So, did you stop?', 'E aí, você parou?', 2),
      r(None, 'Ela comenta do cheiro de curry.', 'You want some?', 'Quer um pouco?', 2, lig=True),
    ]),
    ('5 → 6', [
      r(None, 'Ela diz que precisa de uma pausa.', 'Want to rest a bit?', 'Quer descansar um pouco?', 2),
      r(None, 'Ela não para de tossir.', 'Are you alright?', 'Você está bem?', 3, '"You should go home." (você devia ir para casa) também dá +3.'),
    ]),
    ('6 → 7', [
      r(None, 'Ela diz que vai mandar o dinheiro amanhã.', "Don't pay them.", 'Não paga eles.', 3),
      r(None, 'Ela acha que a única saída é ser transferida.', 'Think this through more.', 'Pensa melhor nisso.', 3),
    ]),
    ('7 → 8', [
      r(None, 'Ela diz que é isso que ela tem que fazer.', 'Is this what you really want?', 'É isso que você quer de verdade?', 3),
      r(None, 'Ela vai largar a escola e o trabalho de empregada, e pergunta o que você acha.', "If that's what you've decided.", 'Se foi isso que você decidiu.', 3, '"Be confident in your answer." também dá +3.'),
      r(None, 'Ela dá a resposta dela e pergunta o que você acha.', "That's the right choice.", 'É a escolha certa.', 3, '"You\'re asking a student?" (está perguntando para um aluno?) também dá +3.'),
      r(None, 'Ela promete nunca te trair, como professora.', 'I want to protect you.', 'Quero te proteger.', 3, '"That\'s reassuring." (isso me tranquiliza) também dá +3.'),
    ]),
    ('8 → 9', [
      req('complete o pedido do Mementos "A Teacher Maid to Suffer".'),
      r(None, 'Ela diz que vai estar velha quando realizar os sonhos.', 'Nonsense.', 'Bobagem.', 3),
      r(None, 'Ela diz que hoje deixa de ser a sua empregada.', 'What a bummer.', 'Que pena.', 3, '"Thank you for your service." (obrigado pelo serviço) também dá +3.'),
      e(None, 'Ela pergunta se você vai se sentir sozinho, e depois lembra que é professora e você é aluno.', [
        ('I want to keep seeing you. → I mean what I say. → I\'m a man, you\'re a woman.', 'Quero continuar te vendo. → Estou falando sério. → Eu sou homem, você é mulher.', 'Caminho do romance'),
        ('Not really. → Got it. → I\'m a master, you\'re a maid.', 'Na verdade, não. → Entendi. → Eu sou o patrão, você é a empregada.', 'Caminho da amizade')]),
    ]),
    ('9 → 10', [livre('O rank 10 vem sozinho depois do encontro. Nenhuma resposta muda os pontos.')]),
  ]),
'ohya': dict(
  dias='Todas as noites, inclusive com chuva.',
  local='Bar Crossroads, em Shinjuku.',
  inicio='Assim que você puder ir a Shinjuku, entre no bar Crossroads e fale com ela.',
  recompensa='No rank 10, libera a fusão de Beelzebub e a habilidade Legendary Scoop, que impede a segurança dos Palaces de subir.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [livre('O rank 1 vem quando você fala com ela pela primeira vez. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      r('...You have any photos or videos of it?', '...Você tem alguma foto ou vídeo disso?', 'Mishima might...', 'O Mishima talvez tenha...', 2),
      r("Why are you coming to a bar if you can't even drink alcohol?", 'Por que você vem a um bar se nem pode beber?', "It's for the article.", 'É pela matéria.', 2),
    ]),
    ('2 → 3', [
      r(None, 'Ela acha que o grupo é só de menores liderados por um bobo entediado.', "You shouldn't make assumptions.", 'Você não devia tirar conclusões.', 2),
      r("That's why I can't quit... and why I'll never give up.", 'É por isso que não posso largar... e nunca vou desistir.', 'Was she falsely accused?', 'Ela foi acusada injustamente?', 2),
    ]),
    ('3 → 4', [
      r("We're totally dating, aren't we, sweetie?", 'A gente está namorando, né, docinho?', 'Of course we are.', 'Claro que estamos.', 2, '"Don\'t tell anybody." (não conta para ninguém) também dá +2.'),
      r("I'll write you a solid article on the Phantom Thieves.", 'Vou escrever uma matéria caprichada sobre os Ladrões Fantasmas.', 'Leave it to me.', 'Pode deixar comigo.', 2, '"That was our deal." também dá +2.', lig=True),
    ]),
    ('4 → 5', [
      r(None, 'Ela promete provar a inocência da Kayo com a própria investigação.', "That's unforgivable.", 'Isso é imperdoável.', 3),
      r('For me digging up your records and such without asking, I mean...', 'Por eu ter fuçado a sua ficha sem pedir, quero dizer...', "I don't mind it.", 'Não me importo.', 2, lig=True),
    ]),
    ('5 → 6', [
      r("Ugh, my chief's such a shithead...", 'Argh, o meu chefe é um idiota...', 'He must not like you.', 'Ele não deve ir com a sua cara.', 2),
      r('Maybe Kayo really was the culprit.', 'Talvez a Kayo fosse mesmo a culpada.', 'You should trust in her.', 'Você devia confiar nela.', 2),
      r(None, 'Ela se culpa pelo que aconteceu e jura descobrir a verdade.', "That's the spirit.", 'Esse é o espírito.', 2, '"You\'re a great journalist." também dá +2.'),
      r("I'm only able to meet my insane quota because of the info you give me...", 'Só consigo bater a minha meta absurda por causa das informações que você me passa...', "I'll dig up some more for you.", 'Vou descobrir mais coisas para você.', 2, lig=True),
    ]),
    ('6 → 7', [
      r('What should I do? Should I go knock him out?!', 'O que eu faço? Vou lá e dou um soco nele?!', "Let's think of another way.", 'Vamos pensar em outro jeito.', 3, '"Don\'t let him provoke you." também dá +3.'),
      r('I wish I was better at controlling my emotions. Like you are.', 'Queria controlar melhor as minhas emoções. Como você.', "You're charming as you are.", 'Você é charmosa do jeito que é.', 3),
      r("I'll do whatever it takes to find her...!", 'Vou fazer o que for preciso para achar ela...!', "That's the spirit.", 'Esse é o espírito.', 2, lig=True),
    ]),
    ('7 → 8', [
      r('Say something.', 'Fala alguma coisa.', 'You seem tired.', 'Você parece cansada.', 2),
      r(None, 'Ela pede para você ir atrás do que aconteceu com a Kayo naquela noite.', "I'll go with you.", 'Eu vou com você.', 3, '"That\'s not like you." e "You need to pursue the truth." também dão +3.'),
      r("From now on, I'm always gonna chase the truth.", 'Daqui em diante, sempre vou correr atrás da verdade.', 'Good luck.', 'Boa sorte.', 2, '"Be careful." também dá +2.', lig=True),
    ]),
    ('8 → 9', [
      r("I'd get crushed if I tried to take them on without being fully prepared...", 'Eu seria esmagada se enfrentasse eles sem estar preparada...', "You're not giving up, are you?", 'Você não vai desistir, né?', 2),
      r("I'm sure I'll get targeted... so to be safe, you shouldn't come here again.", 'Com certeza vou virar alvo... então, por segurança, é melhor você não vir mais aqui.', "I can't leave you.", 'Não posso te deixar.', 3, '"I want to help." (quero ajudar) também dá +3.'),
    ]),
    ('9 → 10', [livre('O rank 10 vem sozinho depois do encontro. Nenhuma resposta muda os pontos.')]),
  ]),
'hifumi': dict(
  dias='Segunda, quarta, sábado e domingo, à noite. Em dias de chuva, o dia todo.',
  local='Igreja de Kanda.',
  inicio='A partir de 26 de junho, à noite, depois que o Yusuke fala dela no rank 2 dele. Kanda abre com uma reportagem na TV em 25 de junho.',
  recompensa='No rank 10, libera a fusão de Lucifer.',
  alerta='Para começar, você precisa de Charm (Charme) nível 3. O rank 8 exige Knowledge (Conhecimento) no nível máximo.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [req('Charm (Charme) nível 3.'), r(None, 'Vocês trocam contato.', 'Lucky me.', 'Que sorte a minha.', 3)]),
    ('1 → 2', [r(None, 'Melhores respostas deste rank, na ordem em que aparecem:', "That's interesting. → But you don't want to, right?", 'Que interessante. → Mas você não quer, né?', 2)]),
    ('2 → 3', [r(None, 'Melhores respostas deste rank, na ordem em que aparecem:', 'Describes you perfectly. → Having a difficult time? → Bring it on.', 'Descreve você perfeitamente. → Está passando por um momento difícil? → Pode vir.', 2)]),
    ('3 → 4', [r(None, 'Melhores respostas deste rank, na ordem em que aparecem:', "I didn't mind. → Must've been the katsu curry. → They're cool. → I'd love to. → Where shall we go next?", 'Não me importei. → Deve ter sido o katsu curry. → Eles são legais. → Eu adoraria. → Aonde vamos agora?', 2)]),
    ('4 → 5', [r(None, 'Melhores respostas deste rank, na ordem em que aparecem:', "She's scary. → You should stop then. → You've got a lot to deal with…", 'Ela dá medo. → Então você devia parar. → Você tem muita coisa para lidar…', 2)]),
    ('5 → 6', [r(None, 'Melhores respostas deste rank, na ordem em que aparecem:', "Is that frustrating? → Do you still like shogi? → Do what you love. → You're imagining things.", 'Isso te frustra? → Você ainda gosta de shogi? → Faça o que você ama. → Você está imaginando coisas.', 2)]),
    ('6 → 7', [
      r(None, 'Na primeira escolha que dá pontos:', 'It may come down to luck.', 'Pode ser questão de sorte.', 3),
      r(None, 'Quando ela fala do jogo decisivo:', 'I believe in you.', 'Eu acredito em você.', 3),
      r(None, 'No meio do rank 7:', "That won't work.", 'Isso não vai dar certo.', 2),
    ]),
    ('7 → 8', [req('Knowledge (Conhecimento) no nível máximo (5).'), r(None, 'Quando ela comenta sobre a mãe:', "I'm glad her heart changed.", 'Que bom que o coração dela mudou.', 3)]),
    ('8 → 9', [
      r(None, 'Antes da partida:', 'Give it all you got.', 'Dá tudo de si.', 2),
      r(None, 'Quando ela conta a decisão:', 'A very queenly decision.', 'Uma decisão digna de rainha.', 3),
      e(None, 'Na despedida e, depois, na conversa final:', [
        ('I want to stay by your side. → I want us to date.', 'Quero ficar do seu lado. → Quero que a gente namore.', 'Caminho do romance'),
        ("I want to become stronger. → We'll be friends forever.", 'Quero ficar mais forte. → Vamos ser amigos para sempre.', 'Caminho da amizade')]),
    ]),
    ('9 → 10', [r(None, 'Quando ela fala da próxima partida:', "You'll triumph in the end.", 'No fim, você vai vencer.', 3, '"Just don\'t lose." (só não perde) também dá +3.')]),
  ]),
'mishima': dict(
  dias='Todas as noites. Em dias de chuva, o dia todo.',
  local='Central Street de Shibuya. Depois, em Shinjuku e Akihabara, conforme essas áreas abrem.',
  inicio='Começa automaticamente em 6 de maio.',
  recompensa='No rank 10, libera a fusão de Sandalphon.',
  alerta='Os ranks do Mishima avançam com pedidos específicos do Mementos. Quando ele mandar mensagem com um alvo novo, resolva o pedido para liberar o próximo encontro.',
  ranks=[
    ('1', [livre('O rank 1 vem com a história. Nenhuma resposta muda os pontos.')]),
    ('1 → 2', [
      r('We need the Phantom Thieves to be seen in the proper light if we want to make the name popular, right?', 'A gente precisa que os Ladrões Fantasmas sejam vistos do jeito certo para o nome ficar famoso, né?', "You've done good, kid.", 'Mandou bem, garoto.', 3),
      r("It's like I'll be your strategic image management representative, so to speak.", 'É como se eu fosse o seu gerente estratégico de imagem, digamos assim.', 'Sounds cool.', 'Parece legal.', 3),
      r('At this point, I might as well pull an all-nighter fighting back!', 'A essa altura, vou virar a noite revidando!', 'Nice hustle, image manager.', 'Bela correria, gerente de imagem.', 2, lig=True),
    ]),
    ('2 → 3', [
      r("All thieves are supposed to have some special ladies, right?", 'Todo ladrão tem que ter umas garotas especiais, né?', 'Great idea.', 'Ótima ideia.', 3),
      r("Don't spill the beans, okay?", 'Não conta nada, tá?', "We're part of… the Phandom?", 'A gente faz parte… do Fandom?', 2, '"Let\'s tell them the truth." também dá +2.'),
      r("I was so busy with all the new forum posts, I didn't have time to really vet them too much.", 'Eu estava tão ocupado com os posts novos no fórum que nem deu para conferir direito.', "It's not your fault.", 'A culpa não é sua.', 2),
      r("It's always better to hear that kinda stuff in person, right?", 'Esse tipo de coisa é sempre melhor ouvir pessoalmente, né?', 'Of course.', 'Claro.', 2, 'As outras opções também dão +2.', lig=True),
    ]),
    ('3 → 4', [
      r("Oh, and it's just the two of us, so don't be afraid to go all out! What do you wanna eat?", 'Ah, e somos só nós dois, então pode caprichar! O que você quer comer?', 'Steak sounds good.', 'Um bife parece bom.', 3),
      r('But I guess our loving sponsors just wanted to show some support!...', 'Mas acho que os nossos queridos patrocinadores só quiseram dar uma força!...', "You're amazing.", 'Você é incrível.', 2),
      r("I guess it ended up being pretty good for our PR in the end, right?", 'No fim, acho que foi bom para a nossa imagem, né?', 'Yup.', 'Aham.', 2, lig=True),
    ]),
    ('4 → 5', [
      r('It cost me a lot of money…', 'Me custou muito dinheiro…', 'Is it for me?', 'É para mim?', 3),
      r('Some of the stuff up there is pretty scary… so it seemed like I might need a little protection.', 'Tem umas coisas lá bem assustadoras… então achei que ia precisar de uma proteção.', "That's a good idea.", 'É uma boa ideia.', 2),
      r("I'm gonna do everything in my power, so you can just kick back and relax!", 'Vou fazer tudo o que puder, então pode relaxar!', 'All right.', 'Beleza.', 2, lig=True),
    ]),
    ('5 → 6', [
      r("This one's massive!", 'Esse é enorme!', 'Just tell me already.', 'Fala logo.', 2, '"You sure are fired up…" também dá +2.'),
      r('I hear a rumor that a famous idol fell into his clutches…', 'Ouvi um boato de que uma ídolo famosa caiu nas garras dele…', 'Rumors are wrong all the time…', 'Boato vive errando…', 2),
      r("After all, I'm the only reason you guys have gotten this far, right?", 'Afinal, vocês só chegaram até aqui por minha causa, né?', 'Absolutely. Nice job.', 'Com certeza. Bom trabalho.', 2, lig=True),
    ]),
    ('6 (meio do rank)', [
      r('…I need to make sure our next target is one we can win against.', '…Preciso garantir que o próximo alvo seja um que a gente consiga vencer.', "You're so reliable.", 'Você é muito confiável.', 3),
      r("So… we're gonna purge them.", 'Então… a gente vai eliminar eles.', 'Sounds pretty twisted.', 'Parece bem distorcido.', 2, '"You really need to chill." também dá +2.'),
    ]),
    ('6 → 7', [
      r("I wonder if there's really any way a pathetic guy like me can help you…", 'Será que um cara patético como eu consegue mesmo te ajudar…', 'Maybe the Phan-Site?', 'Talvez o Phan-Site?', 3),
      r("It seems like enough evidence to make him a target, but I'm gonna look into this a little further...", 'Parece prova suficiente para ele virar alvo, mas vou investigar mais um pouco...', 'Kind of worrying…', 'Meio preocupante…', 2, '"It\'s your time to shine." também dá +2.', lig=True),
    ]),
    ('7 → 8', [
      r('… Run.', '… Corre.', "I'm not leaving.", 'Eu não vou embora.', 3),
      r('Urgh…', 'Argh…', 'Believe in yourself.', 'Acredita em você.', 2, 'As outras opções também dão +2.'),
      r("My whole act would've broken down if they didn't back off when they did...", 'A minha encenação toda ia desmoronar se eles não tivessem recuado na hora...', 'You were super cool.', 'Você foi muito maneiro.', 3, '"Wait, that was all an act?" também dá +3.'),
      r('Oh! B-But I have the model gun I got for self-defense!...', 'Ah! M-mas eu tenho a arma de brinquedo que comprei para me defender!...', "You'll be fine.", 'Você vai ficar bem.', 2, lig=True),
    ]),
    ('8 → 9', [
      r("I wish I had known that going in… One slip of the tongue in that act I pulled, and I would've been dead.", 'Queria ter sabido disso antes… Um deslize naquela encenação e eu estaria morto.', 'You showed some real courage.', 'Você mostrou muita coragem.', 3),
      r("You heard what he said about me… but do you really think some part of me's changed?", 'Você ouviu o que ele disse de mim… mas acha mesmo que algo em mim mudou?', 'The sparkle in your eyes.', 'O brilho nos seus olhos.', 2),
    ]),
    ('9 → 10', [r('So, I thought there had to be something I could do myself.', 'Então pensei que tinha que haver algo que eu mesmo pudesse fazer.', 'That was courageous.', 'Isso foi corajoso.', 3)]),
  ]),
'yoshida': dict(
  dias='Domingo à noite, até 13 de novembro.',
  local='Praça da estação de Shibuya.',
  inicio='A partir de 6 de maio: trabalhe duas vezes à noite na loja de gyudon e depois assista a um discurso do Yoshida à noite na praça da estação de Shibuya.',
  recompensa='No rank 10, libera a fusão de Asura. Cada rank também aumenta o seu Charm (Charme).',
  alerta='Ele só aparece aos domingos à noite, e o último encontro possível é em 13 de novembro. Não deixe para o fim do ano.',
  ranks=[
    ('1', [r("It's about my speech schedules from this point on...", 'É sobre a agenda dos meus discursos daqui em diante...', 'Let me write this down.', 'Deixa eu anotar.', 3)]),
    ('1 → 2', [
      r('Why do you want to become a politician?', 'Por que você quer ser político?', 'I want to improve my speech.', 'Quero melhorar a minha fala.', 2),
      r('What kind of politician do you want to be?', 'Que tipo de político você quer ser?', 'One with conviction.', 'Um com convicção.', 2, '"I don\'t know yet." também dá +2.'),
      r('That is the foundation of a great speech...', 'Essa é a base de um grande discurso...', 'That was helpful.', 'Isso ajudou.', 2),
      r('Did you take anything useful from it?', 'Você tirou algo útil disso?', 'It was helpful.', 'Foi útil.', 2, 'As outras opções também dão +2.'),
    ]),
    ('2 → 3', [
      r('(Matsushita) Tell me, what about Yoshida here drew you in?', '(Matsushita) Me diga, o que no Yoshida te atraiu?', 'His message.', 'A mensagem dele.', 2, '"His speaking skills." também dá +2.'),
      r('...use your experiences to forge your own conviction.', '...use as suas experiências para formar a sua própria convicção.', "You think I'll ever find it?", 'Você acha que um dia vou encontrar?', 2),
    ]),
    ('3 → 4', [
      r('The highlight, though, was your yelling.', 'Mas o ponto alto foi você gritando.', "I couldn't help myself.", 'Não consegui me segurar.', 2),
      r('...I hope you remember to cherish that, too.', '...espero que você se lembre de valorizar isso também.', 'I will.', 'Vou lembrar.', 2, '"Can\'t forget your roots." também dá +2.'),
    ]),
    ('4 → 5', [r("Do you think I've regained my confidence?", 'Você acha que recuperei a confiança?', "The media doesn't matter.", 'A mídia não importa.', 3)]),
    ('5 → 6', [
      r('(Matsushita) ...are you for or against them?', '(Matsushita) ...você é a favor ou contra eles?', "I don't really care.", 'Para mim, tanto faz.', 3),
      r('What would you do at a time like this?', 'O que você faria numa hora dessas?', "I'd decline.", 'Eu recusaria.', 3),
      r("...you don't lose sight of who you are.", '...você não perde de vista quem você é.', "I'll keep that in mind.", 'Vou me lembrar disso.', 2),
    ]),
    ('6 → 7', [r('(Benzo) Could you talk some sense into him?', '(Benzo) Você pode colocar juízo na cabeça dele?', 'You should decline.', 'Você devia recusar.', 2)]),
    ('7 → 8', [
      r('Join with Matsushita and take my revenge...', 'Me juntar ao Matsushita e me vingar...', "That's a difficult decision.", 'É uma decisão difícil.', 2),
      r('To achieve my dream, I have to set aside my beliefs.', 'Para realizar o meu sonho, tenho que deixar as minhas crenças de lado.', 'Stick to your beliefs.', 'Fique fiel às suas crenças.', 3),
      r("...never forget what's truly important to you...", '...nunca esqueça o que é importante de verdade para você...', "I'll never forget that.", 'Nunca vou esquecer isso.', 2),
    ]),
    ('8 → 9', [
      r("OK, I'm going to get started.", 'Certo, vou começar.', 'Do your best.', 'Faça o seu melhor.', 3),
      r("...it's the effect of you moving my heart.", '...é o efeito de você ter tocado o meu coração.', 'You had a change of heart.', 'O seu coração mudou.', 2),
    ]),
    ('9 → 10', [r("I didn't intend for any of this to happen though...", 'Mas eu não pretendia que nada disso acontecesse...', 'Your true self was revealed.', 'O seu verdadeiro eu apareceu.', 3, '"Don\'t let your guard down." também dá +3.')]),
  ]),
'oda': dict(
  dias='Segunda, terça e quinta, depois da aula. Também sábado de dia e em dias de chuva.',
  local='Fliperama de Akihabara.',
  inicio='Depois da mensagem do Mishima em 4 de setembro e do pedido "Winners Don\'t Use Cheats".',
  recompensa='No rank 10, libera a fusão de Mada e a habilidade Oda Special: os ataques do protagonista ignoram resistências.',
  alerta='O rank 3 exige sair para comer com o Shinya. O rank 9 exige completar o pedido do Mementos "A Mother\'s Aggression", que aparece no rank 8.',
  ranks=[
    ('1', [r(None, 'Quando ele aceita jogar com você:', "Call me when it's game time.", 'Me chama quando for hora de jogar.', 3)]),
    ('1 → 2', [
      r(None, 'Quando ele compara vocês dois:', "Don't compare me to you.", 'Não me compara com você.', 3),
      r(None, 'Na escolha seguinte:', 'So do I.', 'Eu também.', 3, '"I\'ll let them know." também dá +3.'),
      r(None, 'Na ligação deste rank:', "I'll work hard.", 'Vou me esforçar.', 2, '"So then I can beat you?" também dá +2.', lig=True),
    ]),
    ('2 → 3', [req('saia para comer com o Shinya.'), r(None, 'Quando ele se anima:', "That's the spirit.", 'Esse é o espírito.', 2), r(None, 'Na ligação deste rank:', 'Sure.', 'Claro.', 2, lig=True)]),
    ('3 → 4', [r(None, 'Quando ele aparece animado:', 'You seem happy.', 'Você parece feliz.', 3)]),
    ('4 → 5', [
      r(None, 'Quando ele enfrenta o rival:', 'Yeah, you tell him!', 'Isso, fala para ele!', 2),
      r(None, 'Na escolha seguinte:', 'Get your revenge.', 'Vai lá e dá o troco.', 2),
      r(None, 'Na ligação deste rank:', "I'll be cheering you on.", 'Vou torcer por você.', 2, '"Think you can take him?" também dá +2.', lig=True),
    ]),
    ('5 → 6', [
      r(None, 'Quando ele está inseguro:', 'I believe in you.', 'Eu acredito em você.', 3),
      r(None, 'Na escolha seguinte:', 'Not at all.', 'De jeito nenhum.', 3),
      r(None, 'Na ligação deste rank:', "Of course I won't.", 'Claro que não vou.', 2, lig=True),
    ]),
    ('6 → 7', [livre('Nenhuma resposta muda os pontos neste rank.')]),
    ('7 → 8', [
      r(None, 'Quando ele fala da mãe:', "No, she's not.", 'Não, ela não é.', 2, '"Is that what you think?" também dá +2.'),
      r(None, 'Na escolha seguinte:', 'I believe in them.', 'Eu acredito neles.', 3),
    ]),
    ('8 → 9', [
      req('complete o pedido do Mementos "A Mother\'s Aggression".'),
      r(None, 'Quando ele conta a novidade:', "I'm glad to hear that.", 'Que bom ouvir isso.', 3),
      r(None, 'Na escolha seguinte:', "It means you've matured.", 'Quer dizer que você amadureceu.', 3, '"No, that makes sense." também dá +3.'),
    ]),
    ('9 → 10', [livre('O rank 10 vem sozinho depois do encontro. Nenhuma resposta muda os pontos.')]),
  ]),
'morgana': dict(
  dias='Não precisa marcar encontro.',
  local='Sempre com você.',
  inicio='Começa em 15 de abril, com a história.',
  recompensa='No rank 10, a Persona da Morgana chega à forma final.',
  alerta='O Confidant da Morgana sobe sozinho, em datas fixas ou depois de eventos da história. Não existem respostas para escolher.',
  ranks=[('Quando cada rank sobe', [
    livre('Rank 1: 15 de abril. Libera as ferramentas de infiltração.'),
    livre('Rank 2: depois do primeiro tesouro roubado. Rank 3: depois do segundo Palace.'),
    livre('Rank 4: 20 de junho. Rank 5: depois do terceiro Palace. Rank 6: 25 de julho.'),
    livre('Rank 7: 29 de agosto. Rank 8: 17 de setembro. Rank 9: depois do quinto Palace.'),
    livre('Rank 10: 23 de novembro. A Persona da Morgana chega à forma final.'),
  ])]),
'igor': dict(
  dias='Não precisa marcar encontro.',
  local='Velvet Room.',
  inicio='Começa em 12 de abril, com a história.',
  recompensa='No rank 10, libera o Max Arcana Burst. Os ranks anteriores aumentam o espaço para guardar Personas.',
  alerta='O Confidant do Igor sobe sozinho, em datas fixas ou depois de eventos da história. Não existem respostas para escolher.',
  ranks=[('Quando cada rank sobe', [
    livre('Rank 1: 12 de abril. Rank 2: depois do primeiro Palace. Rank 3: 5 de maio.'),
    livre('Rank 4: depois do segundo Palace. Rank 5: 11 de junho. Rank 6: depois do quarto Palace.'),
    livre('Rank 7: 22 de agosto. Rank 8: 31 de agosto. Rank 9: 11 de outubro. Rank 10: 24 de dezembro.'),
  ])]),
'sae': dict(
  dias='Não precisa marcar encontro.',
  local='Com a história.',
  inicio='Começa em 9 de julho, com a história.',
  recompensa='No rank 10, libera a habilidade True Judgement.',
  alerta='O Confidant da Sae sobe sozinho, em datas fixas da história. Não existem respostas para escolher.',
  ranks=[('Quando cada rank sobe', [
    livre('Ranks 1 a 3: 9 de julho, 24 de julho e 22 de agosto. Rank 4: 23 de setembro.'),
    livre('Ranks 5 e 6: 12 de outubro e 28 de outubro. Ranks 7 a 10: 20 de novembro.'),
  ])]),
'gemeas': dict(
  dias='Sempre que a Velvet Room estiver aberta.',
  local='Velvet Room.',
  inicio='Começa em 18 de maio, na Velvet Room.',
  recompensa='No rank 10, libera o VIP Treatment: desconto para fundir Personas acima do seu nível.',
  alerta='As gêmeas não pedem respostas. Cada rank sobe quando você entrega a Persona pedida, com a habilidade certa. Use a calculadora de fusão do P5R para achar outras receitas.',
  ranks=[
    ('1', [livre('Entregue um Jack Frost com Mabufu. Receita: Berith + Apsaras (ou Mokoi + Apsaras).')]),
    ('2', [livre('Entregue uma Ame-no-Uzume com Frei. Receita: Suzaku + Berith, ou Cait Sith + Succubus e depois um skill card de Frei.')]),
    ('3', [livre('Entregue um Flauros com Tarukaja. Receita de três: Berith + Orobas + Eligor.')]),
    ('4', [livre('Entregue um Phoenix com Counter. Faça Jack-o\'-Lantern + Hua Po = Yaksini, depois Yaksini + Kelpie.')]),
    ('5', [livre('Entregue um Setanta com Rakukaja. Receita: Silky + Lamia. Libera o Special Treatment.')]),
    ('6', [livre('Entregue um Neko Shogun com Dekaja. Suba o Anzu até o nível 28 (aprende Dekaja), depois faça Anzu + Kodama + Sudama.')]),
    ('7', [livre('Entregue uma Lachesis com Tetraja. Suba a Clotho até o nível 28 (aprende Tetraja), depois funda com o Regent.')]),
    ('8', [livre('Entregue um Hecatoncheires com Masukunda. Suba a Lilim até aprender Masukunda, depois funda com Anzu ou Daisoujou.')]),
    ('9', [livre('Entregue um Bugs com Samarecarm. Receita de três: Pixie + Pisaca + Hariti (a Hariti aprende Samarecarm no nível 41). Exige o pedido do Mementos "The Lovesick Cyberstalking Girl".')]),
    ('10', [livre('Entregue um Seth com High Counter. O skill card vem do pedido "The Killer Who Cleans Up Trash" (a partir de 14 de outubro). Seth = Isis + Thoth + Anubis + Horus.')]),
  ]),
}
