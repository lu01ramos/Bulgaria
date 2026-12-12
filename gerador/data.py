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
  title="Chegada, Boyana, Museu Nacional de História e compras",
  route=route(["Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia", "Boyana Church, Sofia", "National Historical Museum, Sofia",
               "Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia"], "driving"),
  intro=["Segunda-feira: os museus do centro fecham. O dia fica com a Igreja de Boyana e o Museu Nacional de História, de carro, com bastante tempo para o museu, e as lojas na volta. Pôr do sol por volta das 17h."],
  walk="Jantar no Vitosha e pernoite em Sofia.",
  items=[
   dict(t="8h30", n="Chegada ao Aeroporto de Sofia", m="Sofia Airport", p=[
    "Desembarque, controle de passaportes, retirada das malas e do carro alugado."]),
   dict(k="move", t="9h45–10h30", n="Carro: aeroporto → Sofia Balkan Palace", p=["Cerca de 25–45 minutos até o centro, conforme o trânsito. Check-in antecipado pedido para as 10h30; confirmar o estacionamento do hotel."]),
   dict(t="10h30–11h30", n="Check-in no Sofia Balkan Palace e descanso rápido", m="Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia",
    l=[("História do hotel", "https://famoushotels.org/hotels/grand-hotel-balkan"), ("O Largo (Wikipédia)", "https://en.wikipedia.org/wiki/The_Largo")], p=[
    "Praça Sveta Nedelya, 5, no Largo. Se o quarto ainda não estiver disponível, deixar as malas na recepção.",
    "História: o prédio parece antigo, mas é dos anos 1950. Faz parte do Largo, o conjunto de prédios de poder que o regime comunista ergueu no centro de Sofia, em estilo classicismo socialista. O terreno foi atingido pelos bombardeios da Segunda Guerra e limpo em 1952.",
    "O Grand Hotel Balkan foi construído entre 1954 e 1956, na mesma ala da antiga sede do Conselho de Estado, hoje a Presidência, pelos arquitetos Petso Zlatev e Petar Zagorski. Em 1986, depois de uma reforma completa, reabriu como Sheraton Sofia Hotel Balkan: foi o primeiro contrato de gestão de uma rede hoteleira ocidental no Leste Europeu, ainda em pleno comunismo. Hoje se chama Sofia Balkan Palace.",
    "No pátio interno entre o hotel e a Presidência fica a Rotunda de São Jorge, do século IV, e debaixo da praça em frente estão as ruínas romanas de Sérdica: o hotel fica literalmente em cima de 1.700 anos de história."]),
   dict(t="11h30–12h15", n="Lanche rápido na padaria — banitsa", m="banitsa bakery Sofia center", p=[
    "Banitsa (massa folhada com queijo) com ayran, numa padaria perto do hotel, no Largo ou no começo do Vitosha, a 2–5 minutos a pé. Cerca de 3–5 euros."]),
   dict(k="move", t="12h30–13h", n="Carro: Sofia Balkan Palace → Igreja de Boyana", m="Boyana Church, Sofia", p=["Cerca de 10 km, 25–30 minutos pelo Bulevard Bulgaria até o pé da montanha Vitosha. Estacionamento pequeno junto à igreja."]),
   dict(t="13h–13h30", n="Igreja de Boyana", m="Boyana Church, Sofia",
    l=[("Informações oficiais", "https://boyanachurch.info/en/visitors-information-en/")], p=[
    "Patrimônio da UNESCO. Nos afrescos de 1259, reparar nos rostos, roupas e joias dos doadores, Kaloyan e Desislava.",
    "Inverno: 9h–17h30. Entram até 9 pessoas por vez, por 10 minutos, sem fotos; 30 minutos já contando a fila. Bilhete 10 euros, comprado na igreja. Reserva por e-mail (reservation@boyanachurch.info)."]),
   dict(k="move", t="13h30–13h35", n="Carro: Boyana → Museu Nacional de História", p=["Cerca de 5 minutos. Estacionamento no museu."]),
   dict(t="13h35–16h45", n="Museu Nacional de História", m="National Historical Museum, Sofia",
    l=[("Horários e preços", "https://en.historymuseum.org/prices-and-working-time/")], p=[
    "O maior acervo do país, com mais de 3 horas de visita. Prioridade para o ouro trácio: o Tesouro de Panagyurishte e parte do Tesouro de Rogozen estão expostos (confirmado pelo museu por e-mail em dezembro de 2026). Depois, arte romana e medieval.",
    "Aberto na segunda, 4/01, das 9h30 às 18h; bilheteria até 17h15 (confirmado pelo museu). Adulto 9 euros; aceita cartão."]),
   dict(k="move", t="16h45–17h20", n="Carro: Museu Nacional → Sofia Balkan Palace", p=["Cerca de 9 km, 30–35 minutos com o trânsito do fim de tarde. Deixar o carro no hotel."]),
   dict(k="move", t="17h20–17h30", n="A pé: Sofia Balkan Palace → Boulevard Vitosha", p=["2 minutos: o calçadão começa na Praça Sveta Nedelya, ao lado do hotel."]),
   dict(t="A partir de 17h30", n="Boulevard Vitosha — compras e jantar, sem hora para voltar", m="Vitosha Boulevard, Sofia",
    l=[("Gifted no mapa", maps("Gifted, Ivan Denkoglu St 24, Sofia"))], p=[
    "As lojas abrem normalmente às segundas. Lojas pequenas costumam fechar entre 19h e 20h; as do Vitosha e os shoppings ficam abertos até mais tarde (os shoppings, até 22h). Começar pelo calçadão do Vitosha; se sobrar tempo, as lojinhas das ruas Graf Ignatiev e Tsar Shishman ficam ao lado."]),
   dict(t="Jantar", n="Social Café Bar & Kitchen", m="Social Cafe Bar & Kitchen, Vitosha Blvd 16, Sofia", p=[
    "No próprio Boulevard Vitosha, 16. Ambiente moderno e animado, com salão interno amplo: pizzas, massas frescas, risotos, hambúrgueres, carnes grelhadas e coquetéis. Aberto das 10h à 1h. Depois, 5 minutos a pé de volta ao hotel."]),
  ]),
 dict(id="dia2", n=2, wd="Terça", date="5/1", place="Sofia",
  title="Sérdica romana, arqueologia e cristianismo primitivo, a pé",
  route=route(["Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia", "Rotunda of St. George, Sofia",
               "National Archaeological Institute with Museum, Sofia", "Ancient Serdica Complex, Sofia",
               "Central Sofia Mineral Baths", "Basilica of St. Sophia, Sofia",
               "Alexander Nevsky Cathedral, Sofia"], "walking"),
  intro=["Dia todo a pé a partir do Sofia Balkan Palace; o carro fica no hotel. Visitas rápidas nas igrejas e mais tempo nos museus de arqueologia. À noite, jantar temático com show folclórico."],
  walk="Pernoite em Sofia.",
  items=[
   dict(k="move", t="9h25–9h30", n="A pé: Sofia Balkan Palace → Rotunda", p=["2–5 minutos: a Rotunda fica no pátio interno atrás do hotel e da Presidência."]),
   dict(t="9h30–9h50", n="Rotunda de São Jorge e ruínas romanas adjacentes", m="Rotunda of St. George, Sofia", p=[
    "A construção mais antiga de Sofia, do século IV, com camadas de afrescos dos séculos X a XIV. Em volta, as ruínas romanas do quarteirão, com ruas e edifícios de Sérdica. Grátis.",
    "Não há horário oficial publicado; é igreja ativa, com missa diária. Se estiver fechada, voltar no fim do dia, já perto do hotel."]),
   dict(k="move", t="9h50–10h", n="A pé: Rotunda → Museu Arqueológico", p=["2–5 minutos, do outro lado da Presidência."]),
   dict(t="10h–12h30", n="Museu Arqueológico Nacional e a exposição The Forgotten Deities", m="National Archaeological Institute with Museum, Sofia",
    l=[("Horários e ingressos", "https://naim.bg/en/content/category/300/80/"), ("The Forgotten Deities", "https://naim.bg/en/content/news/600/857/1583/")], p=[
    "Numa mesquita otomana do século XV. Ouro trácio do Tesouro de Valchitran e algumas peças do Tesouro de Lukovit, achados de tumbas reais trácias, esculturas e inscrições romanas; procurar o anúncio dos jogos de gladiadores de Sérdica.",
    "Exposição temporária The Forgotten Deities (Os deuses esquecidos), de 7/08/2026 a 17/01/2027: 213 peças sobre as crenças religiosas nas terras búlgaras, do Neolítico à Antiguidade Tardia, com a Grande Deusa Mãe, Zeus, Dionísio, Mitra e o Cavaleiro Trácio. Algumas peças nunca foram expostas ou publicadas.",
    "Inverno: terça a domingo, 10h–17h, última entrada 16h30. Adulto 6 euros; audioguia no celular 3 euros."]),
   dict(k="move", t="12h30–12h35", n="A pé: Museu Arqueológico → Largo", p=["Cerca de 3–5 minutos, atravessando a praça."]),
   dict(t="12h35–13h35", n="Sérdica completa: ruínas do Largo e do metrô, exposição coberta e mosaico de Félix", m="Ancient Serdica Complex, Sofia",
    l=[("Página oficial", "https://sofiahistorymuseum.bg/en/chain-offices/serdica-ancient-cultural-and-communicative-complex")], p=[
    "Tudo numa visita só. Primeiro as ruínas ao ar livre do Largo e da passagem do metrô Serdika (grátis, 7h–22h), com a rua principal romana e a Igreja de Santa Petka, do século XIV, meio enterrada. Depois a exposição coberta, com seis ruas romanas, duas basílicas paleocristãs, termas e o mosaico de Félix.",
    "Exposição: terça a domingo, 10h–18h, última entrada 17h30. 6 leva, cerca de 3 euros."]),
   dict(t="13h35–13h50", n="Fachada dos antigos Banhos Minerais e fontes de águas termais", m="Central Sofia Mineral Baths", p=[
    "A 5 minutos a pé, passando pela Mesquita Banya Bashi. O prédio de 1913, em estilo da Secessão vienense, e, em frente, as torneiras públicas de onde sai água mineral quente, que os moradores enchem em garrafas."]),
   dict(t="13h50–15h", n="Almoço", m="restaurants near Banya Bashi Mosque, Sofia", p=[
    "Perto da Mesquita Banya Bashi ou no Mercado Central, do outro lado da rua."]),
   dict(k="move", t="15h–15h20", n="Caminhada em direção à Basílica de Santa Sofia", p=["Cerca de 15–20 minutos para o leste, pela Rua Knyaz Aleksandar Dondukov."]),
   dict(t="15h20–16h20", n="Basílica de Santa Sofia e necrópole subterrânea", m="Basilica of St. Sophia, 2 Paris Street, Sofia",
    l=[("Página oficial da necrópole", "https://sofiahistorymuseum.bg/en/chain-offices/%E2%80%9Cst-sofia%E2%80%9D-basilica-archeological-level")], p=[
    "A igreja do século VI e, embaixo dela, cerca de 50 túmulos dos séculos III a V, as fundações de três igrejas anteriores e o túmulo de Honório, com a inscrição em vermelho \"Honório, servo de Deus\".",
    "Igreja grátis, todos os dias. Necrópole: terça a domingo, 10h–17h30 no inverno; cerca de 3 euros (preço a confirmar)."]),
   dict(k="move", t="16h20–16h25", n="A pé: Santa Sofia → cripta da Nevsky", p=["Do outro lado da praça; a entrada da cripta fica na lateral da catedral."]),
   dict(t="16h25–17h", n="Cripta da Nevsky — Museu de Arte Cristã", m="Museum of Christian Art, Alexander Nevsky Crypt, Sofia",
    l=[("Página oficial", "https://nationalgallery.bg/visiting/museum-of-christian-art/")], p=[
    "Uma das maiores coleções de ícones do mundo, do século IV ao XIX, com fragmentos de afrescos, manuscritos e objetos litúrgicos.",
    "Terça a domingo, 10h–18h, bilheteria até 17h30. Adulto 10 euros."]),
   dict(t="17h–17h25", n="Catedral de Alexandre Nevsky", m="Alexander Nevsky Cathedral, Sofia",
    l=[("Horário oficial", "https://www.cathedral.bg/en/visit-us/")], p=[
    "O grande cartão-postal de Sofia: cúpulas douradas, nave monumental, mármores e iconóstase. Aberta todos os dias, 7h–19h. Às 17h começa o serviço da tarde: dá para visitar, mas em silêncio, e talvez com cantos ortodoxos. Grátis; ombros e joelhos cobertos."]),
   dict(t="17h45", n="Retorno ao hotel ou parada para um café", m="Sofia Balkan Palace, 5 Sveta Nedelya Square, Sofia", p=[
    "Da Nevsky ao hotel são 12–15 minutos a pé pelo Boulevard Tsar Osvoboditel. Descanso até o jantar."]),
   dict(k="move", t="19h30–19h45", n="Táxi: Sofia Balkan Palace → Chevermeto (NDK)", m="Chevermeto, 1 Bulgaria Blvd, NDK, Sofia", p=["Cerca de 1,5 km: 5–10 minutos de táxi, ou 20 minutos a pé pelo Boulevard Vitosha."]),
   dict(t="19h45", n="Jantar temático com show folclórico — Chevermeto", m="Chevermeto, 1 Bulgaria Blvd, NDK, Sofia",
    l=[("Reservas (Rezzo)", "https://rezzo.bg/en/r/v/78/chevermeto")], p=[
    "Restaurante de comida típica búlgara junto ao Palácio Nacional da Cultura (NDK), com música e danças folclóricas de todas as regiões do país; os dançarinos convidam o público a entrar na roda de horo. Programa a partir das 20h–20h30, com cantores, o conjunto de dança e músicos até cerca das 22h.",
    "Aberto todos os dias, 12h–24h. Taxa do show cerca de 4,50 euros por pessoa, incluída na conta. Reservar mesa e confirmar que há programa na terça. Volta de táxi ao hotel."]),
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
