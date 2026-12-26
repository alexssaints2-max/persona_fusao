"""Perguntas de aula e provas do Persona 3 Reload (mesmo formato de p4g_aulas.py).
Conferidas no RPG Site e no Destructoid."""
from p4g_aulas import a, prova

MESES = [
    ('abril', 'Abril', [
        a('8/4', 'Qual expressão simboliza o verão?', 'Vivid carp streamers', 'Bandeirolas de carpa coloridas'),
        a('18/4', 'Como se chamam hoje os lugares onde se jogava o lixo no período Jomon?', 'Middens', 'Sambaquis (montes de conchas e restos)'),
        a('27/4', 'Qual destas não é uma espiral algébrica?', 'A', 'A primeira (A)'),
    ]),
    ('maio', 'Maio', [
        a('6/5', 'Qual peça ajuda a gerar a energia do trem?', 'A pantograph', 'O pantógrafo'),
        a('13/5', 'Qual instrumento foi usado no experimento?', 'The pendulum', 'O pêndulo'),
        a('15/5', 'Qual é o nome popular da "doença de maio"?', 'May Blues', 'Melancolia de maio'),
        prova('Provas do meio do semestre', '19 a 22 de maio', None, None, None, [
            ('19/5', 1, 'Qual é a outra expressão comum para a "doença de maio"?', 'May Blues', 'Melancolia de maio'),
            ('20/5', 1, 'Qual instrumento Foucault usou para mostrar a rotação da Terra?', 'A pendulum', 'Um pêndulo'),
            ('21/5', 1, 'O que o pantógrafo gera?', 'Electricity', 'Eletricidade'),
            ('22/5', 1, 'Em que período os sambaquis (middens) eram mais comuns?', 'Jomon', 'No período Jomon'),
        ]),
    ]),
    ('junho', 'Junho', [
        a('15/6', 'Qual expressão significa "ver as coisas como elas realmente são"?', 'Keen eye', 'Olhar aguçado'),
        a('17/6', 'Qual prática religiosa antiga deu origem à magia?', 'Shamanism', 'O xamanismo'),
        a('22/6', 'Qual é o outro nome desta curva?', 'Witch of Agnesi', 'Bruxa de Agnesi'),
        a('25/6', 'Como se chama o efeito das bolhas da banheira de hidromassagem que fazem o corpo vibrar?', 'The flutter effect', 'O efeito de vibração'),
        a('29/6', 'Qual forma de magia natural é usada para achar fontes de água?', 'Dowsing', 'A radiestesia (varinha de rabdomante)'),
    ]),
    ('julho', 'Julho', [
        a('3/7', 'Um colega pede ajuda: de que tipo de história o professor está falando?', 'About romance', 'Sobre romance'),
        a('8/7', 'Onde está o erro de vírgula (comma splice) na frase?', "Between 'time' and 'it's'", 'Entre "time" e "it\'s"'),
        a('9/7', 'Qual era um problema sério para os agricultores?', 'Social disparity', 'A desigualdade social'),
        a('10/7', 'Como se chama o estudo esotérico dos textos judaicos?', 'Kabbalah', 'Cabala'),
        a('11/7', 'Qual item todo samurai precisa ter?', 'The katana', 'A katana'),
        prova('Provas finais do semestre', '14 a 17 de julho', None, None, None, [
            ('14/7', 1, 'Qual forma de magia natural é usada para achar água?', 'Dowsing', 'A radiestesia'),
            ('15/7', 1, 'De onde veio a primeira parte do nome "Bruxa de Agnesi"?', 'An error in translation', 'De um erro de tradução'),
            ('16/7', 1, 'Quem criou o protótipo da katana?', 'Taira no Masakado'),
            ('17/7', 1, 'Que tipo de erro tem esta frase?', 'Comma splice', 'Junção de frases com vírgula'),
        ]),
    ]),
    ('setembro', 'Setembro', [
        a('1/9', 'Qual propriedade elétrica tem a ver com a supercondutividade?', 'Resistance', 'A resistência'),
        a('10/9', 'O que significa "spill the beans"?', 'To reveal a secret', 'Revelar um segredo'),
        a('11/9', 'Qual livro fez a magia avançar no Renascimento?', 'The Hermetica', 'O Corpus Hermeticum'),
        a('14/9', 'A quem se refere a expressão "better half" (cara-metade)?', 'Their soulmate', 'À alma gêmea'),
        a('26/9', 'Qual é o nome dos quatro números sagrados juntos?', 'The Tetractys', 'A Tetraktys'),
    ]),
    ('outubro', 'Outubro', [
        a('7/10', 'Qual hormônio está ligado à sensação de conquista?', 'Dopamine', 'Dopamina'),
        a('10/10', 'Quem fundou a Teosofia?', 'Helena Blavatsky'),
        prova('Provas do meio do semestre', '13 a 16 de outubro', None, None, None, [
            ('13/10', 1, 'Qual é um sintoma do excesso de dopamina?', 'Addiction', 'O vício'),
            ('14/10', 1, 'Quem foi o primeiro numerólogo?', 'Pythagoras', 'Pitágoras'),
            ('15/10', 1, 'O que acontece quando a resistência chega a zero?', 'Superconductivity', 'A supercondutividade'),
            ('16/10', 1, 'O que significa "to spill the beans"?', 'To reveal a secret', 'Revelar um segredo'),
        ]),
        a('19/10', 'Onde surgiu o número zero?', 'India', 'Na Índia'),
        a('22/10', 'Qual deusa romana deu nome ao mês de abril?', 'Venus', 'Vênus'),
        a('26/10', 'Qual região chama outubro de "o mês com deuses"?', 'Izumo'),
        a('30/10', 'Qual enzima deixa a batata-doce assada mais doce?', 'Beta-amylase', 'Beta-amilase'),
    ]),
    ('novembro', 'Novembro', [
        a('7/11', 'Qual texto mágico antigo da Índia o professor citou?', 'The Upanishads', 'Os Upanishads'),
        a('12/11', 'O que descreve o verso curto do poema?', 'Her favorite time in winter', 'O momento favorito dela no inverno'),
        a('30/11', 'Com o que Genji a compara?', 'The cherry blossom', 'Com a flor de cerejeira'),
    ]),
    ('dezembro', 'Dezembro', [
        a('7/12', 'Como se chama a camada da estratosfera formada por moléculas de três oxigênios?', 'The ozone layer', 'A camada de ozônio'),
        a('9/12', 'Qual feitiçaria Himiko usava?', 'Kido'),
        a('11/12', 'O que ela disse?', 'Lives', 'Vidas'),
        prova('Provas finais do semestre', '14 a 18 de dezembro', None, None, None, [
            ('14/12', 1, 'Qual destas coisas surgiu na Índia?', 'The number zero', 'O número zero'),
            ('15/12', 1, 'Qual dissacarídeo a beta-amilase produz a partir do amido?', 'Maltose', 'Maltose'),
            ('16/12', 1, 'Qual deusa romana deu nome ao mês de abril?', 'Venus', 'Vênus'),
            ('17/12', 1, 'Quem Genji compara às flores de cerejeira?', 'Murasaki-no-Ue'),
            ('18/12', 1, 'Qual palavra não está no plural correto?', 'Geeses', '"Geeses" (o certo é "geese")'),
        ]),
        a('22/12', 'Como se chama a alegria que vem depois de quase morrer?', 'Euphoria', 'Euforia'),
    ]),
    ('janeiro', 'Janeiro', [
        a('8/1', 'Para onde vai o "certo lugar" do poema de ano-novo?', 'The underworld', 'O mundo dos mortos'),
        a('18/1', 'Além de Medeia, qual é a outra feiticeira grega?', 'Circe'),
    ]),
]
