# stories.py — verified story set for Friday 4 December 2026.
# Every fact checked against two wire sources. Dating discipline:
# Thursday/Wednesday stories carry their date in the line and sit in
# DATE CHECK; Friday's own outcomes lead. Leaders' errors not
# repeated: EU EUR112bn study and England flu figures were published
# Thu 3 Dec; the Nyala aid-house strike was Thu 02:00; Gonzalez
# landed Thu night local = Fri 01:28 UTC; Woolworths' 14M is records
# HELD, not confirmed affected; Kyiv mourned 13 while prosecutors
# raised the two-day toll to 14 on Friday morning.

KICKER = ("Kyiv mourns as toll rises to 14 · Papua toll 62 · US "
          "payrolls fall 6,000 · KOSPI plunges 5% · Bolton jailed 6 months")

STATS = [
    ("62", "dead in Papua unrest\n64 incl. Kendari"),
    ("14", "Kyiv two-day toll\n13 mourned Friday"),
    ("-6,000", "US Nov payrolls\n+90k was expected"),
    ("-5.01%", "KOSPI close\nsidecar triggered"),
    ("6.00%", "RBI repo rate\nafter +50 bp hike"),
    ("41.7C", "Sydney airport peak\ntotal fire ban"),
]

TIMELINE = [
    ("01:28", "Gonzalez lands"),
    ("DAWN", "Kim home"),
    ("04:30", "RBI +50 bp"),
    ("06:30", "KOSPI -5%"),
    ("12:55", "CHORUS lifts off"),
    ("13:30", "US jobs -6k"),
    ("14:00", "Chess G9 drawn"),
    ("19:30", "Bayern 1-0"),
    ("20:17", "NROL scrubbed"),
    ("21:00", "US close -1.5%"),
]

HEROES = [
    dict(n=1, place="KYIV", region="EUROPE", field="War", cert="CONFIRMED",
         scene="kyiv", banner="TOLL NOW 14",
         headline="Kyiv mourns 13; prosecutors raise toll to 14",
         dek="Day of Mourning Friday for 13 killed 2-3 Dec; prosecutors "
             "raise toll to 14 dead, 88 hurt.",
         why="WHY IT MATTERS: city air defences strained.",
         src="KYIV PROSECUTOR - REUTERS - AP"),
    dict(n=2, place="WAMENA, PAPUA", region="SE ASIA", field="Unrest",
         cert="OFFICIAL", scene="village", banner="62 DEAD - 11,111 FLED",
         headline="Papua unrest toll rises to 62 dead",
         dek="Police Friday: 62 dead, 39 in Wamena; 69 hurt, 11,111 "
             "displaced. Total 64 with Kendari's 2.",
         why="WHY IT MATTERS: deadliest Papua violence in years.",
         src="POLRI - AP - REUTERS"),
    dict(n=3, place="WASHINGTON", region="N. AMERICA", field="Economy",
         cert="OFFICIAL", scene="market", banner="-6K VS +90K EXPECTED",
         headline="US payrolls fall 6,000 in November shock",
         dek="13:30 UTC: -6,000 vs +90,000 expected; jobless 4.0%. "
             "Sep-Oct revised down 78,000.",
         why="WHY IT MATTERS: complicates the Fed's rise.",
         src="BLS - REUTERS - AP"),
]

MEDIUMS = [
    dict(n=4, place="SEOUL", region="EAST ASIA", field="Markets",
         cert="CONFIRMED", scene="market", banner="-5.01% - SIDECAR",
         headline="KOSPI plunges 5.01% in AI chip rout",
         dek="Close 5,241.55 after topping 5,600; sidecars on both "
             "bourses as OpenAI miss hits chips.",
         src="KRX - JOONGANG - REUTERS"),
    dict(n=5, place="MUMBAI", region="SOUTH ASIA", field="Central bank",
         cert="OFFICIAL", scene="parliament", banner="6.00% - +50 BP",
         headline="RBI surprises with half-point hike to 6%",
         dek="04:30 UTC: 5.50% to 6.00%, biggest rise since 2022; "
             "Oct inflation 6.09%.",
         src="RBI - REUTERS"),
    dict(n=6, place="SYDNEY", region="OCEANIA", field="Courts/Cyber",
         cert="OFFICIAL", scene="court", banner="14M RECORDS HELD",
         headline="Woolworths loses in court, then hacked",
         dek="All 12 'Prices Dropped' tickets misleading; hours "
             "later hackers access ~14M-record database.",
         src="ACCC - AAP - REUTERS"),
    dict(n=7, place="PYONGYANG", region="EAST ASIA", field="Diplomacy",
         cert="OFFICIAL", scene="kim", banner="HOME AT DAWN FRI",
         headline="Kim Jong Un returns home from China",
         dek="KCNA: crossed home at dawn by train after Tianjin; "
             "ties at a 'new higher stage'.",
         src="KCNA - REUTERS - YONHAP"),
    dict(n=8, place="STRAIT OF HORMUZ", region="MIDDLE EAST", field="War",
         cert="CLAIM", scene="missile", banner="IRGC CLAIM - UNVERIFIED",
         headline="Iran claims 3 more tankers hit mines",
         dek="Guards: 3 mined Thu night, 2 turned back; none named, "
             "unverified. Brent fell to $90.73.",
         src="IRGC VIA REUTERS"),
    dict(n=9, place="CARACAS", region="LATIN AM.", field="Politics",
         cert="CONFIRMED", scene="plane", banner="01:28 UTC FRI",
         headline="Gonzalez ends 27 months of exile",
         dek="Landed Thu 21:16 local (Fri 01:28 UTC); Machado met "
             "him, crowds chant 'elections now'.",
         src="AP - EL PAIS"),
    dict(n=10, place="ROME", region="EUROPE", field="Labour",
         cert="CONFIRMED", scene="strike", banner="24-HOUR STRIKE",
         headline="General strike halts Italy's trains",
         dek="Rail, flights, schools stop over living costs; "
             "rallies in 11 cities.",
         src="REUTERS - ANSA"),
    dict(n=11, place="SYDNEY", region="OCEANIA", field="Weather",
         cert="CONFIRMED", scene="heat", banner="40-41C - FIRE BAN",
         headline="Sydney bakes past 40C under fire ban",
         dek="First major heatwave of summer peaks Friday: airport "
             "41.7C, city 40.3C, total fire bans across Greater "
             "Sydney. Cooler coast from Saturday.",
         src="BOM - REUTERS - ABC"),
    dict(n=12, place="PARIS", region="EUROPE", field="Security",
         cert="CONFIRMED", scene="ship", banner="~40 NATIONS",
         headline="Allies vow more shadow-fleet boardings",
         dek="~40 nations weigh 'reverse' fuel-ship ban; 19 sign "
             "to step up boardings.",
         src="REUTERS - GOV.UK"),
    dict(n=13, place="GENEVA", region="EUROPE", field="Chess",
         cert="CONFIRMED", scene="chess", banner="GAME 9 DRAWN - NEEDS 2 PTS",
         headline="Sindarov holds Gukesh 5.5-3.5 after Game 9 draw",
         dek="41 moves in 4h01: Sindarov lets a win slip.",
         src="FIDE - CHESS.COM"),
]

PINS = [
    (1, 30.5, 50.4), (2, 139.0, -4.0), (3, -77.0, 38.9), (4, 127.0, 37.6),
    (5, 72.9, 19.1), (6, 151.2, -33.9), (7, 125.8, 39.0), (8, 56.3, 26.6),
    (9, -66.9, 10.6), (10, 12.5, 41.9), (11, 150.7, -33.8), (12, 2.3, 48.9),
    (13, 6.1, 46.2),
]

MAP_NOTE = "Pins 1-13 match the drawn stories. Times UTC."

BRIEFS = [
    (14, "Greenbelt: ex-NSA chief John Bolton jailed 6 months, "
         "fined $2.25m for retaining classified notes; surrenders "
         "8 Feb - Reuters - AP"),
    (15, "Space 12:55 UTC: Falcon 9 lifts Canada's CHORUS radar "
         "pair from Cape Canaveral; booster lands - SpaceX"),
    (16, "Space: Falcon 9 NROL-132 spy-satellite launch scrubbed "
         "Friday, retargeted Sat 19:48 UTC - SpaceX"),
    (17, "Banjul: campaign silence Friday; Gambia votes Saturday, "
         "Barrow seeks a third term vs Darboe - AFP"),
    (18, "Abu Dhabi F1: Norris tops FP2 (1:25.178) ahead of "
         "Verstappen; Red Bull-McLaren tied for third - Autosport"),
    (19, "Gaza: hospitals stop making oxygen Fri after fuel "
         "halted 2 Dec; camps 'disaster zones' - UN - AP"),
    (20, "Nyala (Thu 02:00): drone hits CARE/UN guesthouse, staff "
         "unhurt; Guterres condemns Friday - UN"),
    (21, "Europe (Thu study): summer extremes cost EU EUR112bn in "
         "2026, EUR304bn by 2030 - Nature - WSJ"),
    (22, "England (Thu figures): record early flu, 3,834 patients "
         "a day in beds last week - NHS"),
    (23, "Jerusalem at dusk: first Hanukkah candle lit Friday "
         "evening - wires"),
    (24, "Markets Fri: Nikkei -2.70%; US close S&P -1.47% to "
         "7,297, Nasdaq -2.37%, chips -6.4% on Nvidia filing "
         "delay - Reuters"),
    (25, "Seoul: Samsung -6.07%, SK hynix -6.28%; foreigners "
         "sell 957.9bn won - KRX"),
    (26, "Mumbai: RBI raises FY27 growth view as Oct inflation "
         "hits 6.1%; SDF 5.75%, MSF 6.25% - RBI"),
    (27, "Phoenix: TSMC breaks ground on 5th Arizona fab phase; "
         "CEO Wei: 'no more wafers to share' amid tool shortages "
         "- CNBC"),
    (28, "Kyiv: Germany orders urgent IRIS-T missiles; Zelenskiy "
         "flags stalled US interceptor package - wires"),
    (29, "Fujairah 11:00 UTC: tanker engine fire, crew hurt, "
         "cause unconfirmed - UKMTO; Wed Glasgow hit verified"),
    (30, "Canada: +23,900 jobs in Nov, jobless 6.4% - first gain "
         "since July, beats forecasts - Reuters"),
    (31, "Rome: La Scala workers join strike; Milan metro stops "
         "08:45-15:00 and from 18:00 - ANSA"),
    (32, "Australia: heat dome pushes 45-46C inland at Birdsville, "
         "Marree, Oodnadatta - BOM"),
    (33, "Paris: EU has blacklisted ~650-670 shadow-fleet ships; "
         "France boarded six since Sep 2025 - Reuters"),
    (34, "Munich 19:30 UTC: Bayern beat Paderborn 1-0, Olise "
         "11'; nine-man absentee list, top overnight - Bundesliga"),
    (35, "Washington: Nov wages +0.2% to $38.10; health care adds "
         "17k jobs, transport loses 13k - BLS"),
    (36, "Kendari: false '18 students dead' claim fuelled Papua "
         "riots, police say - Polri"),
]

DATE_CHECK = (
    "X Kyiv 24-25 toll: Wed 2 Dec. X Thu Obolon strike: 5 dead. "
    "X EU EUR112bn study + England flu: Thu 3 Dec. "
    "X Nyala strike: Thu 02:00. X Gonzalez: Thu local = Fri UTC. "
    "X Nepal 3,915 + Clipper flyby: Thu. "
    "X Huang hearing + India 177-65: Thu. X Sri Lanka 355: 2025. "
    "X NROL-132 + Gambia vote: Sat 5 Dec."
)
