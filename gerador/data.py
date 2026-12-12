# Conteúdo do guia da Bulgária, fiel ao roteiro enviado pela Luciane
# (Roteiro_Bulgaria_Revisado_sem_Pliska.docx). Cada item: t = horário, n = nome,
# p = parágrafos, m = busca no Google Maps, l = [(rótulo, url)], k = "move" para deslocamentos.

from urllib.parse import quote_plus

def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)

def route(points, mode):
    o, d, w = points[0], points[-1], points[1:-1]
    u = ("https://www.google.com/maps/dir/?api=1&origin=" + quote_plus(o)
         + "&destination=" + quote_plus(d))
    if w:
        u += "&waypoints=" + quote_plus("|".join(w))
    return u + "&travelmode=" + mode

TITLE = "Bulgária"
SUBTITLE = "Roteiro histórico e arqueológico"
DATES = "4 a 11 de janeiro de 2027"
GROUP = "Sofia → Rila → Plovdiv → Stara Zagora → Kazanlak → Varna → Nessebar"

INTRO = [
    "4 a 11 de janeiro de 2027. Sofia → Rila → Plovdiv → Stara Zagora → Kazanlak → Varna → Nessebar.",
    "Tempos de viagem são referências em condições normais, não previsão de trânsito ou neve. Em condições adversas, proteger as visitas cobertas prioritárias e reduzir as paradas externas.",
]

DAYS = [
 dict(id="dia1", n=1, wd="Segunda", date="4/1", place="Sofia",
  title="Chegada, Boyana, Museu Nacional de História e Vitosha",
  route=route(["Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia", "Boyana Church, Sofia", "National Historical Museum, Sofia",
               "Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia"], "driving"),
  intro=["Segunda-feira: os museus do centro fecham. O dia fica com a Igreja de Boyana e o Museu Nacional de História, de carro, com bastante tempo para o museu, e o Boulevard Vitosha, com compras e jantar, na volta. Pôr do sol por volta das 17h.",
         "Gastos do dia por adulto: Boyana 10 euros + Museu Nacional de História 9 euros = 19 euros, além de lanche e jantar."],
  walk="Jantar no Vitosha e pernoite em Sofia.",
  items=[
   dict(t="Leitura antes da viagem", n="A Bulgária em resumo: da Trácia ao euro", p=[
    "Trácios (até o século I): antes de gregos e romanos, a região era dos trácios, povo indo-europeu dividido em muitas tribos, sem escrita própria, famoso pelos cavalos, pelo vinho e pela ourivesaria. Seus reis eram enterrados em túmulos sob montes de terra, com tesouros de ouro e prata; por isso a Bulgária tem tantos tesouros trácios. Orfeu, o músico da mitologia grega, era considerado trácio, e Espártaco, o gladiador que liderou a revolta contra Roma, também.",
    "Gregos e romanos (séculos VII a.C. a VI d.C.): os gregos fundaram colônias no litoral do Mar Negro, como Odessos (Varna) e Messembria (Nessebar). No século I, Roma conquistou a região e criou as províncias da Mésia e da Trácia, com cidades como Sérdica (Sofia), Filipópolis (Plovdiv) e Augusta Traiana (Stara Zagora). Com a divisão do Império, a região ficou com o Império Romano do Oriente, o Bizantino, e se cristianizou cedo.",
    "Primeiro Império Búlgaro (681–1018): os protobúlgaros, um povo de cavaleiros vindo das estepes, chegaram ao Danúbio sob o cã Asparuh e, junto com os eslavos que já viviam ali, fundaram o Estado búlgaro em 681, reconhecido por Bizâncio. Em 864 o cã Bóris I adotou o cristianismo ortodoxo. Os discípulos de Cirilo e Metódio criaram na Bulgária o alfabeto cirílico, que depois se espalhou pela Rússia, Sérvia e outros povos eslavos. No reinado de Simeão, o Grande (893–927), a Bulgária foi uma das maiores potências da Europa. Em 1018 foi conquistada por Bizâncio.",
    "Segundo Império Búlgaro (1185–1396): os irmãos Asen e Pedro se revoltaram contra Bizâncio e refundaram o reino, com capital em Tarnovo. Foi uma época de igrejas e mosteiros pintados, como Boyana (1259). O império terminou com a conquista otomana.",
    "Domínio otomano (1396–1878): por quase cinco séculos a Bulgária fez parte do Império Otomano. Surgiram mesquitas, banhos e bazares, e parte da população se converteu ao islã. A Igreja Ortodoxa e os mosteiros, como o de Rila, guardaram a língua e a cultura búlgaras. No século XIX veio o Renascimento Nacional, com escolas, igrejas e a luta por uma Igreja búlgara independente, e depois o Levante de Abril de 1876, reprimido com massacres que comoveram a Europa.",
    "Libertação e reino (1878–1946): a guerra russo-turca de 1877–1878 libertou a Bulgária; o 3 de março, data do Tratado de San Stefano, é o feriado nacional. Sofia virou capital em 1879. A Bulgária se unificou em 1885, declarou-se reino independente em 1908 e perdeu territórios nas Guerras Balcânicas e na Primeira Guerra. Na Segunda Guerra, aliou-se ao Eixo, mas a população e parte dos políticos e da Igreja impediram em 1943 a deportação dos cerca de 48 mil judeus da Bulgária propriamente dita.",
    "Comunismo (1944–1989): em 1944 o Exército Vermelho entrou no país e os comunistas tomaram o poder; a monarquia foi abolida em 1946. A Bulgária virou a aliada mais fiel da União Soviética. Todor Zhivkov governou de 1954 a 1989. Dessa época são o Largo, o Palácio Nacional da Cultura (NDK) e os monumentos hoje reunidos no Museu de Arte Socialista.",
    "Hoje: depois da queda do regime em 1989, veio a democracia, a entrada na OTAN (2004) e na União Europeia (2007). A Bulgária entrou plenamente no espaço Schengen em 2025 e adotou o euro em 1º de janeiro de 2026."]),
   dict(t="Leitura antes da viagem", n="Sofia em resumo: 'cresce, mas não envelhece'", p=[
    "O lema da cidade, gravado no brasão, é 'Cresce, mas não envelhece'. Sofia está num vale alto, a 550 m, ao pé da montanha Vitosha, sobre fontes de água mineral quente, o motivo pelo qual se vive aqui há pelo menos 7 mil anos.",
    "Sérdica: a cidade nasceu como povoado da tribo trácia dos sérdios e virou a romana Sérdica, cidade importante a ponto de Constantino dizer 'Sérdica é a minha Roma'. Ali morreu o imperador Galério, em 311, logo depois de publicar o Édito de Tolerância aos cristãos, e ali se reuniu o Concílio de Sérdica, em 343. Os hunos a destruíram no século V, e Justiniano a reconstruiu.",
    "Sredets e Sofia: com os búlgaros, a partir do século IX, a cidade se chamou Sredets ('o centro'). No século XIV passou a ser chamada de Sofia, por causa da Basílica de Santa Sofia. Sob os otomanos foi capital de uma grande província, a Rumélia, com mesquitas e banhos.",
    "Capital moderna: em 1879, depois da libertação, Sofia foi escolhida como capital por ser central nas terras búlgaras, embora tivesse só uns 20 mil habitantes. Ganhou bulevares, a Catedral Nevsky e prédios oficiais. Foi muito bombardeada em 1943–1944, e o regime comunista reconstruiu o centro com o Largo. Hoje tem cerca de 1,3 milhão de habitantes."]),
   dict(t="8h30", n="Chegada ao Aeroporto de Sofia", m="Sofia Airport", p=[
    "Desembarque, controle de passaportes, retirada das malas e do carro alugado.",
    "Dicas: a Bulgária usa o euro desde 2026, e cartão é aceito quase em todo lugar. Táxis de Sofia têm o preço por km colado no vidro; para os deslocamentos a pé do centro, o carro fica no hotel."]),
   dict(k="move", t="9h45–10h30", n="Carro: aeroporto → Sofia Balkan Palace", p=["Cerca de 10 km, 25–45 minutos conforme o trânsito, pelo Boulevard Tsarigradsko Shose. Check-in antecipado pedido para as 10h30; confirmar o estacionamento do hotel."]),
   dict(t="10h30–11h30", n="Check-in no Sofia Balkan Palace e descanso rápido", m="Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia",
    l=[("História do hotel", "https://famoushotels.org/hotels/grand-hotel-balkan"), ("O Largo (Wikipédia)", "https://en.wikipedia.org/wiki/The_Largo")], p=[
    "Praça Sveta Nedelya, 5, no Largo. Se o quarto ainda não estiver disponível, deixar as malas na recepção.",
    "História: o prédio parece antigo, mas é dos anos 1950. Faz parte do Largo, o conjunto de prédios de poder que o regime comunista ergueu no centro de Sofia, em estilo classicismo socialista. O terreno foi atingido pelos bombardeios da Segunda Guerra e limpo em 1952.",
    "O Grand Hotel Balkan foi construído entre 1954 e 1956, na mesma ala da antiga sede do Conselho de Estado, hoje a Presidência, pelos arquitetos Petso Zlatev e Petar Zagorski. Em 1986, depois de uma reforma completa, reabriu como Sheraton Sofia Hotel Balkan: foi o primeiro contrato de gestão de uma rede hoteleira ocidental no Leste Europeu, ainda em pleno comunismo. Hoje se chama Sofia Balkan Palace.",
    "No pátio interno entre o hotel e a Presidência fica a Rotunda de São Jorge, do século IV, e debaixo da praça em frente estão as ruínas romanas de Sérdica: o hotel fica literalmente em cima de 1.700 anos de história."]),
   dict(k="move", t="11h30", n="A pé: hotel → padaria", p=["2–5 minutos, no Largo ou no começo do Boulevard Vitosha."]),
   dict(t="11h30–12h15", n="Lanche rápido na padaria — banitsa", m="banitsa bakery Sofia center", p=[
    "Banitsa é a torta salgada mais típica da Bulgária: massa filo em camadas com ovos e queijo branco (sirene), comida no café da manhã ou como lanche. Acompanha ayran (iogurte salgado para beber) ou boza (bebida fermentada de cereais, adocicada).",
    "Valor: cerca de 3–5 euros por pessoa (estimativa).",
    "Dica: as padarias de rua vendem banitsa por peso ou por pedaço, ainda quente; peça 'banitsa sas sirene' (com queijo)."]),
   dict(k="move", t="12h30–13h", n="Carro: Sofia Balkan Palace → Igreja de Boyana", m="Boyana Church, Sofia", p=["Cerca de 10 km, 25–30 minutos pelo Boulevard Bulgaria, no sentido da montanha Vitosha. Estacionamento pequeno junto à igreja (Rua Boyansko Ezero, 3)."]),
   dict(t="13h–13h30", n="Igreja de Boyana", m="Boyana Church, Sofia",
    l=[("Informações oficiais", "https://boyanachurch.info/en/visitors-information-en/")], p=[
    "História: a igreja tem três partes construídas em épocas diferentes. A parte leste é dos séculos X e XI; a do meio foi acrescentada em 1259 pelo sebastocrator Kaloyan, nobre aparentado com a família real; a parte oeste é do século XIX. Os afrescos de 1259, com cerca de 240 figuras, são considerados precursores do realismo do Renascimento, por mostrarem rostos individualizados e expressivos. Patrimônio da UNESCO desde 1979.",
    "Contexto: Boyana é do Segundo Império Búlgaro, a época de Tarnovo, quando a arte búlgara floresceu antes da conquista otomana. Na época, Boyana era um vilarejo de veraneio de nobres, ao pé da montanha, fora de Sredets, como Sofia se chamava. O fato de a igreja ser pequena e afastada ajudou a protegê-la ao longo dos séculos.",
    "O que ver: os retratos dos doadores, Kaloyan e sua esposa Desislava, com roupas e joias da época, e os do tsar Konstantin Asen e da tsarina Irina. Na Última Ceia, a mesa tem alimentos búlgaros, como alho e rabanete.",
    "Horário e valor: inverno, todos os dias, 9h–17h30. Adulto 10 euros, comprado na igreja. Reserva pedida por e-mail (reservation@boyanachurch.info).",
    "Dicas: entram até 9 pessoas por vez, por 10 minutos, para proteger os afrescos; pode haver fila. Fotos e filmagens são proibidas lá dentro. O jardim em volta, ao pé da montanha, é bonito para fotos por fora."]),
   dict(k="move", t="13h30–13h35", n="Carro: Boyana → Museu Nacional de História", p=["Cerca de 2 km, 5 minutos. Estacionamento gratuito no museu (Rua Vitoshko Lale, 16)."]),
   dict(t="13h35–16h45", n="Museu Nacional de História", m="National Historical Museum, Sofia",
    l=[("Horários e preços", "https://en.historymuseum.org/prices-and-working-time/")], p=[
    "História: criado em 1973, é o maior museu de história da Bulgária, com mais de 650 mil peças. Desde 2000 funciona na antiga residência governamental de Boyana, construída nos anos 1970 para receber chefes de Estado no regime comunista.",
    "O que ver: começar pela sala do ouro trácio. O Tesouro de Panagyurishte, achado em 1949 por três irmãos que cavavam barro, tem nove vasos de ouro maciço, com cerca de 6 kg, dos séculos IV e III a.C., incluindo ritões com cabeças de animais. Parte do Tesouro de Rogozen, achado em 1985–1986 e o maior tesouro trácio em prata, com 165 vasos, também está exposta (confirmado pelo museu por e-mail em dezembro de 2026). Depois, a Sérdica romana, a Bulgária medieval e o período otomano.",
    "Contexto: os tesouros trácios eram em geral objetos de banquete e de ritual dos reis e da aristocracia, usados em libações aos deuses e enterrados com seus donos ou escondidos em tempos de guerra. O de Panagyurishte, com cenas da mitologia grega, mostra como os trácios absorveram a cultura grega sem perder seu estilo.",
    "Horário e valor: aberto na segunda, 4/01, das 9h30 às 18h; bilheteria até 17h15 (confirmado pelo museu). Adulto 9 euros; aceita cartão. Não há mais bilhete combinado com Boyana.",
    "Dicas: mochilas e bolsas grandes vão para o guarda-volumes. O museu é grande e espalhado em vários andares; vale pegar o mapa na entrada e priorizar o primeiro andar, com as peças mais antigas."]),
   dict(k="move", t="16h45–17h20", n="Carro: Museu Nacional → Sofia Balkan Palace", p=["Cerca de 9 km, 30–35 minutos com o trânsito do fim de tarde. Deixar o carro no hotel."]),
   dict(k="move", t="17h20–17h30", n="A pé: Sofia Balkan Palace → Boulevard Vitosha", p=["2 minutos: o calçadão começa na Praça Sveta Nedelya, ao lado do hotel."]),
   dict(t="A partir de 17h30", n="Boulevard Vitosha — compras e jantar, sem hora para voltar", m="Vitosha Boulevard, Sofia",
    l=[("Gifted no mapa", maps("Gifted, Ivan Denkoglu St 24, Sofia"))], p=[
    "História: é a principal rua comercial de Sofia, aberta no século XIX e transformada em calçadão nos anos 2000. Leva o nome da montanha Vitosha, que aparece ao fundo, e termina no Palácio Nacional da Cultura (NDK).",
    "Horários: as lojas abrem normalmente às segundas. Lojas pequenas costumam fechar entre 19h e 20h; as do Vitosha e os shoppings ficam abertos até mais tarde (os shoppings, até 22h).",
    "Dicas de compras: produtos de rosa búlgara (óleo, cremes, água de rosas), cerâmica de Troyan, com seus desenhos de gotas coloridas, mel, lukanka (salame seco) e rakia. Para design búlgaro, a loja Gifted, na Rua Ivan Denkoglu, 24, ao lado. As ruas Graf Ignatiev e Tsar Shishman também têm lojas pequenas."]),
   dict(t="Jantar", n="Social Café Bar & Kitchen", m="Social Cafe Bar & Kitchen, Vitosha Blvd 16, Sofia", p=[
    "No próprio Boulevard Vitosha, 16. Ambiente moderno e animado, com salão interno amplo: pizzas, massas frescas, risotos, hambúrgueres, carnes grelhadas e coquetéis. Aberto das 10h à 1h.",
    "Valor: em geral 15–30 euros por pessoa, sem bebidas (estimativa).",
    "Volta: 5 minutos a pé até o hotel."]),
  ]),
 dict(id="dia2", n=2, wd="Terça", date="5/1", place="Sofia",
  title="Sérdica romana, arqueologia e cristianismo primitivo, a pé",
  route=route(["Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia", "Rotunda of St. George, Sofia",
               "National Archaeological Institute with Museum, Sofia", "Ancient Serdica Complex, Sofia",
               "Central Sofia Mineral Baths", "Basilica of St. Sophia, Sofia",
               "Alexander Nevsky Cathedral, Sofia"], "walking"),
  intro=["Dia todo a pé a partir do Sofia Balkan Palace; o carro fica no hotel. Visitas rápidas nas igrejas e mais tempo nos museus de arqueologia. À noite, jantar temático com show folclórico.",
         "Gastos do dia por adulto: Museu Arqueológico 6 euros + Sérdica cerca de 3 euros + necrópole cerca de 3 euros + cripta 10 euros = cerca de 22 euros, além de almoço e jantar."],
  walk="Pernoite em Sofia.",
  items=[
   dict(k="move", t="9h25–9h30", n="A pé: Sofia Balkan Palace → Rotunda", p=["2–5 minutos: a Rotunda fica no pátio interno atrás do hotel e da Presidência. Entrada pelo Boulevard Knyaz Aleksandar Dondukov, 2."]),
   dict(t="9h30–9h50", n="Rotunda de São Jorge e ruínas romanas adjacentes", m="Rotunda of St. George, Sofia", p=[
    "História: é a construção mais antiga de Sofia ainda de pé, do século IV, época do imperador Constantino, que chegou a dizer que 'Sérdica é a minha Roma'. Fazia parte de um grande conjunto romano e virou igreja cristã. No domínio otomano foi mesquita, e os afrescos ficaram cobertos por séculos; foram redescobertos no século XX.",
    "Contexto: no século IV o cristianismo passou de religião perseguida a religião oficial do Império Romano, e Sérdica viveu essa transição de perto. A Rotunda é testemunha disso: um prédio romano que virou igreja, depois mesquita e de novo igreja, resumindo em um só edifício as camadas da história de Sofia.",
    "O que ver: na cúpula, camadas de pinturas dos séculos X a XIV, com profetas e anjos. Em volta, as ruínas de uma rua romana com calçamento original e restos de edifícios de Sérdica.",
    "Horário e valor: grátis. Não há horário oficial publicado; é igreja ativa, com missa diária. Se estiver fechada, voltar no fim do dia, já perto do hotel.",
    "Dica: pode ser preciso passar pela guarda da Presidência; a troca da guarda acontece na frente do prédio, a cada hora."]),
   dict(k="move", t="9h50–10h", n="A pé: Rotunda → Museu Arqueológico", p=["2–5 minutos, contornando a Presidência pela Rua Saborna. Entrada na Rua Saborna, 2."]),
   dict(t="10h–12h30", n="Museu Arqueológico Nacional e a exposição The Forgotten Deities", m="National Archaeological Institute with Museum, Sofia",
    l=[("Horários e ingressos", "https://naim.bg/en/content/category/300/80/"), ("The Forgotten Deities", "https://naim.bg/en/content/news/600/857/1583/")], p=[
    "História: o museu ocupa a Grande Mesquita de Sofia (Büyük Camii), do fim do século XV, a maior da cidade otomana, com nove cúpulas. Depois da independência, em 1878, o prédio passou a abrigar coleções nacionais, e hoje é o museu do Instituto Nacional de Arqueologia.",
    "Contexto: o Tesouro de Valchitran é muito anterior aos tesouros trácios clássicos: é da Idade do Bronze, mais de mil anos antes de Cristo, e mostra que as terras búlgaras já tinham uma elite rica e ourives muito hábeis nessa época. Vale comparar com o ouro de Panagyurishte, visto na véspera, quase mil anos mais novo.",
    "O que ver: o Tesouro de Valchitran, achado em 1924, com 13 vasos de ouro e cerca de 12,5 kg, da Idade do Bronze; algumas peças do Tesouro de Lukovit; achados de tumbas reais trácias; esculturas, retratos e inscrições romanas; e o anúncio em pedra que convidava os habitantes de Sérdica para os jogos de gladiadores.",
    "Exposição temporária The Forgotten Deities (Os deuses esquecidos), de 7/08/2026 a 17/01/2027: 213 peças sobre as crenças religiosas nas terras búlgaras, do Neolítico à Antiguidade Tardia, com a Grande Deusa Mãe, Zeus, Dionísio, Mitra e o Cavaleiro Trácio. Algumas peças nunca foram expostas ou publicadas.",
    "Horário e valor: inverno, terça a domingo, 10h–17h, última entrada 16h30. Adulto 6 euros; audioguia no celular 3 euros."]),
   dict(k="move", t="12h30–12h35", n="A pé: Museu Arqueológico → Largo", p=["Cerca de 3–5 minutos, atravessando a praça até as cúpulas de vidro sobre as ruínas."]),
   dict(t="12h35–13h35", n="Sérdica completa: ruínas do Largo e do metrô, exposição coberta e mosaico de Félix", m="Ancient Serdica Complex, Sofia",
    l=[("Página oficial", "https://sofiahistorymuseum.bg/en/chain-offices/serdica-ancient-cultural-and-communicative-complex")], p=[
    "História: Sérdica nasceu como povoado da tribo trácia dos sérdios e virou uma importante cidade romana. Foi aqui que, em 311, o imperador Galério publicou o Édito de Tolerância, que encerrou a perseguição aos cristãos, e aqui se reuniu o Concílio de Sérdica, em 343. As ruínas apareceram durante as obras do metrô e foram abertas ao público em 2016.",
    "O que ver: primeiro as ruínas ao ar livre do Largo e da passagem do metrô Serdika, com a rua principal romana e a Igreja de Santa Petka dos Seleiros, do século XIV, meio enterrada. Depois a exposição coberta, com seis ruas romanas, duas basílicas paleocristãs, termas, casas com aquecimento sob o piso e o mosaico de Félix, que leva o nome do doador inscrito nele.",
    "Horário e valor: ruínas ao ar livre grátis, 7h–22h. Exposição coberta: terça a domingo, 10h–18h, última entrada 17h30; 6 leva, cerca de 3 euros."]),
   dict(k="move", t="13h35–13h40", n="A pé: Largo → Banhos Minerais", p=["Cerca de 5 minutos para o norte, pelo Boulevard Maria Luiza, passando pela Mesquita Banya Bashi."]),
   dict(t="13h40–13h50", n="Fachada dos antigos Banhos Minerais e fontes de águas termais", m="Central Sofia Mineral Baths", p=[
    "História: Sofia foi construída sobre fontes de água mineral quente, usadas desde os romanos. O prédio dos Banhos Minerais Centrais, de 1913, foi desenhado por Petko Momchilov e Friedrich Grünanger, misturando estilo bizantino e Secessão vienense. Ao lado, a Mesquita Banya Bashi, de 1566, atribuída a Mimar Sinan, o maior arquiteto otomano; o nome quer dizer 'muitos banhos'. É a única mesquita ainda em funcionamento em Sofia, das dezenas que existiam no período otomano.",
    "O que ver: a fachada colorida e, em frente, as torneiras públicas de onde sai água mineral quente, a mais de 40 °C. Os moradores enchem garrafas ali.",
    "Valor: grátis. Dica: a água é potável, então dá para provar."]),
   dict(k="move", t="13h50", n="A pé: Banhos Minerais → almoço", p=["1–2 minutos: o Mercado Central fica do outro lado da rua."]),
   dict(t="13h50–15h", n="Almoço", m="restaurants near Banya Bashi Mosque, Sofia", p=[
    "Perto da Mesquita Banya Bashi ou no Mercado Central (Tsentralni Hali), um mercado coberto de 1911 com lanchonetes, doces e produtos de rosa.",
    "Valor: cerca de 10–20 euros por pessoa (estimativa).",
    "Dica: provar a salada shopska (tomate, pepino, pimentão e queijo sirene ralado) e a sopa tarator, de iogurte e pepino."]),
   dict(k="move", t="15h–15h20", n="Caminhada em direção à Basílica de Santa Sofia", p=["Cerca de 1,5 km, 15–20 minutos para o leste, pela Rua Knyaz Aleksandar Dondukov ou pelo Boulevard Tsar Osvoboditel, passando pela Igreja Russa de São Nicolau."]),
   dict(t="15h20–16h20", n="Basílica de Santa Sofia e necrópole subterrânea", m="Basilica of St. Sophia, 2 Paris Street, Sofia",
    l=[("Página oficial da necrópole", "https://sofiahistorymuseum.bg/en/chain-offices/%E2%80%9Cst-sofia%E2%80%9D-basilica-archeological-level")], p=[
    "História: a basílica atual é do século VI, da época de Justiniano, e foi erguida sobre pelo menos quatro igrejas anteriores. Ela deu o nome à cidade, que passou a ser chamada de Sofia a partir do século XIV (Sofia = sabedoria, em grego). Sob os otomanos virou mesquita; os minaretes caíram em terremotos no século XIX, e ela voltou a ser igreja.",
    "O que ver: na igreja, a planta em cruz e os pisos de mosaico. Embaixo, na necrópole, cerca de 50 túmulos dos séculos III a V, alguns com pinturas, as fundações das igrejas anteriores e o túmulo de Honório, com a inscrição em vermelho 'Honório, servo de Deus'. Do lado de fora, o Túmulo do Soldado Desconhecido, com chama eterna, e o túmulo do escritor Ivan Vazov.",
    "Contexto: a necrópole era o cemitério que ficava fora das muralhas de Sérdica, como mandava a lei romana. Os primeiros cristãos enterravam seus mortos ali e, sobre os túmulos dos mais venerados, ergueram capelas e igrejas cada vez maiores, até a basílica atual. Ivan Vazov, enterrado ao lado, é o maior escritor búlgaro, autor do romance Sob o Jugo, sobre o domínio otomano.",
    "Horário e valor: igreja grátis, todos os dias. Necrópole: terça a domingo, 10h–17h30 no inverno; cerca de 3 euros (preço a confirmar)."]),
   dict(k="move", t="16h20–16h25", n="A pé: Santa Sofia → cripta da Nevsky", p=["Do outro lado da praça; a entrada da cripta fica na lateral da catedral."]),
   dict(t="16h25–17h", n="Cripta da Nevsky — Museu de Arte Cristã", m="Museum of Christian Art, Alexander Nevsky Crypt, Sofia",
    l=[("Página oficial", "https://nationalgallery.bg/visiting/museum-of-christian-art/")], p=[
    "História: a cripta da catedral virou museu em 1965, como filial da Galeria Nacional, para reunir a arte sacra búlgara.",
    "Contexto: durante o domínio otomano, as igrejas não podiam ser altas nem chamar atenção, e os ícones pintados em mosteiros e oficinas de aldeia foram uma das principais formas de manter viva a fé e a identidade búlgaras. No século XIX, com o Renascimento Nacional, surgiram escolas de pintores de ícones, e é isso que se vê nas últimas salas.",
    "O que ver: uma das maiores coleções de ícones do mundo, do século IV ao XIX, com fragmentos de afrescos, manuscritos e objetos litúrgicos, inclusive peças de mosteiros como Rila.",
    "Horário e valor: terça a domingo, 10h–18h, bilheteria até 17h30. Adulto 10 euros."]),
   dict(t="17h–17h25", n="Catedral de Alexandre Nevsky", m="Alexander Nevsky Cathedral, Sofia",
    l=[("Horário oficial", "https://www.cathedral.bg/en/visit-us/")], p=[
    "História: construída entre 1882 e 1912 pelo arquiteto russo Alexander Pomerantsev, em homenagem aos soldados russos mortos na guerra russo-turca de 1877–1878, que deu a independência à Bulgária. Leva o nome de Alexandre Nevsky, santo e príncipe russo do século XIII, patrono do tsar Alexandre II, o libertador. É uma das maiores catedrais ortodoxas dos Bálcãs, com lugar para 5 mil pessoas e cúpula dourada de 45 m.",
    "O que ver: a nave com mármores italianos, ônix do Brasil e alabastro, os mosaicos e a iconóstase.",
    "Horário e valor: aberta todos os dias, 7h–19h. Grátis.",
    "Dicas: às 17h começa o serviço da tarde, então visitar em silêncio, com chance de ouvir os cantos ortodoxos. Ombros e joelhos cobertos."]),
   dict(t="17h45", n="Retorno ao hotel ou parada para um café", m="Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia", p=[
    "Da Nevsky ao hotel são cerca de 1 km, 12–15 minutos a pé pelo Boulevard Tsar Osvoboditel, passando pelo Parlamento, pela Igreja Russa e pelo Palácio Real. Descanso até o jantar."]),
   dict(k="move", t="19h30–19h45", n="Táxi: Sofia Balkan Palace → Chevermeto (NDK)", m="Chevermeto, 1 Bulgaria Blvd, NDK, Sofia", p=["Cerca de 1,5 km: 5–10 minutos de táxi (uns 3–5 euros, estimativa), ou 20 minutos a pé pelo Boulevard Vitosha."]),
   dict(t="19h45", n="Jantar temático com show folclórico — Chevermeto", m="Chevermeto, 1 Bulgaria Blvd, NDK, Sofia",
    l=[("Reservas (Rezzo)", "https://rezzo.bg/en/r/v/78/chevermeto")], p=[
    "História: o nome vem do chevermé, cordeiro inteiro assado no espeto, prato de festa das montanhas Ródope. O restaurante fica junto ao Palácio Nacional da Cultura (NDK), grande centro de congressos dos anos 1980.",
    "O que tem: comida típica búlgara e programa a partir das 20h–20h30, com cantores folclóricos, conjunto de danças de todas as regiões do país e músicos até cerca das 22h. Os dançarinos convidam o público para a roda de horo.",
    "Horário e valor: aberto todos os dias, 12h–24h. Conta média de 15–20 euros por pessoa sem bebidas, mais a taxa do show, de cerca de 4,50 euros por pessoa.",
    "Dicas: reservar mesa e confirmar que há programa na terça. Volta de táxi ao hotel."]),
  ]),
 dict(id="dia3", n=3, wd="Quarta", date="6/1", place="Rila → Plovdiv",
  title="Mosteiro de Rila e chegada a Plovdiv",
  route=route(["Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia", "Rila Monastery", "Dzhumaya Square, Plovdiv"], "driving"),
  intro=[],
  walk="Observação: 6 de janeiro é a Epifania ortodoxa. Aguarda-se confirmação de abertura dos museus do mosteiro; horários de estrada são estimados. Pernoite em Plovdiv.",
  items=[
   dict(k="move", t="8h–10h", n="Carro: Sofia Balkan Palace → Mosteiro de Rila", m="Rila Monastery", p=[
    "Cerca de 120 km, 2 horas pela autoestrada Struma e depois pela estrada do vale de Rila. Prever margem adicional para clima e estrada."]),
   dict(t="10h–12h45", n="Mosteiro de Rila", m="Rila Monastery", l=[("Site oficial", "https://rilskimanastir.org/en/")], p=[
    "Igreja, galerias pintadas, galeria de ícones e museus acessíveis. Ver a Cruz de Rafael, se a coleção estiver aberta."]),
   dict(t="12h45–13h30", n="Almoço próximo ao mosteiro", m="bakery Rila Monastery", p=[
    "Tem uma padaria atrás do mosteiro."]),
   dict(t="13h30–17h30/18h30", n="Deslocamento para Plovdiv e passeio leve", m="Kapana, Plovdiv", p=[
    "Deslocamento para Plovdiv, check-in e passeio leve pela Praça Dzhumaya e pelo bairro Kapana."]),
  ]),
 dict(id="dia4", n=4, wd="Quinta", date="7/1", place="Plovdiv",
  title="Plovdiv com calma",
  route=route(["Episcopal Basilica of Philippopolis, Plovdiv", "Regional Archaeological Museum, Plovdiv",
               "Ancient Theatre of Philippopolis, Plovdiv", "Hindliyan House, Plovdiv",
               "Church of St. Constantine and Helena, Plovdiv", "Hisar Kapia, Plovdiv",
               "Roman Stadium, Plovdiv", "Kapana, Plovdiv"], "walking"),
  intro=[],
  walk="Jantar e segunda noite em Plovdiv. Este dia foi propositalmente reservado à cidade, sem estrada para Stara Zagora.",
  items=[
   dict(t="9h–10h15", n="Basílica Episcopal de Filipópolis", m="Episcopal Basilica of Philippopolis, Plovdiv", p=[
    "Mosaicos dos séculos IV–VI, em espaço protegido e coberto."]),
   dict(t="10h30–12h", n="Museu Arqueológico Regional", m="Regional Archaeological Museum, Plovdiv", p=[
    "Coleções pré-históricas, trácias, gregas e romanas."]),
   dict(t="12h–13h", n="Almoço no centro", m="restaurants Plovdiv old town", p=[]),
   dict(t="13h–13h45", n="Teatro Romano e ruas históricas", m="Ancient Theatre of Philippopolis, Plovdiv",
    l=[("Ingressos dos monumentos", "https://oldplovdiv.bg/en/tickets")], p=[
    "Teatro Romano e caminhada pelas ruas históricas."]),
   dict(t="13h45–14h45", n="Casa Hindliyan", m="Hindliyan House, Plovdiv", p=[
    "Interiores decorados e pintura mural do século XIX. Alternativa: Casa Klianti ou Museu Etnográfico."]),
   dict(t="14h45–16h", n="São Constantino e Santa Helena, Porta Hisar e centro antigo", m="Church of St. Constantine and Helena, Plovdiv", p=[
    "Igreja de São Constantino e Santa Helena, Porta Hisar e centro antigo; visita breve a Nebet Tepe apenas se o piso estiver seguro."]),
   dict(t="16h–17h15", n="Estádio Romano, Mesquita Dzhumaya e Kapana", m="Roman Stadium, Plovdiv", p=[
    "Estádio Romano, Mesquita Dzhumaya (se aberta à visita), lojas, cafés e ruas de Kapana."]),
  ]),
 dict(id="dia5", n=5, wd="Sexta", date="8/1", place="Stara Zagora → Kazanlak",
  title="Stara Zagora e Kazanlak",
  route=route(["Plovdiv", "Neolithic Dwellings Museum, Stara Zagora", "Iskra Historical Museum, Kazanlak",
               "Kazanlak Thracian Tomb", "Tomb of Seuthes III, Golyama Kosmatka"], "driving"),
  intro=[],
  walk="Jantar e pernoite em Kazanlak, sem novo deslocamento longo. Essa mudança é a principal correção do roteiro. Observação: as visitas a céu aberto são curtas. Em caso de atraso, priorizar as Habitações Neolíticas e o Museu Iskra; as tumbas dependem do horário real e das condições de acesso.",
  items=[
   dict(k="move", t="8h15–10h", n="Saída de Plovdiv para Stara Zagora", m="Stara Zagora", p=["Aproximadamente."]),
   dict(t="10h–11h30", n="Museu das Habitações Neolíticas", m="Neolithic Dwellings Museum, Stara Zagora",
    l=[("Site oficial", "https://www.rimstz.eu/en/neolithic-dwellings-museum")], p=[
    "Prioridade absoluta: casas do VI milênio a.C., fornos, cerâmica, instrumentos e contexto doméstico dos primeiros agricultores."]),
   dict(t="11h30–12h30", n="Almoço e breve caminhada", m="restaurants Stara Zagora center", p=[
    "Sem compromisso com outro museu."]),
   dict(k="move", t="12h30–13h15", n="Viagem para Kazanlak", m="Kazanlak", p=[]),
   dict(t="13h15–14h30", n="Museu Histórico Iskra", m="Iskra Historical Museum, Kazanlak",
    l=[("Museu Iskra e tumbas", "https://kazanlakmuseum.com/en/?cid=24")], p=[
    "Artefatos funerários trácios, bronze, ouro e contexto dos reis trácios."]),
   dict(t="14h45–15h15", n="Réplica da Tumba Trácia de Kazanlak", m="Kazanlak Thracian Tomb replica", p=[
    "Para observar as pinturas funerárias."]),
   dict(t="15h35–16h30", n="Tumba de Seutes III (Golyama Kosmatka)", m="Tomb of Seuthes III, Golyama Kosmatka, Shipka", p=[
    "Se estiver aberta e o clima permitir. As demais tumbas ficam opcionais."]),
  ]),
 dict(id="dia6", n=6, wd="Sábado", date="9/1", place="Kazanlak → Varna",
  title="Estrada até Varna e Museu Arqueológico",
  route=route(["Kazanlak", "Varna Archaeological Museum"], "driving"),
  intro=[],
  walk="Jantar simples e pernoite em Varna. Observação: o Museu Arqueológico funciona, no horário de inverno publicado, de terça a sábado, das 10h às 17h, fechando domingo e segunda. O trajeto de Kazanlak deve começar cedo para preservar pelo menos três horas de museu.",
  items=[
   dict(k="move", t="7h15–11h30/12h", n="Viagem direta de Kazanlak a Varna", m="Varna", p=[
    "Cerca de 284 km; referência de pouco mais de 4h sem atrasos de inverno."]),
   dict(t="12h", n="Chegada ao hotel", p=[]),
   dict(t="13h–14h", n="Almoço", m="restaurants Varna center", p=[]),
   dict(t="14h30–17h30", n="Museu Arqueológico de Varna", m="Varna Archaeological Museum",
    l=[("Site oficial", "https://visit.varna.bg/en/arhaeological_museum.html")], p=[
    "Ouro da necrópole calcolítica, sepultamentos do V milênio a.C., diferenciação social, metalurgia, Pré-História e coleções posteriores."]),
  ]),
 dict(id="dia7", n=7, wd="Domingo", date="10/1", place="Nessebar",
  title="Antiga Nessebar",
  route=route(["Varna", "Nessebar Archaeological Museum", "Varna"], "driving"),
  intro=[],
  walk="Última noite em Varna. Observação: o último calendário oficial encontrado para o Museu Arqueológico e Santo Estêvão é de 2025, com abertura diária das 9h às 17h no inverno. Confirmar especificamente o domingo 10/01/2027 e eventuais outros interiores que necessitem agendamento.",
  items=[
   dict(k="move", t="9h–11h", n="Saída de Varna rumo à antiga Nessebar", m="Nessebar Old Town", p=[
    "Em torno de 99 km por estrada. Reservar margem por eventuais atrasos."]),
   dict(t="11h–12h", n="Museu Arqueológico de Nessebar", m="Archaeological Museum Nessebar",
    l=[("Museu Antiga Nessebar", "https://www.ancient-nessebar.com/html/main_en.php?menu=working")], p=[
    "Mesambria trácia, grega e romana e coleções medievais."]),
   dict(t="12h10–12h30", n="Igreja de Santo Estêvão", m="St. Stephen Church, Nessebar", p=[
    "Com afrescos e iconóstase histórica."]),
   dict(t="12h30–13h30", n="Almoço simples na cidade antiga", m="restaurants Nessebar old town", p=[
    "Confirmar restaurantes abertos em janeiro."]),
   dict(t="13h30–16h", n="Muralhas, igrejas e casas históricas", m="Church of Christ Pantocrator, Nessebar", p=[
    "Caminhada compacta pelas muralhas, Igreja de Cristo Pantocrator, ruínas da Basílica de Santa Sofia, Igreja de São João Aliturgetos e casas históricas. Adotar percurso mais curto se houver vento forte."]),
   dict(k="move", t="16h–18h", n="Retorno de carro a Varna", m="Varna", p=["Com margem para a estrada."]),
  ]),
 dict(id="dia8", n=8, wd="Segunda", date="11/1", place="Varna → Genebra",
  title="Caminhada em Varna e voo",
  route=route(["Dormition of the Theotokos Cathedral, Varna", "Clock Tower, Varna", "Stoyan Bachvarov Dramatic Theatre, Varna",
               "Knyaz Boris I Boulevard, Varna", "St. Nicholas Church, Varna", "Sea Garden, Varna"], "walking"),
  intro=[],
  walk="",
  items=[
   dict(t="9h–11h45", n="Caminhada pelo centro de Varna", m="Dormition of the Theotokos Cathedral, Varna", p=[
    "Catedral da Dormição, Torre do Relógio, Praça da Independência e Teatro Stoyan Bachvarov, Boulevard Knyaz Boris I, Igreja de São Nicolau, Jardim do Mar e chegada à praia, conforme o clima."]),
   dict(t="11h45–12h30", n="Almoço leve ou café", p=[
    "Almoço leve ou café e retorno ao hotel para recolher as malas."]),
   dict(k="move", t="13h", n="Saída para o aeroporto", m="Varna Airport", p=[
    "Aproximadamente, com objetivo de chegar até 14h."]),
   dict(t="16h", n="Voo de saída de Varna", m="Varna Airport", p=[
    "Horário informado pelo viajante."]),
  ]),
]

RESERVAR = [
 ("4/1", "Mesa no interior do The Little Things para o almoço de 4/1.", "dia1"),
 ("4/1", "Pedir ao Sofia Balkan Palace check-in às 10h30 e confirmar o estacionamento.", "dia1"),
 ("4–11/1", "Transporte adequado ao inverno para a estrada.", "dia3"),
]
CONFIRMAR = [
 ("6/1", "Horário especial do Mosteiro de Rila na Epifania e abertura dos museus do mosteiro.", "dia3"),
 ("8/1", "Acesso à Tumba de Seutes III (Golyama Kosmatka).", "dia5"),
 ("10/1", "Interiores de Nessebar no domingo (Museu Arqueológico e Santo Estêvão) e restaurantes abertos em janeiro.", "dia7"),
 ("5/1", "Exposição temporária do Museu Arqueológico Nacional ainda em cartaz.", "dia2"),
 ("11/1", "Horário do voo de saída de Varna.", "dia8"),
]
LEMBRETES = "Janeiro é pleno inverno: em Sofia e no interior as temperaturas costumam ficar perto ou abaixo de zero, com possibilidade de neve na estrada para Rila; no litoral, em Varna e Nessebar, faz um pouco menos frio, mas venta. Levem calçado impermeável com sola de borracha, casaco quente e roupas em camadas. Nas tumbas e ruínas a céu aberto, as visitas são curtas."

FONTES_NOTA = "Sites indicados no roteiro para conferir horários perto da viagem."
FONTES = [
 ("Museu Arqueológico Nacional de Sofia", "naim.bg", "https://naim.bg/en/home/"),
 ("Catedral de Alexandre Nevsky", "horário oficial", "https://www.cathedral.bg/en/visit-us/"),
 ("Mosteiro de Rila", "rilskimanastir.org", "https://rilskimanastir.org/en/"),
 ("Monumentos de Plovdiv", "ingressos", "https://oldplovdiv.bg/en/tickets"),
 ("Habitações Neolíticas", "Museu Regional de Stara Zagora", "https://www.rimstz.eu/en/neolithic-dwellings-museum"),
 ("Museu Iskra e tumbas", "Kazanlak", "https://kazanlakmuseum.com/en/?cid=24"),
 ("Museu Arqueológico de Varna", "visit.varna.bg", "https://visit.varna.bg/en/arhaeological_museum.html"),
 ("Museu Antiga Nessebar", "horários", "https://www.ancient-nessebar.com/html/main_en.php?menu=working"),
]
