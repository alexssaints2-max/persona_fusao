# Segunda leva de respostas dos Social Links do Persona 4 Golden.
# Mesmo formato de p4g_social_links.py. Personagens com duas rotas (Sol e Força)
# usam 'rotas': lista de (título da rota, ranks).
from p4g_social_links import m, QUALQUER

PERSONAGENS_2 = [
{
 'slug': 'yosuke', 'nome': 'Yosuke Hanamura', 'arcana': 'O Mago', 'arcana_en': 'Magician', 'numero': 'I',
 'inicio': 'Começa automaticamente em 16 de abril, com a história.',
 'dias': 'Segunda, quinta, sexta, sábado e domingo. Não aparece em dias de chuva.',
 'local': 'Dias de aula: 2º andar do prédio das salas de aula. Domingos e feriados: Junes.',
 'recompensa': "No rank 10 você recebe o Buddy's Bandage, que libera a fusão de Mada.",
 'ranks': [
  ('1 → 2', [m("Sorry about that. You know me, I'm infamous around here.", 'Foi mal. Você sabe, eu sou famoso por aqui… do jeito ruim.', 'It must be tough.', 'Deve ser difícil.', 3)]),
  ('2 → 3', [
    m('Wait a minute… Am I starting to sound like Teddie?', 'Espera aí… Eu estou começando a falar igual ao Teddie?', "Hmm, you're looking hairier.", 'Hmm, você está ficando mais peludo.', 3),
    m('Looks like someone got my address. I get a lot of spam.', 'Parece que alguém pegou meu endereço. Recebo um monte de spam.', QUALQUER)]),
  ('3 → 4', [
    m('Phew, I\'m beat… I am not the complaints department...', 'Ufa, estou acabado… Eu não sou a central de reclamações...', "You're incredible.", 'Você é incrível.', 3),
    m('I have to do what I can…', 'Tenho que fazer o que posso…', "That's the spirit!", 'Esse é o espírito!', 3, obs='Algumas fontes indicam +2 para esta resposta, mas ela continua sendo a melhor.')]),
  ('4 → 5', [
    m("So…? You keep the goods under your futon?", 'E aí…? Você esconde as coisas embaixo do futon?', 'Of course.', 'Claro.', 3),
    m('So, you ever invited a girl in here?', 'E aí, já trouxe alguma garota aqui?', 'I will soon.', 'Em breve.', 3)]),
  ('5 → 6', [
    m("But hey, I'm glad you were there! Thanks.", 'Mas ei, que bom que você estava lá! Valeu.', 'It was fun.', 'Foi divertido.', 3),
    m("So… there's no need to bother with outsiders.", 'Então… não precisa se preocupar com quem é de fora.', "You're right.", 'Você tem razão.', 3)]),
  ('6 → 7', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.')]),
  ('7 → 8', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.')]),
  ('8 → 9', [
    m('Yosuke is smiling sadly…', 'O Yosuke sorri com tristeza…', 'Cheer up.', 'Anime-se.', 2),
    m("Just being born, living your life… Before you know it, you're already special to someone.", 'Só de nascer e viver… quando você vê, já é especial para alguém.', "You're right.", 'Você tem razão.', 3)]),
  ('9 → 10', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.')]),
 ]},
{
 'slug': 'kanji', 'nome': 'Kanji Tatsumi', 'arcana': 'O Imperador', 'arcana_en': 'Emperor', 'numero': 'IV',
 'inicio': 'A partir de 9 de junho, inicie manualmente: vá ao 2º andar do prédio das salas de aula, fale com a aluna perto da escada e depois encontre o Kanji no 1º andar do prédio de práticas. Responda "Yes I do" para chegar ao rank 1.',
 'dias': 'Quarta, quinta, sábado e domingo. Não aparece em dias de chuva.',
 'local': 'Dias de aula: 1º andar do prédio de práticas da escola. Domingos e feriados: lado norte da área comercial.',
 'recompensa': 'No rank 10 você recebe o Cute Strap, que libera a fusão de Rokuten Maoh e Odin.',
 'alerta': 'É o Social Link de membro do grupo mais fácil de perder, porque não começa sozinho.',
 'ranks': [
  ('1 → 2', [m("She's always apologizing for me. She's been sprouting more and more white hairs...", 'Ela vive pedindo desculpas por minha causa. Está ficando cada vez mais com cabelo branco...', 'You just need to change.', 'Você só precisa mudar.', 3)]),
  ('2 → 3', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve nas três falas deste rank.')]),
  ('3 → 4', [
    m('Ugh… when you met Ma at the hospital… she say anything about me?', 'Ugh… quando você encontrou a minha mãe no hospital… ela falou alguma coisa de mim?', 'Plenty.', 'Muita coisa.', 3),
    m("Oh, uhh… I'm gonna go now.", 'Ah, hã… eu vou indo.', "I'll go with you.", 'Vou com você.', 3),
    m("Oh… Anyways, sorry 'bout dragging you into this…", 'Ah… Enfim, foi mal te meter nisso…', "You're giving him a new one?", 'Você vai dar um novo para ele?', 3)]),
  ('4 → 5', [
    m('Er...', 'Hã...', QUALQUER),
    m("Hah, he said I'm cool...", 'Ha, ele disse que eu sou legal...', 'It was pretty amazing.', 'Foi bem incrível.', 3)]),
  ('5 → 6', [m("Strange situation I got myself into, ain't it?", 'Que situação estranha eu fui arrumar, né?', QUALQUER)]),
  ('6 → 7', [
    m("That okay with you, 'big bro'?", "Tudo bem por você, 'mano'?", 'Yeah, go ahead.', 'Pode ir.', 3),
    m("There's something else I gotta confront too, ain't there?", 'Tem mais uma coisa que eu preciso encarar, né?', QUALQUER)]),
  ('7 → 8', [
    m('... Come with me.', '... Venha comigo.', "Kanji didn't do anything.", 'O Kanji não fez nada.', 3),
    m('Hmph, so you admit it. Not a shred of remorse, either.', 'Hmpf, então você admite. E nem um pingo de remorso.', QUALQUER),
    m("What a load of… There's no way you're getting me to believe that!", 'Que absurdo… Você não vai me fazer acreditar nisso!', 'Tell him, Kanji.', 'Fala para ele, Kanji.', 3)]),
  ('8 → 9', [
    m("It's the first time I went on my own… Well, I had a lot to tell him.", 'Foi a primeira vez que eu fui sozinho… Bom, eu tinha muita coisa para contar para ele.', 'How was it?', 'Como foi?', 3),
    m("As long as there's someone like that snot-nosed kid to accept me, I ain't afraid of nothing!", 'Enquanto tiver alguém como aquele moleque para me aceitar, não tenho medo de nada!', 'Good for you.', 'Que bom para você.', 3)]),
  ('9 → 10', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.')]),
 ]},
{
 'slug': 'kou-daisuke', 'nome': 'Kou Ichijo e Daisuke Nagase', 'arcana': 'A Força', 'arcana_en': 'Strength', 'numero': 'XI',
 'inicio': 'A partir de 19 de abril, fale com o professor na sala dos professores para liberar os clubes. Depois, no 1º andar do prédio de aulas, entre no clube de basquete (Kou) ou de futebol (Daisuke). Você segue só com um deles.',
 'dias': 'Segunda, terça, quarta, sábado e domingo. Não aparece em dias de chuva.',
 'local': 'No clube esportivo que você escolheu.',
 'recompensa': 'No rank 10 você recebe a Letter to Kou ou a Spike Brush, e as duas liberam a fusão de Zaou-Gongen.',
 'alerta': 'Levar este Social Link ao rank 4 libera o Social Link da Ai (A Lua).',
 'rotas': [
  ('Kou Ichijo (basquete)', [
   ('1 → 2', [
     m('Hey, Aiya or Junes? You decide.', 'Ei, Aiya ou Junes? Você escolhe.', 'Junes.', 'Junes.', 3),
     m('Well, I do like me some sweets…', 'Bom, eu gosto de um docinho…', "I'm jealous.", 'Que inveja.', 2),
     m('You like sweets? Want me to get you some, too?', 'Você gosta de doce? Quer que eu pegue para você também?', 'Sure.', 'Quero.', 2)]),
   ('2 → 3', [
     m('...I want you to help him out.', '...quero que você ajude ele.', 'Just tell me how.', 'É só me dizer como.', 3),
     m("She calls it 'barbaric'.", "Ela chama de 'bárbaro'.", 'I can see that.', 'Dá para entender.', 2),
     m('So… I want you to help him out.', 'Então… quero que você ajude ele.', 'Leave it to me.', 'Pode deixar comigo.', 3)]),
   ('3 → 4', [
     m('Just the other day I was greeting people at one of those high society gatherings...', 'Outro dia eu estava cumprimentando gente numa dessas festas da alta sociedade...', "It's hard to imagine.", 'É difícil imaginar.', 2),
     m('Kou tries to sound cheerful...', 'O Kou tenta parecer animado...', 'Cheer up, man.', 'Anima aí, cara.', 2)]),
   ('4 → 5', [
     m('Hey. Practice over already?', 'Ei. O treino já acabou?', "You've got some nerve…", 'Você tem cara de pau…', 3),
     m("But me, I'm feeling like I've sunk to the bottom of the ocean.", 'Mas eu estou me sentindo no fundo do mar.', "Let's go do something fun.", 'Vamos fazer alguma coisa divertida.', 3)]),
   ('5 → 6', [
     m("Hey, what's his problem? Is he sick or something?", 'Ei, qual é o problema dele? Está doente?', QUALQUER),
     m('Right?', 'Né?', "You're right.", 'Você tem razão.', 3),
     m('I got some dirt on a bunch of other guys too, so we should have no problem getting together a full team.', 'Também tenho podres de vários outros caras, então montar um time completo não vai ser problema.', "You're quite a strategist.", 'Você é um estrategista e tanto.', 2)]),
   ('6 → 7', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve neste rank.')]),
   ('7 → 8', [
     m("I'm kinda worried.", 'Estou meio preocupado.', "Let's catch up to him.", 'Vamos alcançar ele.', 3),
     m('What are you two doing here?', 'O que vocês dois estão fazendo aqui?', 'You alright?', 'Você está bem?', 3)]),
   ('8 → 9', [
     m("And now that I don't have to wear that mask any more… I guess it's time to step off the stage.", 'E agora que não preciso mais usar aquela máscara… acho que é hora de sair de cena.', "Don't jump to conclusions?", 'Não tire conclusões precipitadas?', 3),
     m('...what do you think?', '...o que você acha?', 'It was written recently?', 'Foi escrito há pouco tempo?', 3),
     m("How 'bout you? Wanna go for a dip?", 'E você? Quer dar um mergulho?', QUALQUER)]),
   ('9 → 10', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.')]),
  ]),
  ('Daisuke Nagase (futebol)', [
   ('1 → 2', [m("Hey. Tear down the goals and clean up before you leave, alright?", 'Ei. Desmontem os gols e arrumem tudo antes de ir, beleza?', 'Thanks for the help.', 'Valeu pela ajuda.', 2)]),
   ('2 → 3', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Não há escolhas neste rank.')]),
   ('3 → 4', [m('Whatever… girls are a pain in the ass, right?', 'Tanto faz… garotas dão trabalho, né?', 'Right on.', 'Com certeza.', 2)]),
   ('4 → 5', [m("Kou is also beaming like it's all thanks to him...", 'O Kou também está radiante, como se fosse tudo mérito dele...', "I'm just getting warmed up.", 'Eu só estou esquentando.', 3)]),
   ('5 → 6', [m('I have to do some family stuff today, though. Would next time be okay?', 'Hoje eu tenho umas coisas de família. Pode ser da próxima vez?', 'Anything for you guys.', 'Qualquer coisa por vocês.', 3, obs='Exige Compreensão nível 4.')]),
   ('6 → 7', [
     m("I have to do the class record today, so don't wait up for me.", 'Hoje tenho que fazer o diário da turma, então não me esperem.', QUALQUER),
     m("Tell you what, we'll talk over mapo rice. My treat!", 'Vamos fazer assim: a gente conversa comendo mapo. Eu pago!', 'Sounds good.', 'Fechado.', 3),
     m('You think it could be related…?', 'Você acha que pode ter relação…?', 'Could be.', 'Pode ser.', 3),
     m('What do you think?', 'O que você acha?', "We've got a problem.", 'Temos um problema.', 3),
     m('Kou is looking at you expectantly…', 'O Kou olha para você, esperando…', 'Count me in.', 'Pode contar comigo.', 3)]),
   ('7 → 8', [
     m('The quarrel starts to escalate...', 'A briga começa a esquentar...', 'Stop them.', 'Separar os dois.', 3),
     m("You got that?! It's my life! You guys have nothing to do with it.", 'Entenderam?! A vida é minha! Vocês não têm nada com isso.', QUALQUER),
     m('You can be pretty sincere when you want to, Daisuke.', 'Você sabe ser bem sincero quando quer, Daisuke.', "That's his charm.", 'Esse é o charme dele.', 3)]),
   ('8 → 9', [m("I wonder if she's as stuck in the past as I am...", 'Será que ela está tão presa ao passado quanto eu...', 'Could be.', 'Pode ser.', 3)]),
   ('9 → 10', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha vale pontos neste rank.')]),
  ]),
 ]},
{
 'slug': 'ayane-yumi', 'nome': 'Ayane Matsunaga e Yumi Ozawa', 'arcana': 'O Sol', 'arcana_en': 'Sun', 'numero': 'XIX',
 'romance': True,
 'inicio': 'A partir de 25 de abril, entre no clube de música (Ayane) ou no clube de teatro (Yumi). Você segue só com uma delas.',
 'dias': 'Segunda, terça e sexta. Não aparece em dias de chuva.',
 'local': 'No clube cultural que você escolheu.',
 'recompensa': 'No rank 10 você recebe o Handmade Ticket (Ayane) ou o Annotated Script (Yumi), e os dois liberam a fusão de Asura.',
 'romance_nota': 'Com a Ayane, o romance é decidido no rank 7 para 8. Com a Yumi, no rank 9 para 10.',
 'rotas': [
  ('Ayane Matsunaga (música)', [
   ('1 → 2', [
     m('I wish I had as much talent as you.', 'Queria ter tanto talento quanto você.', 'You do have talent.', 'Você tem talento, sim.', 3),
     m('Cleanup looks like a big task for just one person…', 'Arrumar tudo parece muito trabalho para uma pessoa só…', 'Help out.', 'Ajudar.', 3)]),
   ('2 → 3', [
     m("I think I'll stick around and practice...", 'Acho que vou ficar e praticar mais...', 'Forget about it today.', 'Deixa isso para lá hoje.', 3),
     m("...not that I'll be in it, but still...", '...não que eu vá participar, mas mesmo assim...', QUALQUER),
     m('Because there are lots of other things I can do for the club...', 'Porque tem muita coisa que eu posso fazer pelo clube...', "That's a great attitude.", 'Que ótima atitude.', 2)]),
   ('3 → 4', [
     m("Shoot… I still can't play the part...", 'Droga… ainda não consigo tocar essa parte...', QUALQUER),
     m("It'd be nice to be able to play outside...", 'Seria bom poder tocar ao ar livre...', 'Alright, follow me.', 'Beleza, vem comigo.', 3, obs='Exige Coragem. Alternativa: "Want me to help out?" (quer ajuda?), também +3, mas exige Compreensão.')]),
   ('4 → 5', [
     m('As the others leave, Ayane stays engrossed in her practice...', 'Enquanto os outros saem, a Ayane continua concentrada no treino...', QUALQUER),
     m("I can't… I can't do it...", 'Eu não… eu não consigo...', "It's okay to mess up.", 'Tudo bem errar.', 3, obs='Exige Compreensão nível 3.')]),
   ('5 → 6', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Este rank sobe sozinho, sem escolhas.')]),
   ('6 → 7', [
     m('The other members are remaining silent...', 'Os outros membros ficam em silêncio...', 'Stick up for Ayane.', 'Defender a Ayane.', None, obs='Não vale pontos, mas aumenta Expressão.'),
     m('Ayane is weeping...', 'A Ayane está chorando...', 'Hold her.', 'Abraçar ela.', 3)]),
   ('7 → 8', [m('What should you do…?', 'O que você faz…?', escolha=[
     ('Reveal your feelings for her.', 'Revelar o que sente por ela.', 'Caminho do romance'),
     ('Change the subject.', 'Mudar de assunto.', 'Caminho da amizade')])]),
   ('8 → 9', [m('Ayane looks at the ground nervously.', 'A Ayane olha para o chão, nervosa.', 'Wanna go out and have fun?', 'Quer sair para se divertir?', 3, obs='Só no caminho do romance. Na amizade, o rank sobe sozinho.')]),
   ('9 → 10', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Este rank sobe sozinho nos dois caminhos.')]),
  ]),
  ('Yumi Ozawa (teatro)', [
   ('1 → 2', [
     m('The line began…', 'A fala começava…', QUALQUER),
     m('Then it went...', 'Depois seguia...', QUALQUER),
     m("...but I do want us to take it seriously, so give it a shot, okay?", '...mas eu quero que a gente leve isso a sério, então capricha, tá?', "I'll give it my all!", 'Vou dar o meu melhor!', 3)]),
   ('2 → 3', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve neste rank.')]),
   ('3 → 4', [
     m('...was I wrong when I said that?', '...eu estava errada quando disse aquilo?', 'No.', 'Não.', 3),
     m('...anywhere but at home.', '...qualquer lugar, menos em casa.', 'Is something wrong?', 'Aconteceu alguma coisa?', 3),
     m('Just forget about this, okay?', 'Esquece isso, tá?', 'Okay.', 'Tá bom.', 3)]),
   ('4 → 5', [m('Why are you…?', 'Por que você…?', 'Just passing by.', 'Só estava passando.', 3)]),
   ('5 → 6', [
     m("...I just came from dad's - that man's room...", '...acabei de vir do quarto do meu pai… daquele homem...', 'How is your mother?', 'Como está a sua mãe?', 2),
     m('...why do I have to go through all of this? Why me?!', '...por que eu tenho que passar por isso? Por que eu?!', QUALQUER)]),
   ('6 → 7', [m("...He's so stupid.", '...Ele é tão idiota.', "He's a kind father.", 'Ele é um pai gentil.', 3)]),
   ('7 → 8', [m("There's… just some things I just don't understand.", 'Tem… umas coisas que eu simplesmente não entendo.', 'Gently encourage her.', 'Encorajar ela com carinho.', 3)]),
   ('8 → 9', [
     m('Yumi is not doing good.', 'A Yumi não está bem.', QUALQUER),
     m('Yumi seems to be enduring the tragedy.', 'A Yumi parece estar aguentando a tragédia.', QUALQUER),
     m('I am good at something… but what kind of thing?', 'Eu sou boa em alguma coisa… mas em quê?', "You're always cheerful.", 'Você está sempre de bom humor.', 3)]),
   ('9 → 10', [m("I'll turn around, so if you're going to reject me, just leave the room...", 'Vou me virar de costas, então, se for me rejeitar, é só sair da sala...', escolha=[
     ('Hug her.', 'Abraçar ela.', 'Caminho do romance'),
     ('Leave.', 'Sair.', 'Caminho da amizade')])]),
  ]),
 ]},
{
 'slug': 'naoki', 'nome': 'Naoki Konishi', 'arcana': 'O Enforcado', 'arcana_en': 'Hanged Man', 'numero': 'XII',
 'inicio': 'A partir de 8 de junho, fale com o Naoki no 1º andar da escola e volte a falar com ele em dias seguidos. Depois de algumas visitas, o Social Link começa.',
 'dias': 'Segunda a quinta. Não aparece em dias de chuva.',
 'local': 'Dias de aula: 1º andar do prédio principal da escola. Feriados: lado norte da área comercial.',
 'recompensa': 'No rank 10 você recebe a Junes Receipt, que libera a fusão de Attis.',
 'ranks': [
  ('1 → 2', [
    m("I usually eat here a lot because it's so close to our place, but for some reason, I haven't eaten here recently.", 'Eu costumava comer muito aqui porque fica perto de casa, mas por algum motivo não tenho vindo.', 'Too busy?', 'Muito ocupado?', 3),
    m("I mean… what exactly is an 'admirable life' anyway?", "Quer dizer… o que é uma 'vida admirável', afinal?", "I don't know.", 'Não sei.', 3)]),
  ('2 → 3', [
    m("Naoki is laughing like he's having a good time.", 'O Naoki ri como se estivesse se divertindo.', 'Ask him to tell another story.', 'Pedir para ele contar outra história.', 3),
    m('Naoki is biting his lip…', 'O Naoki está mordendo o lábio…', "You're not saying anything?", 'Você não vai falar nada?', 3)]),
  ('3 → 4', [
    m('Naoki looks distressed...', 'O Naoki parece aflito...', 'Talk back to the lady.', 'Responder à senhora.', 3, obs='Exige Coragem nível 4. Alternativa: "Flatter the lady." (elogiar a senhora), também +3, mas exige Expressão nível 4.'),
    m("I'm sorry… it's a little awkward to be around me, huh?", 'Desculpa… é meio estranho ficar perto de mim, né?', "It's not your fault.", 'Não é culpa sua.', 3)]),
  ('4 → 5', [
    m('......', '......', "That's a good idea.", 'É uma boa ideia.', 3),
    m('...I have to do it.', '...eu tenho que fazer isso.', QUALQUER)]),
  ('5 → 6', [
    m("They got all suspicious of me suddenly. I wasn't expecting that at all.", 'Eles ficaram desconfiados de mim de repente. Eu não esperava isso.', QUALQUER),
    m('Am I really that pitiable…?', 'Eu sou tão digno de pena assim…?', "You're not the only one.", 'Você não é o único.', 3)]),
  ('6 → 7', [m('I wanted to apologize for that.', 'Eu queria pedir desculpa por aquilo.', "I don't mind.", 'Não me importo.', 3)]),
  ('7 → 8', [
    m("Ironic, isn't it?", 'Irônico, né?', QUALQUER),
    m('Yosuke-san sure is nosy. Oh wait, so are you...', 'O Yosuke é bem intrometido. Ah, espera, você também...', "We can't just ignore you.", 'A gente não pode simplesmente te ignorar.', 3)]),
  ('8 → 9', [
    m("Because I wasn't able to cry like the actors on TV, I thought that maybe I didn't actually like sis...", 'Como eu não consegui chorar igual aos atores da TV, achei que talvez eu não gostasse da minha irmã...', 'People are different.', 'Cada pessoa é diferente.', 3),
    m("She must've wanted to live more, huh?", 'Ela devia querer viver mais, né?', QUALQUER),
    m('Naoki is biting his lip…', 'O Naoki está mordendo o lábio…', 'She can hear you.', 'Ela consegue te ouvir.', 3, obs='Alternativa: "Just let it all out, Naoki." (pode desabafar, Naoki), também +3, mas exige Compreensão nível 5.')]),
  ('9 → 10', [m("It's all thanks to you.", 'É tudo graças a você.', "I didn't do anything.", 'Eu não fiz nada.', 3)]),
 ]},
{
 'slug': 'nanako', 'nome': 'Nanako Dojima', 'arcana': 'A Justiça', 'arcana_en': 'Justice', 'numero': 'VIII',
 'inicio': 'Começa automaticamente em 3 de maio, com a história.',
 'dias': 'À noite, em casa, nos dias em que o Dojima não está.',
 'local': 'Na casa dos Dojima.',
 'recompensa': 'No rank 10 você recebe a Family Photo, que libera a fusão de Sraosha.',
 'alerta': 'Prazo: chegue ao rank 10 até 31 de outubro. Ela disputa as noites com o Social Link do Dojima. Alguns ranks exigem Expressão: nível 3 para os ranks 3 e 4 e nível máximo para o rank 5 para 6.',
 'ranks': [
  ('1 → 2', [
    m('Nanako is fidgeting.', 'A Nanako está inquieta.', 'Go ahead and ask.', 'Pode perguntar.', 3),
    m('Are you an only child?', 'Você é filho único?', "That's right.", 'Isso mesmo.', 3),
    m('A little sister?', 'Uma irmã mais nova?', 'I have you.', 'Eu tenho você.', 3)]),
  ('2 → 3', [
    m("Dad'll be disappointed.", 'O papai vai ficar decepcionado.', "Let's go buy some together.", 'Vamos comprar juntos.', 3),
    m('Nanako looks sad.', 'A Nanako parece triste.', "It's not Nanako's fault.", 'Não é culpa da Nanako.', 3, obs='Exige Expressão nível 3.')]),
  ('3 → 4', [m('What happens to a person when they die?', 'O que acontece com uma pessoa quando ela morre?', 'They go to heaven.', 'Elas vão para o céu.', 3)]),
  ('4 → 5', [
    m("What do they mean by 'real'?", "O que eles querem dizer com 'de verdade'?", 'A person you love a lot.', 'Uma pessoa que você ama muito.', 3),
    m("Daddy doesn't come home...", 'O papai não volta para casa...', 'Did he say that?', 'Ele disse isso?', 3),
    m('What should you do?', 'O que você faz?', 'Listen to her talk.', 'Ouvir o que ela tem a dizer.', 3, obs='Exige Compreensão nível 3.')]),
  ('5 → 6', [m("He can't come, huh?", 'Ele não pode vir, né?', "I'll ask him with you.", 'Eu peço para ele junto com você.', 3)]),
  ('6 → 7', [
    m('Big bro…', 'Irmãozão…', "Let's go home.", 'Vamos para casa.', 3),
    m("She'll listen to you…", 'Ela vai te ouvir…', QUALQUER),
    m('Is he going to throw me away, too…?', 'Ele vai me jogar fora também…?', QUALQUER)]),
  ('7 → 8', [
    m('The teacher will yell at me.', 'A professora vai brigar comigo.', "I'll help you look for it.", 'Eu te ajudo a procurar.', 3),
    m('Why did dad stop smiling…?', 'Por que o papai parou de sorrir…?', "He's lonely too.", 'Ele também se sente sozinho.', 3)]),
  ('8 → 9', [
    m('Big bro… I love my dad.', 'Irmãozão… eu amo o meu pai.', 'He loves you too.', 'Ele também te ama.', 3),
    m('…losing someone he loves.', '…perder alguém que ele ama.', 'He still has you.', 'Ele ainda tem você.', 3),
    m('What would you do?', 'O que você faria?', 'Talk to Nanako.', 'Conversar com a Nanako.', 3)]),
  ('9 → 10', [
    m('Big bro, can you make me a salad?', 'Irmãozão, você faz uma salada para mim?', 'Sure thing.', 'Claro.', 3),
    m("You're my family too...", 'Você também é a minha família...', "Let's do it.", 'Vamos nessa.', 3)]),
 ]},
{
 'slug': 'dojima', 'nome': 'Ryotaro Dojima', 'arcana': 'O Hierofante', 'arcana_en': 'Hierophant', 'numero': 'V',
 'inicio': 'Começa automaticamente em 6 de maio, com a história.',
 'dias': 'À noite, nos dias em que o Dojima está em casa. Terminar as dungeons cedo deixa ele livre por mais dias.',
 'local': 'Na casa dos Dojima.',
 'recompensa': 'No rank 10 você recebe a Coffee Mug, que libera a fusão de Kohryu.',
 'alerta': 'Alguns ranks exigem Expressão: nível 2 para o rank 1 para 2, nível 3 para o rank 3 para 4 e nível 4 para o rank 4 para 5. Ele disputa as noites com o Social Link da Nanako.',
 'ranks': [
  ('1 → 2', [
    m('So… what have you been doing after school?', 'E aí… o que você tem feito depois da aula?', 'Working.', 'Trabalhando.', 3),
    m("But it's not as if we have much in common… except for the murders.", 'Mas não é como se a gente tivesse muito em comum… fora os assassinatos.', 'Tell me about yourself.', 'Me fala de você.', 3),
    m("You're more like a very young brother to me than a son.", 'Você está mais para um irmão bem mais novo do que para um filho.', "That's stretching it.", 'Aí já é exagero.', 3)]),
  ('2 → 3', [
    m("When is always, huh…?", "'Quando é sempre', né…?", QUALQUER),
    m("Plus… I'm not fit to be her family.", 'Além disso… eu não sirvo para ser a família dela.', "Fit or not, you're family.", 'Servindo ou não, você é a família dela.', 3)]),
  ('3 → 4', [
    m("All we've got is instant, though. How do you take it?", 'Só temos café solúvel. Como você toma?', 'With cream.', 'Com creme.', 3, obs='Qualquer uma das opções dá +3.'),
    m("Go watch TV with Nanako. I'll bring it to you when it's ready.", 'Vai ver TV com a Nanako. Eu levo quando estiver pronto.', "You don't have to do that.", 'Não precisa fazer isso.', 3)]),
  ('4 → 5', [
    m("Oh… sorry, I wasn't talking about you.", 'Ah… desculpa, eu não estava falando de você.', 'Can I help?', 'Posso ajudar?', 3),
    m("It's late. Go to sleep.", 'Está tarde. Vá dormir.', 'Are you okay?', 'Você está bem?', 3)]),
  ('5 → 6', [
    m("Let's stop there.", 'Vamos parar por aqui.', "Then let's go outside.", 'Então vamos lá para fora.', 3),
    m("I don't need a private life to do that. ...Nanako will understand.", 'Eu não preciso de vida pessoal para isso. ...A Nanako vai entender.', QUALQUER)]),
  ('6 → 7', [m('I can do that any time.', 'Isso eu posso fazer a qualquer hora.', 'This is more important, huh?', 'Isto é mais importante, né?', 2)]),
  ('7 → 8', [
    m('Sorry, but my hands are full here.', 'Desculpa, mas estou atolado aqui.', 'Want some coffee?', 'Quer um café?', 3),
    m('Do you understand why?', 'Você entende por quê?', "Because you're a coward.", 'Porque você é um covarde.', 3, obs='Exige Coragem nível 5. Sem ela, "Because of Nanako." (por causa da Nanako) dá +2.')]),
  ('8 → 9', [
    m('Er… Sorry about making you go along with this today.', 'Hã… desculpa te arrastar nisso hoje.', 'It was fun.', 'Foi divertido.', 3),
    m("That's why I used revenge as an excuse to spend time away from her...", 'Por isso usei a vingança como desculpa para ficar longe dela...', 'Was it hard?', 'Foi difícil?', 3)]),
  ('9 → 10', [
    m('This is your personal mug. Write your name on it later.', 'Esta é a sua caneca. Escreva seu nome nela depois.', 'Thank you.', 'Obrigado.', 3),
    m('Take care of Nanako.', 'Cuida da Nanako.', 'Leave it to me.', 'Pode deixar comigo.', 3)]),
 ]},
{
 'slug': 'adachi', 'nome': 'Tohru Adachi', 'arcana': 'Bufão', 'arcana_en': 'Jester', 'numero': '✦',
 'inicio': 'A partir de 13 de maio, fale com o Adachi na Junes.',
 'dias': 'Só em datas específicas. Maio: 13, 20, 23, 25, 27 e 30. Junho: 5, 10, 11, 15 (só à noite), 26 e 28. Julho: 2, 4, 5, 12, 14, 24 e 25. Agosto: 23 e 25. Setembro: 1, 19, 20, 21, 23, 24, 27 e 30. Outubro: 6, 12, 21, 24 e 26. Novembro: 1.',
 'local': 'De dia: entrada da Junes. À noite: perto do posto de gasolina, no fim da área comercial sul.',
 'recompensa': 'A recompensa do rank 10 está ligada a um momento importante da história e fica de fora desta página para não dar spoiler.',
 'alerta': 'Prazo: chegue ao rank 6 até 1º de novembro. Depois disso, os ranks seguintes avançam sozinhos com a história.',
 'ranks': [
  ('1 → 2', [
    m('I live alone, so taking care of dinner can be pretty tedious.', 'Eu moro sozinho, então cuidar do jantar é bem chato.', QUALQUER),
    m("Adachi doesn't seem to lead a nutritionally balanced life...", 'O Adachi não parece ter uma alimentação muito equilibrada...', QUALQUER),
    m("And she'll talk your ear off if you let her… it's so annoying.", 'E ela fala sem parar se você deixar… é tão irritante.', 'That does sound annoying.', 'Parece mesmo irritante.', 3)]),
  ('2 → 3', [
    m('Oh, uh, sorry for using you like that. You were a big help.', 'Ah, hã, desculpa te usar daquele jeito. Você ajudou muito.', "Why don't you come over for real?", 'Por que você não vem jantar de verdade?', 2),
    m("But Dojima-san's still at work, right? Does that mean it'll be just us? Isn't that weird?", 'Mas o Dojima ainda está no trabalho, né? Então vai ser só a gente? Não é estranho?', "I'm a good cook.", 'Eu cozinho bem.', 3),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('3 → 4', [
    m('I bet Dojima-san tells you all the time what a great help you are!', 'Aposto que o Dojima vive dizendo que você ajuda muito!', 'Nope.', 'Não.', 2),
    m("Wow! You're the best, Adachi-san!", 'Uau! Você é o melhor, Adachi!', 'That was a surprise.', 'Que surpresa.', 3)]),
  ('4 → 5', [
    m("Don't worry about that. We have to be efficient here.", 'Não se preocupe com isso. A gente tem que ser eficiente.', "You're right.", 'Você tem razão.', 3),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('5 → 6', [
    m("I like being alone. It's easy, and it lets me do whatever I want.", 'Eu gosto de ficar sozinho. É fácil, e eu faço o que quiser.', "That's true.", 'É verdade.', 3),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('6 → 10', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Os ranks 7 a 10 avançam sozinhos com a história. Não há escolhas que valem pontos.')]),
 ]},
{
 'slug': 'sayoko', 'nome': 'Sayoko Uehara', 'arcana': 'O Diabo', 'arcana_en': 'Devil', 'numero': 'XV',
 'inicio': 'A partir de 25 de maio, pegue no mural de vagas o trabalho de limpeza no hospital e vá a ele duas vezes.',
 'dias': 'Quarta, quinta e sexta.',
 'local': 'No trabalho de limpeza do hospital (à noite).',
 'recompensa': 'No rank 10 você recebe o Hospital ID, que libera a fusão de Beelzebub.',
 'alerta': 'O rank 3 para 4 deste Social Link é o que libera o Social Link da Hisano (A Morte). Os ranks 5 para 6, 7 para 8 e 8 para 9 não têm respostas que valem pontos.',
 'ranks': [
  ('1 → 2', [m('Would you like to study with me?...', 'Quer estudar comigo?...', 'What do you mean?', 'Como assim?', 2)]),
  ('2 → 3', [
    m('...so why are you working at a job like this?', '...então por que você trabalha num lugar desses?', 'For the money.', 'Pelo dinheiro.', 3),
    m('Speaking of which… say, do you have a girlfriend?', 'Falando nisso… ei, você tem namorada?', 'I do.', 'Tenho.', 2),
    m("...do you see what I'm getting at?", '...entende onde eu quero chegar?', 'Stop it!', 'Para com isso!', 3)]),
  ('3 → 4', [
    m("...don't ask what happened here.", '...não pergunte o que aconteceu aqui.', "I'd rather not know.", 'Prefiro não saber.', 2),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('4 → 5', [
    m('That was the first time anyone ever called me...', 'Foi a primeira vez que alguém me chamou de...', "It's like a soap opera.", 'Parece novela.', 2),
    m('The other nurses were just watching...', 'As outras enfermeiras só ficaram olhando...', QUALQUER),
    m('What am I living for…?', 'Para que eu estou vivendo…?', 'Comfort her.', 'Consolar ela.', 3, obs='Exige Compreensão nível 5. Sem ela, "Cheer her up." (animar ela) dá +2.')]),
  ('5 → 6', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve neste rank.')]),
  ('6 → 7', [m('Sayoko looks a bit pale...', 'A Sayoko parece um pouco pálida...', 'Hang in there.', 'Aguenta firme.', 3)]),
  ('7 → 8', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Não há escolhas neste rank.')]),
  ('8 → 9', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve neste rank.')]),
  ('9 → 10', [m('I wanted to say goodbye.', 'Eu queria me despedir.', QUALQUER)]),
 ]},
{
 'slug': 'hisano', 'nome': 'Hisano Kuroda', 'arcana': 'A Morte', 'arcana_en': 'Death', 'numero': 'XIII',
 'inicio': 'Leve o Social Link da Sayoko (O Diabo) até o rank 4. Depois, encontre a Hisano na margem do rio Samegawa num domingo ou feriado e fale com ela.',
 'dias': 'Só domingos e feriados. Não aparece em dias de chuva.',
 'local': 'Margem do rio Samegawa.',
 'recompensa': 'No rank 10 você recebe a Old Fountain Pen, que libera a fusão de Mahakala.',
 'ranks': [
  ('1 → 6', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha muda os pontos. Responda como quiser.')]),
  ('6 → 7', [m('All choices', 'Todas as escolhas', QUALQUER, obs="Ao chegar ao rank 6, vá à loja de armas Daidara, na área comercial, e fale com o homem no balcão para receber o item Husband's Letter. Depois volte à Hisano para subir de rank.")]),
  ('7 → 10', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Nenhuma escolha muda os pontos. Responda como quiser.')]),
 ]},
{
 'slug': 'eri', 'nome': 'Eri Minami', 'arcana': 'A Temperança', 'arcana_en': 'Temperance', 'numero': 'XIV',
 'inicio': 'A partir de 2 de maio, pegue o trabalho de assistente na creche e vá a ele duas vezes. Depois, encontre a Eri no ponto de ônibus da área comercial sul.',
 'dias': 'Segunda, sexta e sábado.',
 'local': 'Ponto de ônibus da área comercial sul.',
 'recompensa': 'No rank 10 você recebe o Clover Bookmark, que libera a fusão de Vishnu.',
 'ranks': [
  ('1 → 2', [
    m('Do you like children?', 'Você gosta de crianças?', 'I hate kids.', 'Eu odeio crianças.', 3),
    m("I don't hate him, but...", 'Eu não odeio ele, mas...', QUALQUER)]),
  ('2 → 3', [
    m('I guess he wants to see his father.', 'Acho que ele quer ver o pai.', 'Probably.', 'Provavelmente.', 2),
    m("He's so inconsiderate...", 'Ele é tão sem consideração...', QUALQUER)]),
  ('3 → 4', [
    m("Doesn't that make you feel better? Isn't that a wonderful idea?", 'Isso não te faz sentir melhor? Não é uma ideia maravilhosa?', "You're right…", 'Você tem razão…', 3),
    m('Honestly, though… I just want to go back to the city.', 'Sinceramente… eu só quero voltar para a cidade.', 'Just let it go.', 'Deixa isso para lá.', 2),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('4 → 5', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve neste rank.')]),
  ('5 → 6', [
    m("I don't know what a child wants…", 'Eu não sei o que uma criança quer…', 'Featherman R.', 'Featherman R.', 3),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('6 → 7', [
    m("I wonder if he's afraid of me.", 'Será que ele tem medo de mim.', "You're both afraid.", 'Os dois têm medo.', 3),
    m("He must hate the fact that I'm here.", 'Ele deve odiar que eu esteja aqui.', "That's not true.", 'Não é verdade.', 3),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('7 → 8', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve neste rank.')]),
  ('8 → 9', [
    m("I'm sorry about the other day. Were you hurt?", 'Desculpa pelo outro dia. Você se machucou?', "I'm fine.", 'Estou bem.', 3),
    m("He's actually a sweet boy...", 'Na verdade, ele é um menino doce...', 'Yeah, he is.', 'É, ele é.', 3),
    m('...what took me so long, huh?', '...por que eu demorei tanto, né?', "It's never too late.", 'Nunca é tarde demais.', 3)]),
  ('9 → 10', [m("So, today's the last day he'll be here. When Yuuta's done with school, we'll spend time together at the house.", 'Então, hoje é o último dia dele aqui. Quando o Yuuta sair da escola, vamos passar um tempo juntos em casa.', "It's for the best.", 'É melhor assim.', 3)]),
 ]},
{
 'slug': 'shu', 'nome': 'Shu Nakajima', 'arcana': 'A Torre', 'arcana_en': 'Tower', 'numero': 'XVI',
 'inicio': 'A partir de 25 de maio, pegue o trabalho de professor particular (exige Compreensão nível 5).',
 'dias': 'Terça, quinta e sábado. Não aparece em dias de chuva.',
 'local': 'No trabalho de professor particular, na casa do Shu.',
 'recompensa': 'No rank 10 você recebe o Test Results, que libera a fusão de Shiva.',
 'ranks': [
  ('1 → 2', [
    m("...if I get into a good college… am I really 'set'?", "...se eu entrar numa boa faculdade… eu fico mesmo 'garantido'?", QUALQUER),
    m('...do you know what that means?', '...você sabe o que isso significa?', 'Sure I do.', 'Claro que sei.', 2),
    m('Huh… time\'s already up…', 'Hã… o tempo já acabou…', "I'll stay and help you.", 'Eu fico e te ajudo.', 2, obs='Exige Diligência nível 5.')]),
  ('2 → 3', [
    m('What do you think of your school?', 'O que você acha da sua escola?', "It's boring.", 'É chata.', 3),
    m('…...', '…...', 'Well, it is the countryside.', 'Bom, é o interior.', 3)]),
  ('3 → 4', [
    m("They don't get what it means to learn at all.", 'Eles não entendem nada do que é aprender.', "That's just how it is.", 'É assim mesmo.', 2),
    m('That place...', 'Aquele lugar...', "You're not the only one.", 'Você não é o único.', 2)]),
  ('4 → 5', [
    m('Is there any bullying at your school?', 'Tem bullying na sua escola?', "No, there isn't.", 'Não, não tem.', 2),
    m("Maybe that's not the same thing as bullying.", 'Talvez isso não seja a mesma coisa que bullying.', 'Put some effort into it.', 'Se esforce um pouco.', 3),
    m("It seems that I've been talking to you about things that aren't relevant...", 'Parece que eu fiquei falando de coisas que não têm nada a ver...', "I don't mind.", 'Não me importo.', 2)]),
  ('5 → 6', [
    m("Um… you only come here because you're being paid to, right?", 'Hum… você só vem aqui porque é pago, né?', "That's not it.", 'Não é isso.', 3),
    m('Other choices', 'Demais escolhas', QUALQUER, obs='As outras falas deste rank aceitam qualquer resposta.')]),
  ('6 → 7', [
    m('I wish I was a genius.', 'Queria ser um gênio.', QUALQUER),
    m("Let's change the subject to something else. What's up?", 'Vamos mudar de assunto. E aí, novidades?', 'What I like in a girl is…', 'O que eu gosto numa garota é…', 3)]),
  ('7 → 8', [
    m('Is it possible for anyone to be all those things? Do you know anyone like that?', 'Será que alguém consegue ser tudo isso? Você conhece alguém assim?', 'This guy.', 'Este cara aqui.', 3),
    m('..Every time I have that dream, the person gets one car closer to me.', '...Toda vez que tenho esse sonho, a pessoa fica um vagão mais perto de mim.', QUALQUER),
    m('Shu suddenly looks tormented.', 'O Shu parece atormentado de repente.', 'Cheer him up.', 'Animar ele.', 3)]),
  ('8 → 9', [m('All choices', 'Todas as escolhas', QUALQUER, obs='Qualquer resposta serve neste rank. Há uma cena extra na casa do Shu que não sobe o rank na hora.')]),
  ('9 → 10', [m("Thank you for recognizing… 'me'…", "Obrigado por reconhecer… o 'eu'…", 'I am proud of you.', 'Tenho orgulho de você.', 3)]),
 ]},
]
