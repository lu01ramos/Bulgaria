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
  title="Centro de Sofia, Boyana e Museu Nacional de História",
  route=route(["Alexander Nevsky Cathedral, Sofia", "Basilica of St. Sophia, Sofia",
               "Russian Church St. Nicholas, Sofia", "Rotunda of St. George, Sofia",
               "Largo Serdica, Sofia", "Banya Bashi Mosque, Sofia"], "walking"),
  intro=["Segunda-feira: ficam neste dia só os lugares que abrem às segundas. A cripta da Nevsky, a necrópole de Santa Sofia, a exposição de Sérdica, o Museu Arqueológico e o Museu de Arte Socialista fecham às segundas e foram para terça. Boyana e o Museu Nacional de História abrem todos os dias e ficam lado a lado, por isso vão juntos hoje."],
  walk="Jantar e pernoite em Sofia.",
  items=[
   dict(t="8h30", n="Chegada ao Aeroporto de Sofia", m="Sofia Airport", p=[
    "Desembarque, controle de passaportes, retirada das malas e do carro alugado."]),
   dict(t="9h45–10h45", n="Traslado e chegada ao hotel", p=[
    "Ir ao hotel, deixar as malas e, se possível, entrar no quarto. O deslocamento de carro até a região central costuma exigir cerca de 25–45 minutos, conforme o trânsito e a localização do hotel. Solicitar antecipadamente check-in antes do horário habitual."]),
   dict(t="10h45–12h30", n="Descanso sem compromisso", p=[
    "Banho, descanso e tempo para se recuperar da viagem. Se o quarto ainda não estiver disponível, deixar as malas na recepção e adaptar a manhã com um café próximo ao hotel."]),
   dict(t="12h30–13h", n="Almoço rápido — banitsa", m="banitsa bakery Sofia center", p=[
    "Lanche típico búlgaro: banitsa (massa folhada com queijo) com iogurte ou ayran, numa padaria do centro."]),
   dict(t="13h10–13h30", n="Catedral de Alexandre Nevsky", m="Alexander Nevsky Cathedral, Sofia",
    l=[("Horário oficial", "https://www.cathedral.bg/en/visit-us/")], p=[
    "O grande cartão-postal de Sofia: cúpulas douradas, nave monumental, mármores, iconóstase e pinturas murais. Hoje só a igreja; a cripta (Museu de Arte Cristã) fecha às segundas e fica para terça."]),
   dict(t="13h30–13h45", n="Basílica de Santa Sofia", m="Basilica of St. Sophia, 2 Paris Street, Sofia", p=[
    "Igreja do século VI, ligada à Serdica cristã. Hoje só a igreja; a necrópole subterrânea fecha às segundas e fica para terça."]),
   dict(t="13h50–14h", n="Igreja Russa de São Nicolau", m="Russian Church St. Nicholas, Sofia", p=[
    "Pequena igreja de 1914 com cúpulas douradas em estilo moscovita, no Boulevard Tsar Osvoboditel."]),
   dict(t="14h05–14h25", n="Rotunda de São Jorge", m="Rotunda of St. George, Sofia", p=[
    "No pátio da Presidência, a construção circular de tijolos do início do século IV, época de Constantino. Entrar e olhar a cúpula, com camadas de pinturas de vários séculos."]),
   dict(t="14h25–14h40", n="Largo e ruínas de Sérdica ao ar livre", m="Largo Serdica, Sofia", p=[
    "Caminhar entre os vestígios romanos no próprio centro, ao ar livre e grátis, inclusive na estação de metrô Serdika. A exposição coberta, com o mosaico de Félix, fecha às segundas e fica para terça."]),
   dict(t="14h40–14h50", n="Mesquita Banya Bashi e Banhos Minerais", m="Banya Bashi Mosque, Sofia", p=[
    "A mesquita otomana de 1576 e, ao lado, o prédio dos Banhos Minerais Centrais, com fontes públicas de água mineral quente em frente."]),
   dict(k="move", t="14h55–15h20", n="Carro até Boyana", m="Boyana Church, Sofia", p=[
    "Cerca de 25 minutos, no pé da montanha Vitosha."]),
   dict(t="15h20–15h50", n="Igreja de Boyana", m="Boyana Church, Sofia",
    l=[("Horário oficial", "https://historymuseum.org/boyana-church/")], p=[
    "Patrimônio da UNESCO. Pequena por fora, guarda um dos interiores medievais mais importantes da Bulgária. Nos afrescos de 1259, reparar nos rostos, roupas e joias dos doadores, Kaloyan e Desislava.",
    "Inverno: todos os dias, 9h–17h30. Entram até 9 pessoas por vez, por cerca de 10 minutos."]),
   dict(t="15h55–17h45", n="Museu Nacional de História", m="National Historical Museum, Sofia",
    l=[("Horários e preços", "https://historymuseum.org/prices-and-working-time/")], p=[
    "A 5 minutos de Boyana, na antiga residência governamental. Prioridade para a ourivesaria trácia, antes de Kazanlak. Confirmar se o tesouro de Panagyurishte original estará exposto em janeiro, porque ele costuma viajar para exposições.",
    "Abre todos os dias, inclusive segunda: no inverno, 9h30–18h, bilheteria até 17h15."]),
   dict(t="18h15–20h", n="Boulevard Vitosha — lojas e presentes", m="Vitosha Boulevard, Sofia",
    l=[("Top Gifts no mapa", maps("Top Gifts, Vitosha Blvd 28, Sofia")),
       ("Gifted no mapa", maps("Gifted, Ivan Denkoglu St 24, Sofia")),
       ("Kiwi & Ceramics no mapa", maps("Kiwi & Ceramics, William Gladstone St 46, Sofia"))], p=[
    "A principal rua de pedestres e compras do centro. Para presentes búlgaros, procurar cerâmicas tradicionais, pequenos objetos artesanais, livros e cartões ilustrados, cosméticos de rosas e doces de rosa.",
    "Lojas para salvar no Maps: Top Gifts — Vitosha Blvd. 28; Gifted — Ivan Denkoglu St. 24; Kiwi & Ceramics — William Gladstone St. 46."]),
   dict(t="20h15", n="Jantar — OPA Greek Restaurant", m="OPA Greek Restaurant, Vitosha Blvd 21, Sofia", p=[
    "Restaurante grego no próprio calçadão, no Hotel Les Fleurs.",
    "Local: Vitosha Blvd 21, Sofia."]),
  ]),
 dict(id="dia2", n=2, wd="Terça", date="5/1", place="Sofia",
  title="Arqueologia, cristianismo primitivo e arte socialista",
  route=route(["National Archaeological Institute with Museum, Sofia", "Largo Serdica, Sofia",
               "Basilica of St. Sophia, Sofia", "Alexander Nevsky Cathedral, Sofia",
               "Knyazheska Garden, Sofia", "Museum of Socialist Art, Sofia"], "walking"),
  intro=["Dia dos lugares que fecham às segundas, quase todos a pé no centro. Só o Museu de Arte Socialista pede carro ou táxi."],
  walk="Pernoite em Sofia.",
  items=[
   dict(t="10h–12h", n="Museu Arqueológico Nacional", m="National Archaeological Institute with Museum, Sofia",
    l=[("Horários e ingressos", "https://naim.bg/en/content/category/300/80/")], p=[
    "O museu com mais tempo reservado. Começar pela Pré-História, com as figuras de argila do Calcolítico balcânico, e seguir pelas coleções trácias e romanas. Procurar o anúncio em pedra que convidava os habitantes de Sérdica para os jogos de gladiadores.",
    "Inverno: 10h–17h, fecha às segundas; adulto 6 euros."]),
   dict(t="12h05–12h35", n="Exposição de Sérdica", m="Ancient Serdica Complex, Sofia", p=[
    "Na área do Largo, a poucos passos do museu. Casas romanas com banhos e aquecimento privativos e o mosaico de Félix.",
    "Abre de terça a domingo (horário a confirmar)."]),
   dict(t="12h45–13h45", n="Almoço no centro", m="restaurants Sofia center", p=[]),
   dict(t="13h55–14h35", n="Necrópole da Basílica de Santa Sofia", m="Basilica of St. Sophia, 2 Paris Street, Sofia", p=[
    "Para o interesse pelo cristianismo primitivo, talvez a visita mais especial do dia. Sob a basílica estão as fundações de três igrejas anteriores e uma necrópole com sepulturas dos séculos III a V. Procurar a inscrição no túmulo de Honório, identificado como servo de Deus.",
    "Abre de terça a domingo, por volta das 9h às 17h no inverno (confirmar)."]),
   dict(t="14h40–15h25", n="Cripta da Nevsky — Museu de Arte Cristã", m="Museum of Christian Art, Alexander Nevsky Crypt, Sofia",
    l=[("Página oficial", "https://nationalgallery.bg/visiting/museum-of-christian-art/")], p=[
    "Do outro lado da praça. Ícones búlgaros, fragmentos de afrescos, manuscritos e objetos litúrgicos, inclusive peças de mosteiros como Rila.",
    "Terça a domingo, 10h–18h, fecha às segundas; adulto 10 euros."]),
   dict(t="15h35–15h45", n="Jardim Knyazheska — local do Monumento ao Exército Soviético", m="Knyazheska Garden, Sofia", p=[
    "Parada rápida a caminho do Museu de Arte Socialista. O monumento foi desmontado em dezembro de 2023 e as estátuas foram para um depósito, então hoje não se vê o conjunto. No jardim ficou o local do antigo monumento."]),
   dict(k="move", t="15h45–16h", n="Carro ou táxi até o Museu de Arte Socialista", m="Museum of Socialist Art, Lachezar Stanchev 7, Sofia", p=[
    "Cerca de 15 minutos, no bairro de Iztok."]),
   dict(t="16h–17h30", n="Museu de Arte Socialista", m="Museum of Socialist Art, Lachezar Stanchev 7, Sofia",
    l=[("Página oficial", "https://nationalgallery.bg/visiting/museum-of-socialist-period/")], p=[
    "Jardim com mais de 70 esculturas da era comunista (Lênin, Dimitrov e outros), a grande estrela vermelha da antiga sede do Partido e uma sala com filmes de propaganda.",
    "Terça a domingo, 10h–18h, bilheteria até 17h30; adulto 8 euros."]),
   dict(t="18h–19h30", n="Tempo livre ou mais lojas", m="Central Market Hall, Sofia", p=[
    "Descanso no hotel ou lojas no Mercado Central (Tsentralni Hali) e nas ruas Graf Ignatiev e Tsar Shishman."]),
   dict(t="20h", n="Jantar com show folclórico", m="Chevermeto restaurant Sofia", p=[
    "Jantar com música e dança folclórica búlgara ao vivo. O Chevermeto é o mais conhecido; confirmar se há show na terça e reservar mesa."]),
  ]),
 dict(id="dia3", n=3, wd="Quarta", date="6/1", place="Rila → Plovdiv",
  title="Mosteiro de Rila e chegada a Plovdiv",
  route=route(["Sofia", "Rila Monastery", "Dzhumaya Square, Plovdiv"], "driving"),
  intro=[],
  walk="Observação: 6 de janeiro é a Epifania ortodoxa. Aguarda-se confirmação de abertura dos museus do mosteiro; horários de estrada são estimados. Pernoite em Plovdiv.",
  items=[
   dict(k="move", t="8h–10h", n="Viagem de Sofia ao Mosteiro de Rila", m="Rila Monastery", p=[
    "Aproximadamente. Prever margem adicional para clima e estrada."]),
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
 ("4/1", "Pedir ao hotel de Sofia check-in antes do horário habitual.", "dia1"),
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
