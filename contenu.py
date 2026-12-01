"""Contenu du site « La norme et le réel ».  Tout le texte modifiable est ici, en français (fr) et en anglais (en).
Pour ajouter une étude : copier un bloc de PUBLICATIONS, déposer le PDF dans telechargements/, puis lancer build.py."""

SITE = "https://hafidboutchakkoucht.crossborders.ngo"
SITE_TITLE = {"fr": "La norme et le réel", "en": "Norm and Reality"}
AUTHOR = "Hafid Boutchakkoucht"
ORCID = "0009-0007-3785-5570"
EMAIL = "hafidboutchakkoucht@gmail.com"
MAIN_SITE = "https://www.crossborders.ngo"

BIO = {
    "fr": "Chercheur en droit pénal comparé et sciences criminelles, Hafid Boutchakkoucht travaille sur ce que les frontières font au droit et sur ce que les programmes politiques deviennent lorsqu’il faut les exécuter. Il est le fondateur et le président de l’association Cross Borders, qui conduit des projets européens de mobilité et d’inclusion.",
    "en": "A researcher in comparative criminal law and criminal sciences, Hafid Boutchakkoucht studies what borders do to law, and what political programmes become when they have to be implemented. He is the founder and president of Cross Borders, a non-profit running European mobility and inclusion projects.",
}

AXES = [
    {"fr": ("Droit pénal comparé et sciences criminelles", "Souveraineté territoriale, criminalités transnationales, espace pénal européen et jurisprudence de la Cour européenne des droits de l’homme."),
     "en": ("Comparative criminal law and criminal sciences", "Territorial sovereignty, transnational crime, the European criminal law area and the case law of the European Court of Human Rights.")},
    {"fr": ("Politiques publiques et mise en œuvre", "Faisabilité des programmes de gouvernement, gouvernance de coalition, finances publiques et architecture d’exécution."),
     "en": ("Public policy and implementation", "Feasibility of government programmes, coalition governance, public finance and delivery architecture.")},
]

# Thèmes de la bibliothèque (filtres)
TOPICS = {
    "droit": {"fr": "Droit pénal", "en": "Criminal law"},
    "politiques": {"fr": "Politiques publiques", "en": "Public policy"},
    "jeunesses": {"fr": "Jeunesses", "en": "Youth"},
    "science": {"fr": "Science politique", "en": "Political science"},
}

PUBLICATIONS = [
    {'slug': 'juger-la-generation-z',
     'topic': 'droit',
     'year': '2026',
     'date': '2026-12-01',
     'pages': 25,
     'pdf': 'boutchakkoucht-2026-juger-la-generation-z.pdf',
     'lang_note': {'fr': 'Texte en français', 'en': 'Full text in French'},
     'date_txt': {'fr': '1er décembre 2026', 'en': '1 December 2026'},
     'type': {'fr': 'Étude de droit pénal comparé', 'en': 'Comparative criminal law study'},
     'title': {'fr': 'Juger la génération Z', 'en': 'Judging Generation Z'},
     'subtitle': {'fr': 'La réponse pénale aux mobilisations de 2025 au Maroc, au Kenya, au Népal et à Madagascar',
                  'en': 'The criminal justice response to the 2025 protests in Morocco, Kenya, Nepal and Madagascar'},
     'strap': {'fr': 'Droit pénal comparé, sociologie de la répression et justice politique', 'en': 'Comparative criminal law, sociology of repression and political justice'},
     'abstract': {'fr': 'Entre juin et octobre 2025, des mobilisations se réclamant de la « génération Z » ont secoué le Kenya, le Népal, Madagascar et le Maroc. Nées en ligne, dépourvues de dirigeants '
                        'reconnus et centrées sur les services publics, elles présentaient une forme comparable ; les réponses pénales qu’elles ont suscitées ont pourtant profondément divergé. Cette '
                        'étude en examine les formes juridiques : qualifications retenues, procédures suivies, peines prononcées. Combinant la méthode fonctionnelle du droit comparé et la méthode de la '
                        'différence, sur un corpus couvrant la période de juin 2025 à novembre 2026, elle dégage quatre idéaux-types : l’absorption judiciaire de masse (Maroc), l’exceptionnalisation '
                        'antiterroriste (Kenya), l’inversion partielle de la charge pénale (Népal) et la confiscation de la justice par le pouvoir militaire (Madagascar). Deux cas de contrôle, les '
                        'Philippines et le Pérou, conduisent à y ajouter une troisième dimension, l’intensité de la réponse.',
                  'en': 'Between June and October 2025, protests claiming the “Gen Z” label swept Kenya, Nepal, Madagascar and Morocco. Born online, leaderless and focused on public services, they '
                        'shared a common form, yet the criminal responses they triggered diverged sharply. This study examines the legal forms of that response: the offences charged, the procedures '
                        'followed and the sentences imposed. Combining functional comparative law with the method of difference, on a corpus running from June 2025 to November 2026, it identifies four '
                        'ideal types: mass judicial absorption (Morocco), counter-terrorism exceptionalisation (Kenya), partial inversion of criminal accountability (Nepal) and the confiscation of '
                        'justice by military power (Madagascar). Two control cases, the Philippines and Peru, call for a third dimension: the intensity of the response.'},
     'comment': {'fr': 'Cette étude déplace le regard de la rue vers le prétoire. Là où l’on a surtout compté les morts et les arrestations, elle examine les qualifications, les procédures et les '
                       'peines, et montre qu’à forme de mobilisation égale, c’est l’autorité qui contrôle les poursuites qui fait la différence. Son point de départ en donne la mesure : un jugement '
                       'rendu à Casablanca où la peine coïncide exactement avec la détention déjà purgée.',
                 'en': 'This study shifts the focus from the street to the courtroom. Where most accounts have counted deaths and arrests, it examines charges, procedures and sentences, and shows that '
                       'for protests of similar form, what makes the difference is the authority that controls prosecutions. Its starting point sets the tone: a Casablanca judgment in which the sentence '
                       'exactly matched the time already spent in pre-trial detention.'},
     'points': {'fr': ['Au Maroc, 2 480 personnes ont été présentées au parquet après les manifestations de GenZ 212, sur le fondement du droit commun de l’ordre public : rébellion, outrage, '
                       'attroupement armé, incitation.',
                       'Au Kenya, l’État a mobilisé la loi antiterroriste contre des manifestants, avant que le parquet et certains juges ne freinent ces poursuites.',
                       'Au Népal, la chute du gouvernement a tourné une partie des poursuites vers l’ancien Premier ministre ; à Madagascar, le pouvoir militaire issu de la crise a poursuivi les '
                       'militants eux-mêmes.',
                       'Faute de meneurs identifiables, les États reconstruisent des responsables par l’incitation, le complot ou la facilitation du terrorisme : c’est la « recherche du chef absent ».'],
                'en': ['In Morocco, 2,480 people were brought before prosecutors after the GenZ 212 protests, under ordinary public-order law: rebellion, contempt, armed gathering, incitement.',
                       'In Kenya, the State used counter-terrorism law against protesters, before prosecutors and some judges reined these cases in.',
                       'In Nepal, the fall of the government turned part of the prosecutions towards the former prime minister; in Madagascar, the military power born of the crisis prosecuted the '
                       'activists themselves.',
                       'Lacking identifiable leaders, states reconstruct responsibility through incitement, conspiracy or terrorism-facilitation charges: the “search for the absent leader”.']},
     'readers': {'fr': 'Chercheurs en droit pénal, en science politique et en sociologie des mobilisations, magistrats et avocats, journalistes, organisations de défense des droits humains et décideurs '
                       'publics.',
                 'en': 'Researchers in criminal law, political science and the sociology of protest, judges and lawyers, journalists, human rights organisations and policy-makers.'},
     'figures': [('2480', {'fr': 'personnes présentées au parquet au Maroc après GenZ 212', 'en': 'people brought before prosecutors in Morocco after GenZ 212'}),
                 ('8', {'fr': 'mois ferme, soit la durée exacte de la détention déjà purgée, Casablanca, juin 2026', 'en': 'months in prison, exactly the time already served, Casablanca, June 2026'}),
                 ('6', {'fr': 'pays étudiés : quatre cas principaux et deux cas de contrôle', 'en': 'countries studied: four main cases and two control cases'}),
                 ('75', {'fr': 'sources numérotées', 'en': 'numbered sources'})],
     'outline': {'fr': ['Introduction',
                        'Cadre théorique et méthodologie',
                        'Quatre mobilisations, une même grammaire',
                        'Les qualifications pénales mobilisées',
                        'Le temps et la mesure de la sanction',
                        'Typologie exploratoire : quatre idéaux-types et deux cas de contrôle',
                        'Conclusion',
                        'Bibliographie'],
                 'en': ['Introduction',
                        'Theoretical framework and method',
                        'Four mobilisations, one grammar',
                        'The criminal charges used',
                        'Time and the measure of punishment',
                        'Exploratory typology: four ideal types and two control cases',
                        'Conclusion',
                        'Bibliography']},
     'keywords': {'fr': ['génération Z', 'GenZ 212', 'droit pénal comparé', 'liberté de réunion', 'justice politique', 'détention provisoire', 'Maroc', 'Kenya', 'Népal', 'Madagascar'],
                  'en': ['Generation Z', 'GenZ 212', 'comparative criminal law', 'freedom of assembly', 'political justice', 'pre-trial detention', 'Morocco', 'Kenya', 'Nepal', 'Madagascar']},
     'cite_title': 'Juger la génération Z. La réponse pénale aux mobilisations de 2025 au Maroc, au Kenya, au Népal et à Madagascar',
     'cite_tail': {'fr': 'Étude de droit pénal comparé, 1er décembre 2026.', 'en': 'Comparative criminal law study, 1 December 2026.'}},
    {
        "slug": "france-2027", "topic": "science", "year": "2026", "date": "2026-11-17", "pages": 20,
        "pdf": "boutchakkoucht-2026-france-2027.pdf", "poster": "assets/affiches/france-2027-{lang}.jpg",
        "lang_note": {"fr": "Texte en français", "en": "Full text in French"},
        "date_txt": {"fr": "17 novembre 2026", "en": "17 November 2026"},
        "type": {"fr": "Étude de science politique et de prospective", "en": "Political science and foresight study"},
        "title": {"fr": "France 2027", "en": "France 2027"},
        "subtitle": {"fr": "L’élection présidentielle qui peut redessiner l’avenir de la France et de l’Europe", "en": "The presidential election that could reshape the future of France and Europe"},
        "strap": {"fr": "Science politique comparée, sociologie électorale et prospective stratégique", "en": "Comparative political science, electoral sociology and strategic foresight"},
        "abstract": {
            "fr": "Cette étude analyse l’élection présidentielle française des 18 avril et 2 mai 2027 à partir d’une thèse : le scrutin ne se jouera pas sur la question « qui promet le plus », mais sur la question « qui peut gouverner ». Arrêtée au 17 novembre 2026, elle cartographie les forces en présence, montre que le Parti socialiste a choisi d’être un acteur autonome sans candidat propre, compare les orientations des programmes et mesure les contraintes que le prochain président ne choisira pas : une dette publique de 119 % du PIB, un Parlement fragmenté et une guerre aux portes de l’Union. Elle propose cinq scénarios, une matrice des variables décisives et une lecture des conséquences pour l’Europe, les États-Unis et le Maroc.",
            "en": "This study analyses the French presidential election of 18 April and 2 May 2027 around one thesis: the vote will not turn on who promises the most, but on who is able to govern. With data as of 17 November 2026, it maps the political forces, shows that the Socialist Party chose to remain an autonomous actor without its own candidate, compares the parties’ programmatic orientations and measures the constraints the next president will not choose: public debt at 119% of GDP, a fragmented Parliament and a war on the Union’s doorstep. It sets out five scenarios, a matrix of decisive variables and the implications for Europe, the United States and Morocco."},
        "comment": {
            "fr": "Cette étude ne cherche pas à désigner un vainqueur. Elle déplace la question : de la compétition entre promesses vers la capacité à gouverner. Elle confronte les sondages, les données de l’Insee et les positions publiques des candidats aux grandes théories des systèmes de partis, de Duverger à Peter Mair.",
            "en": "This study does not try to name a winner. It shifts the question from a contest of promises to the capacity to govern. It confronts polls, official statistics and the candidates’ public positions with the major theories of party systems, from Duverger to Peter Mair."},
        "points": {
            "fr": ["Le Rassemblement national domine le premier tour, entre 30 et 37 % des intentions de vote, mais doit encore gagner près de vingt points pour l’emporter au second.",
                   "La décision de la Cour de cassation sur l’éligibilité de Marine Le Pen est attendue au plus tard début avril 2027, quelques jours avant le premier tour.",
                   "Le Parti socialiste a confié la candidature à Raphaël Glucksmann ; il reste une machine électorale, un négociateur du projet et un arbitre du second tour.",
                   "L’Ukraine est la ligne de partage stratégique de la campagne : un changement de cap français pèserait sur la cohésion européenne et sur la relation transatlantique."],
            "en": ["The National Rally leads the first round with 30 to 37% of voting intentions, but still needs to gain nearly twenty points to win the run-off.",
                   "The Court of Cassation’s ruling on Marine Le Pen’s eligibility is expected by early April 2027 at the latest, days before the first round.",
                   "The Socialist Party handed the candidacy to Raphaël Glucksmann; it remains an electoral machine, a negotiator of the platform and an arbiter of the run-off.",
                   "Ukraine is the campaign’s strategic dividing line: a change of course in France would weigh on European cohesion and on the transatlantic relationship."]},
        "readers": {"fr": "Décideurs publics, diplomates, journalistes politiques, chercheurs et étudiants en science politique et en relations internationales.",
                    "en": "Policymakers, diplomats, political journalists, researchers and students in political science and international relations."},
        "figures": [("30–37 %", {"fr": "intentions de vote pour le Rassemblement national au premier tour, début novembre 2026", "en": "first-round voting intentions for the National Rally, early November 2026"}),
                    ("119 %", {"fr": "dette publique rapportée au PIB, fin juin 2026", "en": "public debt as a share of GDP, end of June 2026"}),
                    ("5", {"fr": "scénarios à l’horizon de mai 2027", "en": "scenarios up to May 2027"}),
                    ("30", {"fr": "sources numérotées", "en": "numbered sources"})],
        "outline": {
            "fr": ["Résumé exécutif", "Cadre institutionnel : une élection sans sortant, sous double contrainte", "Cartographie des forces au 17 novembre 2026", "Le Parti socialiste : un acteur autonome sans candidat propre", "Les programmes : six visions de l’État, six contradictions", "L’état réel du pays : finances publiques, chômage, inflation", "Europe, Ukraine, sécurité : deux doctrines de puissance", "Rapports de force : sondages et équation du second tour", "Cinq scénarios et leurs déclencheurs", "Cadre théorique : Duverger, Sartori, Lipset et Rokkan, Mair", "Conséquences pour l’Europe, les États-Unis et le Maroc", "Conclusion et limites"],
            "en": ["Executive summary", "Institutional framework: an election without an incumbent, under a double constraint", "Map of political forces as of 17 November 2026", "The Socialist Party: an autonomous actor without its own candidate", "Platforms: six visions of the State, six contradictions", "The real state of the country: public finances, unemployment, inflation", "Europe, Ukraine, security: two doctrines of power", "Balance of power: polls and the run-off equation", "Five scenarios and their triggers", "Theoretical framework: Duverger, Sartori, Lipset and Rokkan, Mair", "Implications for Europe, the United States and Morocco", "Conclusion and limitations"]},
        "keywords": {"fr": ["France", "élection présidentielle 2027", "systèmes de partis", "sociologie électorale", "prospective", "Europe", "Ukraine", "finances publiques"],
                     "en": ["France", "2027 presidential election", "party systems", "electoral sociology", "foresight", "Europe", "Ukraine", "public finances"]},
        "cite_title": "France 2027 : l’élection présidentielle qui peut redessiner l’avenir de la France et de l’Europe",
        "cite_tail": {"fr": "Étude de science politique et de prospective, 17 novembre 2026.", "en": "Political science and foresight study, 17 November 2026."},
    },
    {
        "slug": "partir-rester-se-faire-entendre", "topic": "jeunesses", "year": "2026", "date": "2026-11-15", "pages": 19,
        "pdf": "boutchakkoucht-2026-partir-rester-se-faire-entendre.pdf", "lang_note": {"fr": "Texte en français", "en": "Full text in French"},
        "date_txt": {"fr": "15 novembre 2026", "en": "15 November 2026"},
        "type": {"fr": "Étude de cadrage scientifique", "en": "Scientific scoping study"},
        "title": {"fr": "Partir, rester ou se faire entendre", "en": "Leave, Stay or Be Heard"},
        "subtitle": {"fr": "Jeunesses marocaines entre mobilité et mobilisation, Maroc — Europe, 2011–2026", "en": "Moroccan youth between mobility and mobilisation, Morocco — Europe, 2011–2026"},
        "strap": {"fr": "Sociologie des migrations, sociologie des mobilisations et économie politique de la défection", "en": "Sociology of migration, sociology of mobilisation and the political economy of exit"},
        "abstract": {
            "fr": "La jeunesse marocaine dispose de trois réponses à un horizon jugé bouché : partir, se faire entendre ou se retirer. Les années 2025 et 2026 ont rendu ces trois réponses visibles en même temps : une intention d’émigrer en hausse, la mobilisation GenZ 212, puis la participation électorale la plus faible depuis 2007. Cette étude les analyse comme les trois faces d’un même rapport à l’avenir. Elle établit l’état des connaissances à partir des sources institutionnelles les plus récentes, propose un modèle articulant la théorie des aspirations et capacités migratoires et la triade exit–voice–loyalty d’Albert O. Hirschman, formule huit hypothèses testables et décrit le dispositif d’enquête comparative Maroc–Europe destiné à les éprouver.",
            "en": "Moroccan youth have three possible responses to a future they see as blocked: leave, speak up or withdraw. In 2025 and 2026 all three became visible at once: a rising intention to emigrate, the GenZ 212 mobilisation and the lowest electoral turnout since 2007. This study treats them as three sides of the same relationship to the future. It reviews the latest institutional evidence, proposes a model combining the aspirations–capabilities theory of migration with Albert O. Hirschman’s exit–voice–loyalty framework, sets out eight testable hypotheses and describes the comparative Morocco–Europe survey designed to test them."},
        "comment": {
            "fr": "Cette étude refuse de traiter séparément ceux qui partent et ceux qui protestent. Elle part d’une intuition d’Albert O. Hirschman : la défection et la prise de parole peuvent se renforcer au lieu de s’exclure. Appliquée aux jeunes Marocains de 2025–2026, cette grille éclaire à la fois l’envie de partir, la mobilisation GenZ 212 et le recul de la participation électorale.",
            "en": "This study refuses to treat those who leave and those who protest as separate groups. It starts from an insight by Albert O. Hirschman: exit and voice can reinforce rather than exclude each other. Applied to young Moroccans in 2025–2026, this lens sheds light on the wish to leave, the GenZ 212 mobilisation and falling electoral turnout alike."},
        "points": {
            "fr": ["Au troisième trimestre 2026, le chômage des 15–24 ans atteint 30,5 %, près de trois fois la moyenne nationale ; 2,9 millions de jeunes de 15 à 29 ans ne sont ni en emploi, ni en études, ni en formation.",
                   "64 % des 18–35 ans ont envisagé d’émigrer, dont 28 % « beaucoup » ; l’Europe reste la destination préférée.",
                   "GenZ 212 a placé la santé, l’éducation et la lutte contre la corruption au cœur des revendications ; la participation aux législatives de 2026 est pourtant tombée à 38,08 %.",
                   "Un modèle à quatre profils (partir, s’engager, les deux, ni l’un ni l’autre), huit hypothèses testables et une enquête comparative Maroc–Europe auprès des 18–35 ans."],
            "en": ["In the third quarter of 2026, unemployment among 15–24-year-olds reached 30.5%, nearly three times the national average; 2.9 million people aged 15–29 are not in employment, education or training.",
                   "64% of 18–35-year-olds have considered emigrating, 28% “a lot”; Europe remains the preferred destination.",
                   "GenZ 212 put health, education and the fight against corruption at the heart of its demands; yet turnout in the 2026 legislative elections fell to 38.08%.",
                   "A four-profile model (leave, engage, both, neither), eight testable hypotheses and a comparative Morocco–Europe survey of 18–35-year-olds."]},
        "readers": {"fr": "Chercheurs en science politique, en sociologie et en études migratoires, décideurs publics, acteurs de la jeunesse et de la coopération euro-méditerranéenne.",
                    "en": "Researchers in political science, sociology and migration studies, policy-makers, youth organisations and actors in Euro-Mediterranean cooperation."},
        "figures": [("30,5 %", {"fr": "chômage des 15–24 ans au Maroc, 3e trimestre 2026", "en": "unemployment among 15–24-year-olds in Morocco, Q3 2026"}),
                    ("64 %", {"fr": "des 18–35 ans ont envisagé d’émigrer", "en": "of 18–35-year-olds have considered emigrating"}),
                    ("42", {"fr": "notes renvoyant aux sources", "en": "numbered source notes"}),
                    ("8", {"fr": "hypothèses testables", "en": "testable hypotheses"})],
        "outline": {
            "fr": ['Statut de l’étude et règles de preuve', 'Problématique et questions de recherche', 'Cadre conceptuel', 'État de l’art critique', 'Diagnostic : une jeunesse tenue à l’écart du travail', 'Aspirations migratoires', 'Mobilisations : GenZ 212 et les jeunesses européennes', 'L’Europe comme horizon', 'Les réponses publiques et leur réception', 'Modèle analytique et hypothèses', 'Dispositif d’enquête', 'Contributions et programme de publications', 'Recommandations aux décideurs', 'Limites et conditions de validité'],
            "en": ['Status of the study and rules of evidence', 'Research problem and questions', 'Conceptual framework', 'Critical literature review', 'Diagnosis: a youth kept away from work', 'Migration aspirations', 'Mobilisations: GenZ 212 and European youth', 'Europe as a horizon', 'Public responses and how they are received', 'Analytical model and hypotheses', 'Survey design', 'Contributions and publication plan', 'Recommendations for policy-makers', 'Limitations and conditions of validity']},
        "keywords": {"fr": ["jeunesse", "Maroc", "Europe", "migrations", "mobilisations", "GenZ 212", "Hirschman", "confiance institutionnelle", "participation électorale"],
                     "en": ["youth", "Morocco", "Europe", "migration", "mobilisation", "GenZ 212", "Hirschman", "institutional trust", "electoral turnout"]},
        "cite_title": "Partir, rester ou se faire entendre. Jeunesses marocaines entre mobilité et mobilisation, Maroc — Europe, 2011–2026",
        "cite_tail": {"fr": "Étude de cadrage scientifique, version 1.0, 15 novembre 2026.", "en": "Scientific scoping study, version 1.0, 15 November 2026."},
    },
    {
        "slug": "ingenierie-des-promesses", "topic": "politiques", "year": "2026", "date": "2026-10-02", "pages": 41,
        "pdf": "boutchakkoucht-2026-ingenierie-des-promesses.pdf", "lang_note": {"fr": "Texte en français", "en": "Full text in French"},
        "date_txt": {"fr": "2 octobre 2026", "en": "2 October 2026"},
        "type": {"fr": "Note d’analyse stratégique", "en": "Strategic policy note"},
        "title": {"fr": "De l’ingénierie des promesses à l’ingénierie de l’État", "en": "From the Engineering of Promises to the Engineering of the State"},
        "subtitle": {"fr": "La faisabilité du programme du Parti Authenticité et Modernité pour la législature 2027–2031", "en": "The feasibility of the Authenticity and Modernity Party’s programme for the 2027–2031 legislature"},
        "strap": {"fr": "Économie politique, gouvernance de coalition et théorie de la mise en œuvre des politiques publiques", "en": "Political economy, coalition governance and public policy implementation theory"},
        "abstract": {
            "fr": "La présente étude évalue la faisabilité du programme du Parti Authenticité et Modernité (PAM) pour la législature 2027–2031, à la lumière de la théorie de la mise en œuvre des politiques publiques (Pressman et Wildavsky, Lipsky, Tsebelis, Matland, Barber). En s’appuyant sur le programme officiel, sur le cadrage macroéconomique du projet de loi de finances 2027 et sur les séries du Haut-Commissariat au Plan, elle montre que le « dividende de croissance » de 300 milliards de dirhams suppose une croissance de référence de 1,3 % à 2 % seulement, et que l’objectif d’un million d’emplois nets repose sur une élasticité huit fois supérieure à celle observée en 2022–2025. Elle propose une architecture d’exécution et quatre scénarios à l’horizon 2031.",
            "en": "This study assesses the implementability of the Authenticity and Modernity Party’s (PAM) 2027–2031 programme in Morocco through the lens of implementation theory. Drawing on the party’s official programme, the 2027 budget framework and High Commission for Planning data, it finds that the claimed MAD 300 billion growth dividend implies a counterfactual growth rate of only 1.3–2%, and that the one-million-net-jobs target assumes an employment elasticity eight times higher than observed in 2022–2025. It proposes a delivery architecture and four scenarios for 2031."},
        "comment": {
            "fr": "Cette note ne juge pas le programme sur ses intentions mais sur sa capacité à être exécuté. Sa thèse tient en une formule, le « paradoxe du mandat étroit et du programme large » : un programme conçu pour une majorité absolue devra être mis en œuvre par une coalition, avec un mandat électoral restreint et un premier budget préparé par le gouvernement sortant.",
            "en": "This note does not judge the programme on its intentions but on its capacity to be delivered. Its thesis fits in one phrase, the “paradox of the narrow mandate and the broad programme”: a programme designed for an absolute majority will have to be implemented by a coalition, on a limited electoral mandate and with a first budget prepared by the outgoing government."},
        "points": {
            "fr": ["Le coût annuel du programme (70 milliards de dirhams) dépasse à lui seul le déficit autorisé : chaque dépense nouvelle suppose une ressource nouvelle.",
                   "Le « dividende de croissance » de 300 milliards n’est atteint que si l’on suppose une économie quasi stagnante sans le programme.",
                   "L’objectif d’un million d’emplois repose sur une élasticité huit fois supérieure à celle que les chiffres du programme font eux-mêmes apparaître pour 2022–2025.",
                   "Tout se joue dans les cent premiers jours : un pacte de majorité conçu comme un contrat d’exécution, une annexe financière publique en trois scénarios, et une unité de mise en œuvre resserrée sur dix engagements."],
            "en": ["The programme’s annual cost (MAD 70 billion) alone exceeds the authorised deficit: every new expense requires a new resource.",
                   "The MAD 300 billion “growth dividend” is only reached if one assumes a near-stagnant economy without the programme.",
                   "The one-million-jobs target relies on an elasticity eight times higher than the one the programme’s own figures show for 2022–2025.",
                   "Everything is decided in the first hundred days: a majority pact designed as a delivery contract, a public financial annex in three scenarios, and a delivery unit focused on ten commitments."]},
        "readers": {"fr": "Décideurs publics, journalistes économiques, chercheurs en politiques publiques et étudiants en science politique.",
                    "en": "Policy-makers, economic journalists, public policy researchers and political science students."},
        "figures": [("350", {"fr": "milliards de dirhams de coût additionnel sur la législature", "en": "billion dirhams of additional cost over the legislature"}),
                    ("× 8", {"fr": "l’écart entre l’élasticité emploi supposée et celle observée", "en": "the gap between assumed and observed employment elasticity"}),
                    ("4", {"fr": "scénarios à l’horizon 2031", "en": "scenarios for 2031"}),
                    ("10", {"fr": "recommandations", "en": "recommendations"})],
        "outline": {
            "fr": ["Problématique et thèse", "Le mandat du 23 septembre 2026 en chiffres", "Le laboratoire 2021–2026", "Cadre théorique", "L’ingénierie de coalition", "L’architecture constitutionnelle des compétences", "Test de résistance budgétaire", "Un million d’emplois", "Tests sectoriels", "L’ingénierie de l’exécution", "Calendrier, matrice des risques et tableau de bord", "Quatre scénarios à l’horizon 2031", "Conclusion générale et dix recommandations"],
            "en": ["Research question and thesis", "The 23 September 2026 mandate in figures", "The 2021–2026 laboratory", "Theoretical framework", "Coalition engineering", "The constitutional architecture of powers", "Fiscal stress test", "One million jobs", "Sector tests", "Delivery engineering", "Timeline, risk matrix and dashboard", "Four scenarios for 2031", "General conclusion and ten recommendations"]},
        "keywords": {"fr": ["Maroc", "politiques publiques", "mise en œuvre", "gouvernement de coalition", "finances publiques", "test de résistance budgétaire", "emploi", "unité de mise en œuvre"],
                     "en": ["Morocco", "public policy", "implementation", "coalition government", "public finance", "fiscal stress test", "employment", "delivery unit"]},
        "cite_title": "De l’ingénierie des promesses à l’ingénierie de l’État : la faisabilité du programme du Parti Authenticité et Modernité pour la législature 2027–2031",
        "cite_tail": {"fr": "Note d’analyse stratégique, 2 octobre 2026.", "en": "Strategic policy note, 2 October 2026."},
    },
    {
        "slug": "droit-penal-post-national", "topic": "droit", "year": "2025", "date": "2025", "pages": 24,
        "pdf": "boutchakkoucht-2025-traite-droit-penal-compare.pdf", "lang_note": {"fr": "Texte en français, titres et résumé bilingues", "en": "Full text in French, bilingual headings and abstract"},
        "date_txt": {"fr": "Édition 2025", "en": "2025 edition"},
        "type": {"fr": "Étude", "en": "Study"},
        "title": {"fr": "Étude de droit pénal comparé. Vers un droit pénal post-national ?", "en": "A Study in Comparative Criminal Law. Toward a Post-National Criminal Law?"},
        "subtitle": {"fr": "Crise de la souveraineté territoriale et recomposition des cadres normatifs à l’ère des criminalités transnationales", "en": "Crisis of territorial sovereignty and the reconfiguration of normative frameworks in the age of transnational crime"},
        "strap": {"fr": "Analyse doctrinale, jurisprudentielle et comparée", "en": "Doctrinal, jurisprudential and comparative analysis"},
        "abstract": {
            "fr": "Cette étude part d’un constat que l’on formule rarement avec franchise dans la littérature académique : le droit pénal que nous enseignons, que nous appliquons et que nous réformons sans relâche depuis deux siècles est profondément inadapté au monde dans lequel nous vivons. Construit autour de la souveraineté territoriale de l’État, il se trouve confronté à des formes de criminalité qui ignorent les frontières, exploitent les failles de la coopération internationale et colonisent l’espace numérique avec une agilité que le droit ne possède pas encore. Ce travail est une tentative de penser le droit pénal à la hauteur de ces transformations — en partant des fondements philosophiques des grandes écoles pénales, en traversant le droit positif comparé et la jurisprudence européenne, pour aboutir à une thèse : celle de l’émergence nécessaire d’un paradigme post-national, fondé non sur la disparition de l’État mais sur la recomposition de sa souveraineté pénale dans un cadre multi-niveaux.",
            "en": "This study departs from a candour rarely found in academic writing: the criminal law we have taught, applied, and relentlessly reformed for two centuries is profoundly ill-adapted to the world we actually inhabit. Built around state territorial sovereignty, it confronts forms of criminality that ignore borders, exploit gaps in international cooperation, and colonise digital space with an agility the law has yet to match. This work is an attempt to think criminal law equal to these transformations — moving from the philosophical foundations of the major penal schools, through comparative positive law and European jurisprudence, toward a thesis: the necessary emergence of a post-national paradigm, grounded not in the disappearance of the state but in the recomposition of its penal sovereignty within a multi-level framework."},
        "comment": {
            "fr": "Ce texte prend le contre-pied d’un enseignement qui présente encore le droit pénal comme un édifice national achevé. Il part des grandes écoles pénales pour montrer que la territorialité, pilier du droit pénal moderne, ne suffit plus face à des criminalités qui se jouent entre plusieurs continents et dans l’espace numérique.",
            "en": "This text runs counter to a teaching tradition that still presents criminal law as a finished national edifice. It starts from the major schools of penal thought to show that territoriality, the pillar of modern criminal law, is no longer enough when crime plays out across several continents and in digital space."},
        "points": {
            "fr": ["Une partie préliminaire consacrée aux grandes écoles de pensée pénale, avec une leçon : se méfier des systèmes qui prétendent tout expliquer.",
                   "Un diagnostic : la crise structurelle d’un droit pénal bâti sur la souveraineté territoriale.",
                   "Un détour par le droit positif comparé et par l’espace pénal européen, jurisprudence de la CEDH à l’appui.",
                   "Une thèse : le droit pénal post-national n’est pas un droit pénal sans État, mais un droit où l’État devient un acteur parmi d’autres dans un cadre à plusieurs niveaux."],
            "en": ["A preliminary part on the major schools of penal thought, with one lesson: be wary of systems that claim to explain everything.",
                   "A diagnosis: the structural crisis of a criminal law built on territorial sovereignty.",
                   "A journey through comparative positive law and the European criminal law area, backed by ECtHR case law.",
                   "A thesis: post-national criminal law is not criminal law without the state, but a law in which the state becomes one actor among others within a multi-level framework."]},
        "readers": {"fr": "Étudiants et chercheurs en droit pénal et en sciences criminelles, magistrats, avocats, praticiens de la coopération judiciaire.",
                    "en": "Students and researchers in criminal law and criminal sciences, judges, lawyers and judicial cooperation practitioners."},
        "figures": [("5", {"fr": "parties, des écoles pénales au paradigme post-national", "en": "parts, from the penal schools to the post-national paradigm"}),
                    ("2", {"fr": "siècles de droit pénal territorial remis en question", "en": "centuries of territorial criminal law called into question"}),
                    ("24", {"fr": "pages", "en": "pages"}),
                    ("FR · EN", {"fr": "titres et résumé dans les deux langues", "en": "headings and abstract in both languages"})],
        "outline": {
            "fr": ["Partie préliminaire — Les grandes écoles de pensée pénale : fondements et pertinence", "Partie I — Crise structurelle du paradigme territorial", "Partie II — Le droit pénal positif face aux transformations : résistances et adaptations", "Partie III — L’espace pénal européen : construction inachevée et promesses réelles", "Partie IV — Vers un droit pénal post-national : fondements d’une reconstruction", "Conclusion générale"],
            "en": ["Preliminary part — The major schools of penal thought: foundations and relevance", "Part I — Structural crisis of the territorial paradigm", "Part II — Positive criminal law facing change: resistance and adaptation", "Part III — The European criminal law area: unfinished construction, real promise", "Part IV — Toward a post-national criminal law: foundations of a reconstruction", "General conclusion"]},
        "keywords": {"fr": ["droit pénal post-national", "souveraineté territoriale", "criminalités transnationales", "écoles pénales", "CEDH", "légalité criminelle", "procédure pénale comparée", "espace pénal européen", "intelligence artificielle", "Luhmann", "Delmas-Marty"],
                     "en": ["post-national criminal law", "territorial sovereignty", "transnational crime", "schools of criminal thought", "ECHR", "legality principle", "comparative criminal procedure", "European criminal area", "artificial intelligence", "Luhmann", "Delmas-Marty"]},
        "cite_title": "Étude de droit pénal comparé. Vers un droit pénal post-national ? Crise de la souveraineté territoriale et recomposition des cadres normatifs à l’ère des criminalités transnationales",
        "cite_tail": {"fr": "Édition 2025.", "en": "2025 edition."},
    },
]

# Vidéos : (numéro, thème de série, titre, résumé). Liste vide = aucune vidéo sur le site.
VIDEO_THEMES = []

DISCLAIMER = {
    "fr": "Travaux personnels de Hafid Boutchakkoucht. Les analyses et opinions exprimées sur ce site n’engagent que leur auteur.",
    "en": "Personal work by Hafid Boutchakkoucht. The analyses and opinions expressed on this site are the author’s own.",
}
