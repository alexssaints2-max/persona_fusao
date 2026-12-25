"""Perguntas de aula e provas do Persona 4 Golden.
Cada item: (data, pergunta em português, resposta como aparece no jogo, tradução ou None).
Provas: dict com titulo, datas, resultado, conhecimento e perguntas (data, nº, pergunta, resposta, tradução)."""

def a(data, pergunta, resposta, traducao=None):
    return dict(tipo='aula', data=data, pergunta=pergunta, resposta=resposta, traducao=traducao)

def prova(titulo, datas, resultado, ultimo, conhecimento, perguntas):
    return dict(tipo='prova', titulo=titulo, datas=datas, resultado=resultado, ultimo=ultimo,
                conhecimento=conhecimento, perguntas=perguntas)

MESES = [
    ('abril', 'Abril', [
        a('14/4', 'Como se chama o ano antes do ano 1 d.C.?', '1 BC', '1 a.C.'),
        a('18/4', 'A palavra "alphabet" vem de "alpha" e de qual outra palavra?', 'Beta'),
        a('20/4', 'Um colega pede ajuda com a resposta.', 'Three', 'Três'),
        a('23/4', 'Qual foi a primeira bolha econômica da história?', 'Tulip mania', 'A mania das tulipas'),
        a('25/4', 'Como se chama o crescimento do músculo depois da dor do exercício?', 'Overcompensation', 'Supercompensação'),
        a('26/4', 'Qual destas propriedades dos números inteiros não existe?', 'Marriage numbers', 'Números do casamento'),
        a('30/4', 'Qual é o maior cânion do sistema solar?', 'Valles Marineris'),
    ]),
    ('maio', 'Maio', [
        a('7/5', 'Como Soseki Natsume traduziu "I love you" para o japonês?', "The moon is beautiful, isn't it?", 'A lua está linda, não é?'),
        prova('Provas do meio do semestre', '9 a 12 de maio', '19 de maio', '12/5', 'nível 4', [
            ('9/5', 1, 'Como se chama o crescimento do músculo depois do exercício?', 'Overcompensation', 'Supercompensação'),
            ('9/5', 2, 'Como se chama o ano antes do ano 1 d.C.?', '1 B.C.', '1 a.C.'),
            ('10/5', 1, 'Qual destes tipos de número não existe?', 'Marriage numbers', 'Números do casamento'),
            ('10/5', 2, 'Quem traduziu "I love you" como "a lua está linda"?', 'Soseki Natsume'),
            ('11/5', 1, 'De quem é a frase citada sobre as leis e a liberdade?', 'Pythagoras', 'Pitágoras'),
            ('11/5', 2, 'Qual é a montanha mais alta do sistema solar?', 'Olympus Mons'),
        ]),
        a('26/5', 'Como foi derrubada a teoria de que as pirâmides foram construídas por escravos?', 'Attendance logs', 'Os registros de presença dos trabalhadores'),
    ]),
    ('junho', 'Junho', [
        a('8/6', 'Qual esporte se chama "heikin-dai" em japonês?', 'Balance beam', 'Trave (ginástica)'),
        a('13/6', 'Que tipo de exercício é uma corrida de velocidade, que acumula ácido lático?', 'Anaerobics', 'Exercício anaeróbico'),
        a('15/6', 'O que significa "morale"?', 'Cheerfulness of a group', 'O ânimo de um grupo'),
        a('20/6', 'Em que período o Japão começou a pagar bônus salarial?', 'Meiji', 'Era Meiji'),
        a('27/6', 'O que significa "identity"?', 'Individuality', 'Individualidade'),
        a('30/6', 'Qual destes é o nome de um rio de verdade?', 'Pis Pis River', 'Rio Pis Pis'),
    ]),
    ('julho', 'Julho', [
        a('4/7', 'De quem é a frase "o homem é um caniço pensante"?', 'Pascal'),
        a('7/7', 'O começo do livro "Gakumon no Susume" faz referência a quê?', 'The U.S. Declaration of Independence', 'A Declaração de Independência dos EUA'),
        a('13/7', 'Qual é o nome médico do "congelamento do cérebro", a dor de cabeça por tomar algo gelado?', 'Sphenopalatine ganglioneuralgia', 'Ganglioneuralgia esfenopalatina'),
        a('14/7', 'Qual monge do período Heian escreveu um kanji errado?', 'Kuukai'),
        a('15/7', 'Qual linha um tufão nunca atravessa?', 'The equator', 'A linha do Equador'),
        a('16/7', 'O que diferencia o rei de copas dos outros reis do baralho?', 'He has no mustache', 'Ele não tem bigode'),
        prova('Provas finais do 1º semestre', '19 a 23 de julho', '25 de julho', '23/7', 'nível 4', [
            ('19/7', 1, 'O que significa "morale"?', 'Cheerfulness in a group', 'O ânimo de um grupo'),
            ('19/7', 2, 'Qual esporte se chama "heikin-dai" em japonês?', 'Balance beam', 'Trave (ginástica)'),
            ('20/7', 1, 'Qual kanji o monge Kobo (Kuukai) escreveu errado?', 'A primeira opção', None),
            ('20/7', 2, 'Em que período o Japão começou a pagar bônus salarial?', 'Meiji', 'Era Meiji'),
            ('21/7', 1, 'Qual rei do baralho não tem bigode?', 'King of hearts', 'Rei de copas'),
            ('21/7', 2, 'De quem é a frase "o homem é um caniço pensante"?', 'Pascal'),
            ('22/7', 1, 'Qual destes é o nome de um rio de verdade?', 'Pis Pis River', 'Rio Pis Pis'),
            ('22/7', 2, 'O começo do livro "Gakumon no Susume" faz referência a quê?', 'The U.S. Declaration of Independence', 'A Declaração de Independência dos EUA'),
        ]),
    ]),
    ('setembro', 'Setembro', [
        a('1/9', '"Venison" é a carne de qual animal?', 'All of the above', 'Todas as anteriores'),
        a('5/9', 'Qual destas palavras é um kigo (palavra de estação do haicai) de outono?', 'Brisk', 'Fresco, revigorante'),
        a('17/9', 'Quanto durou a guerra mais curta da história?', '40 minutes', '40 minutos'),
        a('20/9', 'Como se chama uma pessoa entre 90 e 100 anos?', 'A nonagenarian', 'Um nonagenário'),
        a('28/9', 'Qual parte do corpo tem uma "maçã"?', 'Throat', 'A garganta (o pomo de adão)'),
    ]),
    ('outubro', 'Outubro', [
        a('4/10', 'Qual destes esportes também usa uma "âncora"?', 'Tug-of-war', 'Cabo de guerra'),
        a('5/10', 'Onde o Japão aparece nos mapas de outros países?', 'The right edge', 'Na borda direita'),
        a('8/10', 'Qual ave tem um nome que, em inglês, também quer dizer covarde?', 'Chicken', 'Galinha'),
        a('11/10', 'O que Napoleão mandou inventar?', 'Glass jars', 'Potes de vidro, para conservar comida'),
        a('12/10', 'Qual legume foi usado na primeira lanterna de Halloween?', 'Turnips', 'Nabos'),
        a('13/10', 'De qual peixe o colega está falando?', 'Ojisan'),
        prova('Provas do meio do 2º semestre', '14 a 20 de outubro (o dia 16 é domingo)', '24 de outubro', '20/10', 'nível 4', [
            ('14/10', 1, 'Em qual parte do corpo fica o "pomo de adão"?', 'Throat', 'A garganta'),
            ('14/10', 2, 'Onde o Japão aparece nos mapas de outros países?', 'The right edge', 'Na borda direita'),
            ('15/10', 1, 'Quanto durou a guerra mais curta da história?', '40 minutes', '40 minutos'),
            ('15/10', 2, '"Venison" é a carne de qual animal?', 'All of the above', 'Todas as anteriores'),
            ('17/10', 1, 'Qual é o nome japonês do panda?', 'Black and white bears', 'Urso preto e branco'),
            ('17/10', 2, 'Qual ave "enfia a cabeça na areia" na expressão sobre covardia?', 'Ostrich', 'Avestruz'),
            ('18/10', 1, 'Qual livro de matemática japonesa (wasan) é do período Edo?', 'Math Girl'),
            ('18/10', 2, 'O que Napoleão mandou inventar?', 'Glass jars', 'Potes de vidro'),
            ('19/10', 1, '"Brisk" é kigo de qual estação?', 'Fall', 'Outono'),
            ('19/10', 2, 'O que é o "sangue de dragão" (Dragon\'s Blood)?', 'Plant resin', 'Resina de planta'),
        ]),
    ]),
    ('novembro', 'Novembro', [
        a('1/11', 'Na patinação artística (figure skating), a que se refere a palavra "figure"?', 'Geometric shapes', 'Figuras geométricas'),
        a('4/11', 'Que tipo de ave é o kanko-dori?', 'A cuckoo', 'Um cuco'),
        a('7/11', 'A qual país pertence o Polo Sul?', 'No country', 'A nenhum país'),
        a('11/11', 'De qual deserto vem a planta Welwitschia?', 'Namib', 'Namibe'),
        a('17/11', 'De onde vem a palavra "bridal"?', 'Bride ale', '"Cerveja da noiva"'),
        a('22/11', 'O que é um atlas?', 'A book of maps', 'Um livro de mapas'),
        a('24/11', 'Como se chama a sequência 0, 1, 1, 2, 3, 5, 8, 13...?', 'Fibonacci sequence', 'Sequência de Fibonacci'),
        a('25/11', 'Quem está enterrado na maior pirâmide do Egito?', 'Khufu', 'Quéops'),
        a('26/11', 'Qual destas comidas é um bolinho de arroz?', 'Mochi'),
        prova('Provas finais do 2º semestre', '28 de novembro a 3 de dezembro', '8 de dezembro', '3/12', 'no máximo (nível 5)', [
            ('28/11', 1, 'De qual cozinha vem a comida francesa?', 'Italian food', 'Comida italiana'),
            ('28/11', 2, 'Na patinação artística, a que se refere a palavra "figure"?', 'Geometric shapes', 'Figuras geométricas'),
            ('29/11', 1, 'Quem está enterrado na maior pirâmide do Egito?', 'Khufu', 'Quéops'),
            ('29/11', 2, 'Como se chama um livro de mapas?', 'Atlas'),
            ('30/11', 1, 'Qual palavra vem de "bride ale"?', 'Bridal'),
            ('30/11', 2, 'Que tipo de ave é o kanko-dori?', 'A cuckoo', 'Um cuco'),
            ('1/12', 1, 'A qual país pertence o Polo Sul?', 'No country', 'A nenhum país'),
            ('1/12', 2, 'Como se chama a sequência 0, 1, 1, 2, 3, 5, 8, 13...?', 'The Fibonacci sequence', 'A sequência de Fibonacci'),
            ('2/12', 1, 'Em qual deserto fica a planta Welwitschia?', 'Namib', 'Namibe'),
            ('2/12', 2, 'Qual destas comidas é um bolinho de arroz?', 'Mochi'),
        ]),
    ]),
    ('dezembro', 'Dezembro', [
        a('9/12', 'De que cor é o pelo do urso-polar?', 'Transparent', 'Transparente'),
        a('10/12', 'O que define se o cabelo é cacheado ou liso?', 'The cross-section', 'O formato do fio visto em corte'),
        a('17/12', 'O que quer dizer o ditado sobre compaixão?', 'Compassion makes you look better', 'Ser compassivo melhora a sua imagem'),
        a('21/12', 'Qual era o número da famosa Cleópatra?', 'VII', 'Cleópatra VII'),
    ]),
    ('janeiro', 'Janeiro', [
        a('10/1', 'O que vai em cima do kagami mochi?', 'An orange', 'Uma laranja'),
        a('14/1', 'O que significa o nome da bebida "toso"?', 'Bury the demons', 'Enterrar os demônios'),
        a('19/1', 'Qual animal substitui o coelho no zodíaco da Tailândia e do Vietnã?', 'Cat', 'Gato'),
        a('25/1', 'De que cor a neve pode ficar na Europa na primavera?', 'Red', 'Vermelha'),
        a('30/1', 'Qual unidade vem depois do terabyte?', 'Petabyte'),
    ]),
    ('fevereiro', 'Fevereiro', [
        a('1/2', 'Qual era a cor original das pirâmides?', 'White', 'Branca'),
        prova('Provas de fim de ano', '6 a 10 de fevereiro', '14 de fevereiro', '10/2', 'no máximo (nível 5)', [
            ('6/2', 1, 'A palavra "alphabet" vem de "alpha" e de qual outra palavra?', 'Beta'),
            ('6/2', 2, 'Como foi derrubada a teoria de que as pirâmides foram construídas por escravos?', 'Attendance logs', 'Os registros de presença'),
            ('7/2', 1, 'Qual bebida tem um nome que significa "enterrar os demônios"?', 'Toso'),
            ('7/2', 2, 'Qual é o nome médico do "congelamento do cérebro"?', 'Sphenopalatine ganglioneuralgia', 'Ganglioneuralgia esfenopalatina'),
            ('8/2', 1, 'No zodíaco japonês, qual animal ocupa o lugar do gato?', 'Rabbit', 'Coelho'),
            ('8/2', 2, 'Qual legume foi usado na primeira lanterna de Halloween?', 'Turnips', 'Nabos'),
            ('9/2', 1, 'Qual era a cor original das pirâmides?', 'White', 'Branca'),
            ('9/2', 2, 'O que se mistura à neve na Europa e a deixa vermelha?', 'The Sahara Desert sand', 'A areia do deserto do Saara'),
        ]),
    ]),
]
