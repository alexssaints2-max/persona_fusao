"""Respostas rank a rank dos Confidants do Persona 5 Royal.
Cada momento: r(situação em português, melhor resposta em inglês, tradução, pontos, outras opções)
ou e(situação, [(opção_en, opção_pt, efeito)]) para escolhas de caminho.
Pontos contam com uma Persona da mesma arcana. Fontes cruzadas: RPG Site e ClutchPoints."""

def r(situacao, resp, resp_pt, pts, alt=None):
    return dict(situacao=situacao, resp=resp, resp_pt=resp_pt, pts=pts, alt=alt, escolha=None)

def e(situacao, escolha):
    return dict(situacao=situacao, resp=None, resp_pt=None, pts=None, alt=None, escolha=escolha)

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
      r('Ele diz que talvez agora consiga ajudar mais.', "I'm counting on you.", 'Conto com você.', 3, '"You seem pretty excited." (você parece animado) também dá +3.'),
      r('Ele fica em silêncio, pensando na equipe de atletismo.', 'Do you want to go back?', 'Você quer voltar?', 2, '"Do you regret it?" (você se arrepende?) também dá +2.'),
      r(LIG + 'ele diz que devia ter continuado correndo.', "You're already fast enough.", 'Você já é rápido o bastante.', 2, 'As outras opções também dão +2.'),
    ]),
    ('2 → 3', [
      r('Silêncio depois da briga.', "Let's not fight.", 'Vamos não brigar.', 2),
      r('Ele diz que uma coisa não tem nada a ver com a outra.', 'Calm down, Ryuji.', 'Calma, Ryuji.', 3),
      r(LIG + 'ele admite que perde a cabeça fácil.', "I can't exactly blame you.", 'Não dá para te culpar.', 2),
    ]),
    ('3 → 4', [
      r('Ele conta que o Nakaoka não está se dando bem com os outros.', 'Are you worried about him?', 'Você está preocupado com ele?', 3),
      r('Ele não quer que os outros acabem como ele.', 'I know how you feel.', 'Sei como você se sente.', 3, '"But you\'re doing great." (mas você está indo muito bem) também dá +3.'),
    ]),
    ('4 → 5', [
      r('Ele pergunta se você trouxe as suas coisas.', 'Protein powder?', 'Proteína em pó?', 3),
      r('Ele diz "bom para eles".', 'You seem conflicted.', 'Você parece dividido.', 2, '"Do you want to rejoin?" (quer voltar para a equipe?) também dá +2.'),
      r('Ele está preocupado com o técnico Yamauchi.', "So he's an asshole?", 'Então ele é um babaca?', 3),
      r(LIG + 'ele diz que não está muito preocupado.', "Don't worry. I gotcha.", 'Relaxa. Estou com você.', 2),
    ]),
    ('5 → 6', [
      r('Ele pede ideias de onde treinar.', 'We can train at my place.', 'A gente pode treinar lá em casa.', 3),
      r('Ele diz que a briga é besteira.', 'You guys should trust Nakaoka.', 'Vocês deviam confiar no Nakaoka.', 3, '"This is no time for arguing." (não é hora de discutir) também dá +3.'),
      r('Ele pergunta se você entende o que ele quer dizer.', 'Absolutely.', 'Com certeza.', 3, '"More or less." (mais ou menos) também dá +3.'),
      r(LIG + 'ele conta que o Nakaoka apanhou calado.', "So he should've punched back?", 'Então ele devia ter revidado?', 2),
    ]),
    ('6 → 7', [
      r('Ele tem medo de que o Yamauchi expulse o Takeishi.', "Let's talk to Takeishi.", 'Vamos falar com o Takeishi.', 3),
      r('Ele admite um sentimento e diz que é assim que se sente.', "I think it's cool, Ryuji.", 'Acho isso legal, Ryuji.', 3),
      r(LIG + 'ele duvida que vão ouvir o que ele tem a dizer.', 'Never know until you try.', 'Só dá para saber tentando.', 2),
    ]),
    ('7 → 8', [
      r('Ele pergunta se você viu a violência.', 'Things turned out for the best.', 'No fim, deu tudo certo.', 3, '"You deserved it." (você mereceu) também dá +3.'),
      r('Ele agradece.', 'All I did was watch.', 'Eu só assisti.', 3),
      r('Ele compara a situação com uma corrida.', "You weren't cool though.", 'Mas você não foi nada legal.', 3),
      r(LIG + 'ele conta que os dois se acertaram.', 'So. Case closed?', 'Então, caso encerrado?', 2),
    ]),
    ('8 → 9', [
      r('Ele diz que cada um está seguindo o próprio caminho.', 'Are you satisfied now?', 'Está satisfeito agora?', 3),
      r('A equipe pediu para ele voltar.', "Don't do it.", 'Não volta.', 3),
      r('Ele diz que o seu lugar é onde você decide.', "You're right.", 'Você tem razão.', 3, '"I never realized that." (nunca tinha pensado nisso) também dá +3.'),
      r('Ele diz que está feliz por ter encontrado o lugar dele.', 'I agree.', 'Concordo.', 2),
      r(LIG + 'ele conta que o Yamauchi continua como técnico.', 'Congratulations.', 'Parabéns.', 2, '"Better watch out for them." (melhor ficar de olho neles) também dá +2.'),
    ]),
    ('9 → 10', [livre('O rank 10 vem sozinho depois do encontro. Nenhuma resposta muda os pontos.')]),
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
      r('Ela conta que também pediu desculpas.', 'Are you feeling better now?', 'Está se sentindo melhor agora?', 3, '"She\'s so strong." (ela é muito forte) também dá +3.'),
      r('Ela duvida de si mesma.', 'You might be right.', 'Talvez você tenha razão.', 3),
      r('Ela agradece.', "I couldn't just ignore you.", 'Eu não podia simplesmente te ignorar.', 3),
      r('Ela promete encontrar a resposta.', "I'll help.", 'Eu ajudo.', 3, '"Let\'s find it together." (vamos encontrar juntos) também dá +3.'),
      r(LIG + 'ela espera que você vá de novo da próxima vez.', 'Of course. You\'re my teammate.', 'Claro. Você é da minha equipe.', 2, 'As outras opções também dão +2.'),
    ]),
    ('2 → 3', [
      r('No treino para ela não se abalar, ela diz "uh-huh, e o que mais?".', 'Can we stop yet?', 'Já podemos parar?', 3),
      r('Ela conta que as substituições deixam as sessões de fotos uma loucura.', 'Has that happened to you?', 'Isso já aconteceu com você?', 3),
      r('Ela diz que tem trabalhado menos ultimamente.', 'The freedom sounds nice?', 'A liberdade parece boa?', 2),
      r(LIG + 'ela pergunta se a modelo a achou legal.', 'Could be.', 'Pode ser.', 2),
    ]),
    ('3 → 4', [
      r('Ela acha tudo assustador e difícil de entender.', 'I know what you mean.', 'Sei o que você quer dizer.', 3),
      r('Ela lembra que a Shiho falou mal dos desenhos dela.', "That's hilarious.", 'Isso é hilário.', 3),
      r('Ela tem uma ideia sobre uma ladra de anime.', 'Tell me?', 'Me conta?', 3),
      r('Ela quer aprender com elas.', 'Good idea.', 'Boa ideia.', 3),
      r('Ela quer estrelar filmes de ação.', 'Good luck with that.', 'Boa sorte com isso.', 3),
      r(LIG + 'ela pergunta se você treina o corpo.', 'I train everyday.', 'Treino todo dia.', 2, '"I carry Morgana in my bag." (carrego a Morgana na mochila) também dá +2.'),
    ]),
    ('4 → 5', [
      r('Ela pergunta se a Shiho também ia querer um.', 'Give it up.', 'Desiste.', 2),
      r('Ela admite que errou.', "She's amazing, huh...", 'Ela é incrível, né...', 2),
      r('Ela pergunta se o choro fingido da Mika impressionou.', 'It had grace.', 'Teve classe.', 2),
    ]),
    ('5 → 6', [
      r('Ela diz que precisa de alguém rindo dela para se sentir melhor.', 'It seems that way.', 'Parece que sim.', 3),
      r('Ela pergunta como pode ajudar a Shiho.', 'Comfort her.', 'Consolar a Shiho.', 3, '"Show her your strength." (mostrar a sua força) também dá +3.'),
      r(LIG + 'ela promete fazer algo pela Shiho.', "Someone's motivated.", 'Alguém está motivada.', 2, '"I\'ll cheer you on." (vou torcer por você) também dá +2.'),
    ]),
    ('6 → 7', [
      r('Ela se pergunta por que a Mika a quer.', 'She admires you.', 'Ela admira você.', 2),
      r('Ela quer ser uma modelo de verdade.', "Go get 'em, tiger.", 'Vai com tudo, campeã.', 2),
      r(LIG + 'ela vai fazer dieta e malhar.', 'You got this.', 'Você consegue.', 2),
    ]),
    ('7 → 8', [
      r('Ela quer afinar a cintura e firmar o corpo.', 'You have some real guts.', 'Você tem muita garra.', 3),
      r('Ela pergunta se o charme dela vai brilhar em algum lugar.', 'There\'s no doubt in my mind.', 'Não tenho a menor dúvida.', 3, '"I hope so." e "Good luck finding it." também dão +3.'),
      r('Ela diz que a Shiho não precisa se preocupar com ela.', 'So happy to hear that.', 'Que bom ouvir isso.', 3, '"I\'m sure she already knows." (tenho certeza de que ela já sabe) também dá +3.'),
      r(LIG + 'ela pensa em como a Shiho se sentiu na recuperação.', 'You can ask her yourself.', 'Você mesma pode perguntar a ela.', 2),
    ]),
    ('8 → 9', [
      r('Ela quer mostrar para a Shiho o quanto se esforça.', 'Hang in there.', 'Aguenta firme.', 3, '"I believe in you, Ann." (acredito em você, Ann) também dá +3.'),
      e('Ela diz: "estou sozinha de novo, né...?"', [
        ('You have me.', 'Você tem a mim.', 'Caminho do romance'),
        ('You have the others.', 'Você tem os outros.', 'Caminho da amizade')]),
      r(LIG + 'só no caminho do romance.', "I'm yours forever.", 'Sou seu para sempre.', 3),
    ]),
    ('9 → 10', [livre('O rank 10 vem sozinho depois do encontro. Nenhuma resposta muda os pontos.')]),
  ]),
'yusuke': dict(
  dias='Todos os dias, de dia. Em dias de chuva, também à noite.',
  local='Passagem subterrânea da estação de Shibuya.',
  inicio='Começa em 18 de junho, com a história, na passagem subterrânea de Shibuya.',
  recompensa='No rank 10, libera a fusão de Odin e a segunda evolução da Persona do Yusuke: Goemon vira Kamu Susano-o.',
  alerta='O rank 6 só acontece com Proficiency (Proficiência) nível 4.',
  ranks=[
    ('1', [r('Ele diz que vai dar o seu melhor se você pedir.', "I'll be asking a lot.", 'Vou pedir bastante.', 3)]),
    ('1 → 2', [
      r('Ele pede a sua opinião sincera sobre o quadro.', "It's novel.", 'É original.', 2, '"It\'s enigmatic." (é enigmático) também dá +2.'),
      r('Ele diz que isso vai salvar a carreira dele.', "I can't wait.", 'Mal posso esperar.', 3, '"I hope you\'re right." (espero que você esteja certo) também dá +3.'),
      r(LIG + 'ele quer manter o ritmo dos Ladrões Fantasmas.', "You're already doing enough.", 'Você já faz o bastante.', 2),
    ]),
    ('2 → 3', [
      r('Ele sente que o trabalho dele está vazio.', "Don't let it bother you.", 'Não deixa isso te abalar.', 2),
      r('Ele pergunta o que sobra dele sem a arte.', "This isn't like you.", 'Isso não é a sua cara.', 3),
      r('Ele precisa sair do bloqueio criativo.', "That's the spirit.", 'Esse é o espírito.', 2, '"How exactly?" (como, exatamente?) também dá +2.'),
      r(LIG + 'ele quer terminar dez desenhos hoje.', "That's the spirit.", 'Esse é o espírito.', 2),
    ]),
    ('3 → 4', [
      r('Ele agradece e desenha enquanto vocês remam.', 'Why are we in a boat?', 'Por que a gente está num barco?', 2, '"I should bring a girl here." (devia trazer uma garota aqui) também dá +2.'),
      r('Ele percebe que o preconceito escondeu a verdade.', 'Love comes in all forms.', 'O amor tem muitas formas.', 3),
      r(LIG + 'ele teme nunca entender o coração.', "Don't get discouraged.", 'Não desanima.', 2),
    ]),
    ('4 → 5', [
      r('Ele pede para você posar para ele.', 'Do you want me to strip?', 'Quer que eu tire a roupa?', 3),
      r('Ele pergunta se algum dia vai capturar a verdade.', "I'm sure you will.", 'Tenho certeza de que vai.', 3, '"It doesn\'t look like it." (não parece) também dá +3.'),
      r(LIG + 'ele se sente longe de entender o coração.', "There's still hope.", 'Ainda há esperança.', 2),
    ]),
    ('5 → 6', [
      r('Ele diz que o lugar não mudou nada.', 'It feels nostalgic.', 'Dá uma nostalgia.', 2),
      r('Ele pergunta por que o Madarame o acolheu.', 'Maybe he was sympathetic.', 'Talvez ele tivesse compaixão.', 3, '"I couldn\'t possibly tell you." (não tenho como saber) também dá +3.'),
      r(LIG + 'ele pergunta o que você achou do homem que vocês encontraram.', 'He had a certain dignity.', 'Ele tinha uma certa dignidade.', 2),
    ]),
    ('6 → 7', [
      r('Querem vender o Yusuke como um artista trágico.', 'What do you mean?', 'Como assim?', 2),
      r('Ele reclama que os artistas só pensam em dinheiro.', 'The truth is within you.', 'A verdade está dentro de você.', 3),
      r(LIG + 'ele se chama de vendido.', 'Calm down.', 'Calma.', 2, '"It\'s not a crime to enjoy sushi." (não é crime gostar de sushi) também dá +2.'),
    ]),
    ('7 → 8', [
      r('Ele pergunta qual modelo melhor representa a beleza.', 'It has to be Ann.', 'Tem que ser a Ann.', 2),
      r('Ele pergunta se isso é paixão pura.', "You've really grown, Yusuke.", 'Você cresceu muito, Yusuke.', 3),
    ]),
    ('8 → 9', [
      r('Ele pergunta o que a mãe pensava ao pintar "Sayuri".', 'Her love for her son.', 'O amor pelo filho.', 3, '"The pain of separation." (a dor da separação) também dá +3.'),
      r('Ele vai voltar a pintar para dar esperança às pessoas.', "You've really changed, Yusuke.", 'Você mudou muito, Yusuke.', 3),
    ]),
    ('9 → 10', [
      r('Ele chama o Madarame de "Sensei".', 'He was a good man deep down.', 'No fundo, ele era um homem bom.', 3, '"That was another aspect of him." (esse era outro lado dele) também dá +3.'),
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
    ('1', [r('Ela diz que foram experiências novas, e até divertidas.', "Let's go again sometime.", 'Vamos de novo um dia.', 3, 'As outras opções também dão +3.')]),
    ('1 → 2', [
      r('Ela comenta sobre bordéis.', "You're very well informed.", 'Você está bem informada.', 2),
      r('Ela fala do resgate.', 'That was dangerous.', 'Isso foi perigoso.', 3),
      r(LIG + 'ela fala de experiência prática.', "Couldn't agree more.", 'Concordo plenamente.', 3),
    ]),
    ('2 → 3', [
      r('Alguém pergunta "o que deu na presidente?".', 'You have the wrong idea.', 'Você entendeu errado.', 2),
      r('Ela conta que a achavam um robô.', 'You can change.', 'Você pode mudar.', 3),
      r(LIG + 'ela fala dos emojis do Buchimaru-kun.', 'Sounds like you two get along.', 'Parece que vocês se dão bem.', 3),
    ]),
    ('3 → 4', [
      r('Ela tirou nota menor no simulado.', "That's unlike you.", 'Isso não é a sua cara.', 2),
      r('Ela mostra o desenho da marca da enfermaria.', 'Why do you use it?', 'Por que você usa isso?', 3),
      r('Ela lembra de um sonho esquecido.', "That's an amazing goal.", 'É um objetivo incrível.', 3),
    ]),
    ('4 → 5', [
      r('A amiga dela vai a um encontro no Destinyland.', 'He sounds suspicious.', 'Ele parece suspeito.', 3),
      r('Ela pede para você fingir ser o namorado dela.', 'I got this.', 'Pode deixar comigo.', 3),
      r(LIG + 'ela acha que ele está enganando a Eiko.', 'Try to reach out to her.', 'Tenta falar com ela.', 3),
    ]),
    ('5 → 6', [
      r('O Tsukasa pergunta se vocês namoram mesmo.', 'Love comes in many forms.', 'O amor tem muitas formas.', 3),
      r(LIG + 'ele manda mensagens estranhas.', "Tell him you're on a date.", 'Diz que você está num encontro.', 2),
    ]),
    ('6 → 7', [
      r('Ela conta o que aconteceu com o pai.', "That's a horrible story.", 'Que história horrível.', 3, '"He was a noble man." (ele era um homem nobre) também dá +3.'),
      r('Ela fala do senso de justiça do pai.', "That's admirable.", 'Isso é admirável.', 3, '"I\'m sure he was happy." (tenho certeza de que ele era feliz) também dá +3.'),
      r('Ela pensa em como quer viver.', 'Do you have an answer?', 'Você tem uma resposta?', 2, '"You can figure that out now." também dá +2.'),
      r('A amiga brinca com um casamento duplo.', "I'm game if you are.", 'Topo, se você topar.', 2, '"Refuse her, please." também dá +2.'),
      r(LIG + 'ela pede para manter o namoro de mentira.', "It's the role I always hoped for.", 'É o papel que eu sempre quis.', 3),
    ]),
    ('7 → 8', [
      r('Ele chama a amiga de "princesa especial".', 'He says that to all the girls.', 'Ele diz isso para todas.', 2, '"That\'s how he ropes you in." também dá +2.'),
      r('Ela quer ajudar a amiga a perceber a verdade.', 'Absolutely.', 'Com certeza.', 3),
    ]),
    ('8 → 9', [
      r('O Tsukasa provoca: "eu te desafio!".', 'Get away from her!', 'Fica longe dela!', 3, 'As outras opções também dão +3.'),
      r('As pessoas perceberam a confusão.', 'We should get out of here.', 'A gente devia sair daqui.', 2),
      r('Ela bateu num amigo.', 'That was the right move.', 'Você fez a coisa certa.', 2),
      r('Ela pergunta como você conhece aquele lugar.', "I'm a regular here.", 'Sou cliente fiel.', 3, '"It\'s a popular meeting spot." também dá +3.'),
      e('Ela diz que vai ter que aprender sobre romance sozinha.', [
        ("I'll be your study partner.", 'Eu estudo com você.', 'Caminho do romance (ela pergunta se você gosta dela: responda "I do.")'),
        ("You'll find someone someday.", 'Um dia você vai encontrar alguém.', 'Caminho da amizade')]),
    ]),
    ('9 → 10', [
      r('Ela conta o sonho de chefiar uma organização contra o crime.', 'What an admirable goal.', 'Que objetivo admirável.', 3, '"Your father would be proud." (seu pai teria orgulho) também dá +3.'),
    ]),
  ]),
}
