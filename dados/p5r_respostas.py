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
  inicio='Fica disponível depois que você termina o Palace do Kaneshiro.',
  recompensa='No rank 10, libera a fusão de Cybele e a segunda evolução da Persona da Makoto: Johanna vira Anat.',
  alerta='O rank 6 só acontece com Charm (Charme) no nível máximo. O rank 9 só aparece depois que você conversa duas vezes com o homem irritado perto da livraria de Shinjuku e pergunta pelo Tsukasa.',
  romance='O romance é decidido no rank 9.',
  ranks=[
    ('1', [r("I've had all kinds of new experiences today… and it's even been a little fun.", 'Tive todo tipo de experiência nova hoje… e até que foi um pouco divertido.', "Let's go again sometime.", 'Vamos de novo um dia.', 3, '"It\'s a new you." e "The red-light district next?" também dão +3.')]),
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
}
