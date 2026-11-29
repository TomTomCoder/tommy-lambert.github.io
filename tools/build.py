#!/usr/bin/env python3
"""Generates index.html (en-GB) and fr/index.html from one template. Run: python3 tools/build.py
The 3D scene is bundled separately: esbuild src/scene.js --bundle --minify --format=iife --outfile=assets/scene.js"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINKEDIN = "https://www.linkedin.com/in/tommylambert"
GITHUB = "https://github.com/TomTomCoder"
COLLECTIVE = "https://www.collective.work/profile/tommy-lambert"

# Content comes from the LinkedIn profile export (PDF). Nothing else is claimed.
T = {
"en": dict(
  lang="en-GB", title="Tommy Lambert | CIO/CDO, information systems, data & AI",
  desc="Tommy Lambert, Director of Information Systems & AI at Converteo. Information systems, data governance and AI, in Paris.",
  nav=[("now", "Now"), ("journey", "Journey"), ("projects", "Projects"), ("skills", "Skills"), ("contact", "Contact")],
  cta_nav="LinkedIn", eyebrow="Tommy Lambert · CIO/CDO · Paris",
  h1="Fluidify flows. Secure data. <em>Cut costs.</em>",
  lead="Director of Information Systems &amp; AI at Converteo and member of the executive committee. My work sits where data governance, artificial intelligence and information-systems rationalisation meet.",
  btn1="See the journey", btn2="LinkedIn profile", who="CIO/CDO, AI-accelerated · Converteo, Paris",
  stats=[(500, "+", "", "colleagues at Converteo (Dékuple Group)"), ("2026-28", None, None, "information systems master plan"),
         (35, "%", "−", "less time to produce sales responses, LLM + RAG engine project at meja"), ("&lt;24h", None, None, "automated provisioning, identity governance")],
  now_label="01 · Now", now_title="Unifying the information system of a 500+ firm",
  now_sub="At Converteo, a digital-transformation consultancy, I steer the IS, data and AI strategy to support growth of more than 20% a year.",
  win_brand="Converteo", pause_on="Pause", pause_off="Play",
  tour=[
    ("Strategy", "Strategy &amp; governance", "IS master plan 2026-2028: roadmap, investment priorities and an IT steering committee with executive management."),
    ("HRIS", "A unified HR information system", "One system for onboarding, offboarding, absences, expense reports and performance. Target: 50% less HR processing time."),
    ("Identity", "Identity &amp; security", "Centralised identity governance with automated provisioning, single sign-on and MFA, in line with GDPR and the AI Act."),
    ("Data &amp; AI", "Data &amp; AI workflows", "Reliable data repositories, critical spreadsheets migrated to connected tools, consolidated dashboards and internal workflows run with Gemini Enterprise."),
  ],
  scene=[
    [("IS master plan 2026-28", 92, ""), ("Investment priorities", 74, ""), ("IT steering committee", 58, "with executive mgmt")],
    [("Onboarding", None, ""), ("Offboarding", None, ""), ("Absences", None, ""), ("Expense reports", None, ""), ("Performance", None, "target −50% HR time")],
    [("Automated provisioning", "t", "&lt;24h"), ("Single sign-on", "t", "everywhere"), ("MFA", "t", ""), ("GDPR &amp; AI Act", "t", "compliance")],
    [("chips", ["Google Sheets", "→", "Connected tools", "HR dashboard", "Finance dashboard", "Staffing dashboard", "Gemini Enterprise"])],
  ],
  env="Google Workspace · Slack · HubSpot · Napta · Sellsy · ADP · Active Directory · Gemini Enterprise",
  journey_label="02 · Journey", journey_title="From ad-tech to AI-driven information systems",
  journey_sub="Twelve years across marketing technology, higher education, consulting and information-systems leadership.",
  jobs=[
    ("Dec 2025 to now", "Director of Information Systems, CIO/CDO", "Converteo", "Executive-committee member steering the IS, data and AI strategy of a consultancy of 500+ people (Dékuple Group). Team: IT Ops, system administration, project manager, apprentices, AI Lab.",
     ["IS master plan 2026-2028", "Unified HRIS", "Identity governance: SSO, MFA, GDPR, AI Act", "Gemini Enterprise workflows"]),
    ("Jun 2024 to Dec 2025", "Director of Information Systems &amp; senior Data/AI consultant", "meja, digital-transformation consultancy", "Bespoke data-driven tools, an internal AI engine project and data governance, plus client missions.",
     ["CRM, consultant hub, workload and quote tools", "LLM + RAG engine on a vector DB (−35% production time)", "ISO 27001 / NIST security policies", "Missions: AFPA, Le Cnam, Social Builder, Université de Montpellier"]),
    ("Nov 2022 to Jun 2024", "Senior consultant &amp; CIO as a service", "Freelancer.com", "Organisational and technology audits, compliance and IS structuring for schools and tech companies.",
     ["Rocket School: audit, QUALIOPI and GDPR compliance", "ILCI: two RNCP titles, Coda.io tool", "HETIC and Narratiiv: processes and data targeting", "McCann (London): AI automation, onboarding"]),
    ("Jul 2019 to Oct 2022", "Programme &amp; IT certifications director", "Institut Supérieur de Gestion (ISG)", "Directed the Tech &amp; Management Master (double degree with EPITA) with 46 lecturers, and designed short technical certifications with technology partners.",
     ["Nano-certificates: AI &amp; chatbots, Data Science, Cybersecurity", "Partners: Google, IBM, Fortinet, Dataiku", "Business and tech leadership programme"]),
    ("2014 to 2022", "Earlier roles", "Ina EXPERT · Groupe Omnes · tenthavenue · The Moneytizer", "Trainer and B2B offers (Ina EXPERT, 2018-2022), head of the Digital/IT department at Groupe Omnes (2015-2019), COO at tenthavenue (2016), ad-tech traffic manager at The Moneytizer (2014-2016).",
     ["MSc International Esports Communication (Paris, London, Seoul)", "Big Data training: Python, Spark, Kafka, AWS", "100+ people supervised at tenthavenue", "40+ ad-tech partnerships"]),
  ],
  projects_label="03 · Projects", projects_title="Work I am proud of",
  projects_sub="Professional and technology projects.",
  tiles=[
    ("RS", "Rust development", "For about a year I have been learning and writing Rust to migrate technology solutions: higher performance, lower costs and stronger security.", ["Rust", "Performance", "Cost", "Security"]),
    ("IS", "IS unification at Converteo", "Master plan, HRIS, identity governance and AI workflows for a fast-growing consultancy.", ["Converteo", "2025 to now"]),
    ("AI", "Internal AI engine", "LLM + RAG on a vector database to draft sales responses, with a 35% cut in production time.", ["meja", "LLM · RAG"]),
    ("DB", "Bespoke data-driven tools", "CRM, consultant hub, workload management, quote generation, mission kick-off and document hub.", ["meja", "Automation"]),
    ("CL", "Client missions", "Data recovery plan (AFPA), IS diagnostic (Le Cnam), social-impact CRM (Social Builder), AI support and code review (Université de Montpellier).", ["Consulting"]),
    ("NC", "Nano-certificates", "Short technical certifications built with EPITA and partners: AI &amp; chatbots, Data Science, Cybersecurity, Google Workspace, blockchain.", ["ISG", "EPITA"]),
    ("GH", "Code &amp; experiments", f'My public repositories are on <a href="{GITHUB}" rel="noopener">github.com/TomTomCoder</a>.', ["GitHub"]),
  ],
  skills_label="04 · Skills", skills_title="Skills, credentials and languages",
  col=[("Top skills", [("Technical team leadership", ""), ("Technology vision", ""), ("Budget management", ""), ("Cybersecurity", ""), ("Communication with executive management", ""), ("Complex project management", ""), ("AI and data", ""), ("Rust development", ""), ("No-code development platforms", ""), ("PostgreSQL", "")]),
       ("Education &amp; languages", [("Double degree in Data Management: MBA + Master 2 (Bac+5)", "2015-2016"), ("MITx on edX", "Entrepreneurship 103, 2021-2022"), ("French, English (UK)", "native or bilingual"), ("Lived in central London", "4.5 years"), ("Spanish", "elementary")])],
  certs_title="Certifications",
  certs=[("Cloud &amp; security", [("NSE 2 Network Security Associate", "Fortinet · 2022"), ("NSE 1 Information Security Awareness", "Fortinet · 2022"), ("AWS Academy Learner Lab, Foundation Services", "AWS · 2021"), ("AWS Academy Machine Learning Foundations", "AWS · 2021"), ("AWS Academy Cloud Foundations", "AWS · 2021")]),
         ("Code &amp; no-code", [("Coda Doctorate", "Coda · 2023"), ("Webstudio", "Webstudio · 2024"), ("Python Complete Certification", "Mimo · 2021"), ("JavaScript Complete Certificate", "Mimo · 2021"), ("Web Development: HTML, CSS, JavaScript", "Mimo · 2020"), ("StackAdapt Platform Certification Course", "Credential Engine · 2018"), ("HTML5 &amp; CSS3, PHP &amp; MySQL", "OpenClassrooms · 2014")]),
         ("Google (expired)", [("Digital Garage Certificate", "2017 to 2018"), ("Google Tag Manager Fundamentals", "2017 to 2018"), ("Advanced Google Analytics", "2017 to 2018"), ("Google Analytics for Beginners", "2017 to 2018")]),
         ("Other", [("Jury member, Titres Professionnels level III and IV", "Direccte IDF · 2015 to 2017"), ("PADI Open Water &amp; Advanced", "PADI · 2019"), ("PADI Enriched Air Diver", "PADI · 2024")])],
  std_title="Standards &amp; regulations", std=["ISO 27001", "ISO 42001", "GDPR", "AI Act"],
  eco="Technology partners and ecosystems I have worked with",
  quotes_label="05 · Kind words", quotes_title="What colleagues say",
  quotes_note="Recommendations are shown in their original language.",
  contact_label="06 · Contact", contact_title="Let's talk about your information systems",
  contact_sub="The fastest way to reach me is a message on LinkedIn.",
  c1="Message on LinkedIn", c2="GitHub", c3="Portfolio",
  foot="© 2026 Tommy Lambert · Paris, France", top="Back to top",
  other_lang="fr", other_label="FR", this_label="EN", alt_aria="Français", theme_aria="Toggle light or dark theme",
),
"fr": dict(
  lang="fr-FR", title="Tommy Lambert | DSI CIO/CDO, systèmes d'information, data et IA",
  desc="Tommy Lambert, Directeur des Systèmes d'Information et de l'IA chez Converteo. Systèmes d'information, gouvernance des données et IA, à Paris.",
  nav=[("now", "Aujourd'hui"), ("journey", "Parcours"), ("projects", "Projets"), ("skills", "Compétences"), ("contact", "Contact")],
  cta_nav="LinkedIn", eyebrow="Tommy Lambert · CIO/CDO · Paris",
  h1="Fluidifier les flux. Sécuriser les données. <em>Réduire les coûts.</em>",
  lead="Directeur des Systèmes d'Information &amp; de l'IA chez Converteo, membre du comité exécutif. Mon travail se situe à l'intersection de la gouvernance des données, de l'intelligence artificielle et de la rationalisation des systèmes d'information.",
  btn1="Voir le parcours", btn2="Profil LinkedIn", who="DSI CIO/CDO accéléré avec l'IA · Converteo, Paris",
  stats=[(500, "+", "", "collaborateurs chez Converteo (Groupe Dékuple)"), ("2026-28", None, None, "schéma directeur du SI"),
         (35, "&nbsp;%", "−", "de temps de production en moins pour les réponses commerciales, projet de moteur LLM + RAG chez meja"), ("&lt;24h", None, None, "provisioning automatisé, gouvernance des identités")],
  now_label="01 · Aujourd'hui", now_title="Unifier le système d'information d'un cabinet de 500+ collaborateurs",
  now_sub="Chez Converteo, cabinet de conseil en transformation digitale, je pilote la stratégie SI, data et IA pour accompagner une croissance de plus de 20 % par an.",
  win_brand="Converteo", pause_on="Pause", pause_off="Lecture",
  tour=[
    ("Stratégie", "Stratégie &amp; gouvernance", "Schéma directeur SI 2026-2028 : feuille de route, priorités d'investissement et comité DSI avec la Direction Générale."),
    ("SIRH", "Un SIRH unifié", "Un seul système pour l'onboarding, l'offboarding, les absences, les notes de frais et la performance. Objectif : -50 % de temps de traitement RH."),
    ("Identités", "Identités &amp; sécurité", "Gouvernance des identités centralisée : provisioning automatisé, SSO généralisé et MFA, conformes au RGPD et à l'IA Act."),
    ("Data &amp; IA", "Workflows data &amp; IA", "Référentiels de données fiabilisés, Google Sheets critiques migrés vers des solutions connectées, dashboards consolidés et workflows internes orchestrés avec Gemini Enterprise."),
  ],
  scene=[
    [("Schéma directeur SI 2026-28", 92, ""), ("Priorités d'investissement", 74, ""), ("Comité DSI", 58, "avec la Direction Générale")],
    [("Onboarding", None, ""), ("Offboarding", None, ""), ("Absences", None, ""), ("Notes de frais", None, ""), ("Performance", None, "objectif -50 % de temps RH")],
    [("Provisioning automatisé", "t", "&lt;24h"), ("SSO", "t", "généralisé"), ("MFA", "t", ""), ("RGPD &amp; IA Act", "t", "conformité")],
    [("chips", ["Google Sheets", "→", "Solutions connectées", "Dashboard RH", "Dashboard Finance", "Dashboard Staffing", "Gemini Enterprise"])],
  ],
  env="Google Workspace · Slack · HubSpot · Napta · Sellsy · ADP · Active Directory · Gemini Enterprise",
  journey_label="02 · Parcours", journey_title="De l'ad-tech aux systèmes d'information pilotés par l'IA",
  journey_sub="Douze ans entre technologies marketing, enseignement supérieur, conseil et direction des systèmes d'information.",
  jobs=[
    ("Déc. 2025 à aujourd'hui", "Directeur des systèmes d'information, CIO/CDO", "Converteo", "Membre du comex, je pilote la stratégie SI, data et IA d'un cabinet de 500+ collaborateurs (Groupe Dékuple). Équipe : IT Ops, admin systèmes, cheffe de projet, alternants, IA Lab.",
     ["Schéma directeur SI 2026-2028", "SIRH unifié", "Gouvernance des identités : SSO, MFA, RGPD, IA Act", "Workflows Gemini Enterprise"]),
    ("Juin 2024 à déc. 2025", "Directeur des systèmes d'information &amp; consultant sénior Data / IA", "meja, conseil en transformation numérique", "Outils data-driven sur mesure, projet de moteur IA interne et gouvernance des données, ainsi que des missions clients.",
     ["CRM, hub consultants, gestion des charges, devis", "Moteur LLM + RAG sur base vectorielle (-35 % de temps de production)", "Politiques de cybersécurité ISO 27001 / NIST", "Missions : AFPA, Le Cnam, Social Builder, Université de Montpellier"]),
    ("Nov. 2022 à juin 2024", "Consultant senior &amp; DSI as a service", "Freelancer.com", "Audits organisationnels et technologiques, conformité et structuration du SI pour des établissements et des entreprises tech.",
     ["Rocket School : audit, QUALIOPI et RGPD", "ILCI : deux titres RNCP, outil Coda.io", "HETIC et Narratiiv : processus et ciblage de données", "McCann (Londres) : automatisation IA, onboarding"]),
    ("Juil. 2019 à oct. 2022", "Directeur de parcours et des certifications IT", "Institut Supérieur de Gestion (ISG)", "Direction du Master Tech &amp; Management (double diplôme avec l'EPITA), 46 intervenants, et conception de certifications techniques courtes avec des partenaires technologiques.",
     ["Nano-certificats : IA &amp; chatbot, Data Science, Cybersécurité", "Partenaires : Google, IBM, Fortinet, Dataiku", "Parcours de leaders business et tech"]),
    ("2014 à 2022", "Parcours antérieur", "Ina EXPERT · Groupe Omnes · tenthavenue · The Moneytizer", "Formateur et offres B2B (Ina EXPERT, 2018-2022), responsable du département Digital/IT au Groupe Omnes (2015-2019), COO chez tenthavenue (2016), traffic manager ad-tech chez The Moneytizer (2014-2016).",
     ["MSc International Esports Communication (Paris, Londres, Séoul)", "Formation Big Data : Python, Spark, Kafka, AWS", "100+ collaborateurs encadrés chez tenthavenue", "40+ partenariats ad-tech"]),
  ],
  projects_label="03 · Projets", projects_title="Réalisations dont je suis fier",
  projects_sub="Projets professionnels et technologiques.",
  tiles=[
    ("RS", "Développement Rust", "Depuis un an, j'ai débuté le développement Rust pour migrer des solutions technologiques : plus de performance, des coûts réduits et une sécurité renforcée.", ["Rust", "Performance", "Coûts", "Sécurité"]),
    ("SI", "Unification du SI chez Converteo", "Schéma directeur, SIRH, gouvernance des identités et workflows IA pour un cabinet en forte croissance.", ["Converteo", "2025 à aujourd'hui"]),
    ("IA", "Moteur IA interne", "LLM + RAG sur base vectorielle pour rédiger les réponses commerciales, avec 35 % de temps de production en moins.", ["meja", "LLM · RAG"]),
    ("DB", "Outils data-driven sur mesure", "CRM, hub consultants, gestion des charges, génération de devis, initialisation de mission et centralisation documentaire.", ["meja", "Automatisation"]),
    ("CL", "Missions clients", "Plan de reprise des données (AFPA), diagnostic SI (Le Cnam), CRM à impact social (Social Builder), accompagnement IA et revue de code (Université de Montpellier).", ["Conseil"]),
    ("NC", "Nano-certificats", "Certifications techniques courtes conçues avec l'EPITA et des partenaires : IA &amp; chatbot, Data Science, Cybersécurité, Google Workspace, blockchain.", ["ISG", "EPITA"]),
    ("GH", "Code &amp; expérimentations", f'Mes dépôts publics sont sur <a href="{GITHUB}" rel="noopener">github.com/TomTomCoder</a>.', ["GitHub"]),
  ],
  skills_label="04 · Compétences", skills_title="Compétences, certifications et langues",
  col=[("Principales compétences", [("Leadership d'équipes techniques", ""), ("Vision technologique", ""), ("Gestion budgétaire", ""), ("Cybersécurité", ""), ("Communication avec la direction générale", ""), ("Gestion de projets complexes", ""), ("IA et data", ""), ("Développement Rust", ""), ("Plateformes de développement sans code", ""), ("PostgreSQL", "")]),
       ("Formation &amp; langues", [("Double diplôme en Data Management : MBA + Master 2 (Bac+5)", "2015-2016"), ("MITx on edX", "Entrepreneurship 103, 2021-2022"), ("Français, anglais (UK)", "natif ou bilingue"), ("Vécu au centre de Londres", "4,5 ans"), ("Espagnol", "élémentaire")])],
  certs_title="Certifications",
  certs=[("Cloud &amp; sécurité", [("NSE 2 Network Security Associate", "Fortinet · 2022"), ("NSE 1 Information Security Awareness", "Fortinet · 2022"), ("AWS Academy Learner Lab, Foundation Services", "AWS · 2021"), ("AWS Academy Machine Learning Foundations", "AWS · 2021"), ("AWS Academy Cloud Foundations", "AWS · 2021")]),
         ("Code &amp; no-code", [("Coda Doctorate", "Coda · 2023"), ("Webstudio", "Webstudio · 2024"), ("Python Complete Certification", "Mimo · 2021"), ("JavaScript Complete Certificate", "Mimo · 2021"), ("Web Development : HTML, CSS, JavaScript", "Mimo · 2020"), ("StackAdapt Platform Certification Course", "Credential Engine · 2018"), ("HTML5 &amp; CSS3, PHP &amp; MySQL", "OpenClassrooms · 2014")]),
         ("Google (expirées)", [("Digital Garage Certificate", "2017 à 2018"), ("Google Tag Manager Fundamentals", "2017 à 2018"), ("Advanced Google Analytics", "2017 à 2018"), ("Google Analytics for Beginners", "2017 à 2018")]),
         ("Autres", [("Habilitation membre de jury, Titres Professionnels niveaux III et IV", "Direccte IDF · 2015 à 2017"), ("PADI Open Water &amp; Advanced", "PADI · 2019"), ("PADI Enriched Air Diver", "PADI · 2024")])],
  std_title="Normes &amp; réglementations", std=["ISO 27001", "ISO 42001", "RGPD", "IA Act"],
  eco="Partenaires technologiques et écosystèmes avec lesquels j'ai travaillé",
  quotes_label="05 · Recommandations", quotes_title="Ce que disent mes collègues",
  quotes_note="Les recommandations sont affichées dans leur langue d'origine (anglais).",
  contact_label="06 · Contact", contact_title="Parlons de vos systèmes d'information",
  contact_sub="Le plus simple pour me joindre : un message sur LinkedIn.",
  c1="Message sur LinkedIn", c2="GitHub", c3="Portfolio",
  foot="© 2026 Tommy Lambert · Paris, France", top="Haut de page",
  other_lang="en", other_label="EN", this_label="FR", alt_aria="English (UK)", theme_aria="Basculer entre thème clair et sombre",
),
}

QUOTES = [
  ("Anne-Laure BONCORI", "Anne-Laure-Boncori.jpg", "Tommy was one of my colleague when he was program manager. He truly has organization skills and know how to prepare an educational program with efficiency."),
  ("David BECHTEL", "David-Bechtel.jpg", "Thanks to Tommy, we had the opportunity develop new programs which was related to the esport industry."),
  ("Jade CHABARO", "Jade-Chabaro.jpg", "Tommy and I created a training course about machine learning with Dialogflow technology, which has been certified with Google. We were absolutely amazed with what have been done."),
  ("Axel ULLERN", "Axel-Ullern.jpg", "I was hired via the EPITA (engineering) school to work with Tommy on a Data Science training module which has been created with Dataiku's help and certified with the CGE."),
]
LOGOS = [("Dataiku", "Dataiku.png"), ("Google", "Google.png"), ("Fortinet", "Fortinet.png"), ("AWS", "AWS.png"), ("ISG", "ISG.png")]

CUBE = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2 28 9 16 16 4 9z" fill="#818cf8"/><path d="M4 9 16 16v14L4 23z" fill="#4f46e5"/><path d="M28 9 16 16v14l12-7z" fill="#06b6d4"/></svg>'


def scene_html(items):
    out = []
    for i, it in enumerate(items):
        if it[0] == "chips":
            chips = "".join(f'<span class="chip" style="--i:{j}">{c}</span>' for j, c in enumerate(it[1]))
            out.append(f'<div class="chips">{chips}</div>')
        else:
            label, kind, note = it
            if isinstance(kind, int):
                mid = f'<span class="bar" style="--i:{i}"><i style="--w:{kind}%"></i></span>'
                tail = f"<small>{note}</small>" if note else ""
            elif kind == "t":
                mid = ""
                tail = (f"<small>{note}</small>" if note else "") + f'<span class="toggle" style="--i:{i}"></span>'
            else:
                mid = f'<span class="tick" style="--i:{i}"></span>'
                tail = f"<small>{note}</small>" if note else ""
            if kind is None:
                out.append(f'<div class="row" style="--i:{i}"><span class="tick" style="--i:{i}"></span>{label}{tail}</div>')
            else:
                out.append(f'<div class="row" style="--i:{i}">{label}{mid}{tail}</div>')
    return "".join(out)


def render(lang):
    c = T[lang]
    pre = "" if lang == "en" else "../"
    en_url = "./" if lang == "en" else "../"
    fr_url = "fr/" if lang == "en" else "./"
    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in c["nav"])
    stats = ""
    for i, s in enumerate(c["stats"]):
        if s[1] is None:
            num = f'<b>{s[0]}</b>'
        else:
            num = f'<b data-count="{s[0]}" data-prefix="{s[2]}" data-suffix="{html.unescape(s[1]) if s[1] != "&nbsp;%" else chr(160) + "%"}">{s[2]}{s[0]}{s[1]}</b>'
        stats += f'<div class="stat rv" style="--d:{i}">{num}<span>{s[3]}</span></div>'
    tabs = "".join(f'<button class="pill" data-tab aria-pressed="{"true" if i == 0 else "false"}">{t[0]}</button>' for i, t in enumerate(c["tour"]))
    texts = "".join(f'<div data-text{" hidden" if i else ""}><h3>{t[1]}</h3><p>{t[2]}</p></div>' for i, t in enumerate(c["tour"]))
    scenes = "".join(f'<div class="scene{" on" if i == 0 else ""}">{scene_html(s)}</div>' for i, s in enumerate(c["scene"]))
    cards = ""
    for i, (per, role, co, desc, hl) in enumerate(c["jobs"]):
        items = "".join(f"<li>{h}</li>" for h in hl)
        cards += f'<article class="card rv" style="--i:{i}"><div><div class="label">{per}</div><h3>{role}</h3><div class="co">{co}</div><p>{desc}</p></div><ul class="hl">{items}</ul></article>'
    tiles = ""
    for i, (ic, h, p, ch) in enumerate(c["tiles"]):
        chips = "".join(f'<span class="chip">{x}</span>' for x in ch)
        tiles += f'<article class="tile{" tile--wide" if ic == "RS" else ""} rv" style="--d:{i % 3}"><div class="ic">{ic}</div><h3>{h}</h3><p>{p}</p><div class="chips">{chips}</div></article>'
    cols = ""
    for h, items in c["col"]:
        li = "".join(f'<li>{a}{f"<small>{b}</small>" if b else ""}</li>' for a, b in items)
        cols += f'<div class="col rv"><h3>{h}</h3><ul>{li}</ul></div>'
    certs = "".join(
        f'<div><h4>{g}</h4><ul>' + "".join(f'<li>{n}<small>{d}</small></li>' for n, d in it) + '</ul></div>' for g, it in c["certs"])
    std = "".join(f'<span class="chip chip--std">{x}</span>' for x in c["std"])
    logos = "".join(f'<img src="{pre}assets/img/{f}" alt="{n}" height="42" loading="lazy">' for n, f in LOGOS) * 2
    quotes = "".join(
        f'<figure class="quote rv" style="margin:0" lang="en"><p>“{q}”</p><footer><img src="{pre}assets/img/{img}" alt="" loading="lazy" width="42" height="42">{n}</footer></figure>'
        for n, img, q in QUOTES)
    return f'''<!DOCTYPE html>
<html lang="{c["lang"]}" data-fr-url="{fr_url}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(c["title"])}</title>
<meta name="description" content="{html.escape(c["desc"])}">
<meta name="author" content="Tommy Lambert">
<link rel="alternate" hreflang="en-GB" href="{en_url}">
<link rel="alternate" hreflang="fr-FR" href="{fr_url}">
<meta property="og:title" content="{html.escape(c["title"])}">
<meta property="og:description" content="{html.escape(c["desc"])}">
<meta property="og:type" content="website">
<link rel="icon" href="{pre}assets/images/favicons/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{pre}assets/images/favicons/apple-touch-icon-144x144.png">
<script>try{{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="{pre}assets/site.css">
</head>
<body>
<canvas id="scene" aria-hidden="true"></canvas>
<header class="top"><div class="wrap">
  <a class="brand" href="#top">{CUBE}Tommy Lambert</a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <div class="lang" role="group" aria-label="Language"><a href="{en_url if lang == 'fr' else './'}" hreflang="en-GB" lang="en" {'aria-current="true"' if lang == 'en' else ''}>EN</a><a href="{fr_url}" hreflang="fr-FR" lang="fr" {'aria-current="true"' if lang == 'fr' else ''}>FR</a></div>
  <button class="theme" type="button" aria-label="{c["theme_aria"]}"></button>
  <a class="btn btn--primary" href="{LINKEDIN}" rel="noopener">{c["cta_nav"]}</a>
</div></header>
<main id="top">
<div class="wrap">
  <div class="hero">
    <div>
      <div class="eyebrow">{c["eyebrow"]}</div>
      <h1>{c["h1"]}</h1>
      <p class="lead">{c["lead"]}</p>
      <div class="cta"><a class="btn btn--primary" href="#journey">{c["btn1"]}</a><a class="btn btn--ghost" href="{LINKEDIN}" rel="noopener">{c["btn2"]}</a></div>
      <div class="who"><img src="{pre}assets/img/Tommy_LAMBERT.jpg" alt="Tommy Lambert" width="45" height="45"><span>{c["who"]}</span></div>
    </div>
    <span class="scrollhint" aria-hidden="true"></span>
  </div>
  <div class="stats">{stats}</div>

  <section id="now">
    <div class="label rv">{c["now_label"]}</div>
    <h2 class="title rv">{c["now_title"]}</h2>
    <p class="sub rv">{c["now_sub"]}</p>
    <div class="win rv" data-tour>
      <div class="win__bar"><span class="pill pill--brand">{c["win_brand"]}</span><div class="tabs">{tabs}</div><button class="pill" data-pause data-on="{c["pause_on"]}" data-off="{c["pause_off"]}" aria-pressed="false">{c["pause_on"]}</button></div>
      <div class="progress"><i></i></div>
      <div class="win__body">
        <div class="win__text"><span class="n">1 / 4</span>{texts}<div class="env">{c["env"]}</div></div>
        <div class="scenes">{scenes}</div>
      </div>
    </div>
  </section>

  <section id="journey">
    <div class="label rv">{c["journey_label"]}</div>
    <h2 class="title rv">{c["journey_title"]}</h2>
    <p class="sub rv">{c["journey_sub"]}</p>
    <div class="stack">{cards}</div>
  </section>

  <section id="projects">
    <div class="label rv">{c["projects_label"]}</div>
    <h2 class="title rv">{c["projects_title"]}</h2>
    <p class="sub rv">{c["projects_sub"]}</p>
    <div class="grid">{tiles}</div>
  </section>

  <section id="skills">
    <div class="label rv">{c["skills_label"]}</div>
    <h2 class="title rv">{c["skills_title"]}</h2>
    <div class="cols">{cols}</div>
    <div class="certs rv"><h3>{c["certs_title"]}</h3><div class="certs__grid">{certs}</div></div>
    <div class="std rv"><span class="label">{c["std_title"]}</span><div class="chips">{std}</div></div>
    <p class="sub rv" style="margin-top:3rem;font-size:.95rem">{c["eco"]}</p>
    <div class="marquee" aria-hidden="true"><div class="marquee__in">{logos}</div></div>
  </section>

  <section id="quotes">
    <div class="label rv">{c["quotes_label"]}</div>
    <h2 class="title rv">{c["quotes_title"]}</h2>
    <p class="sub rv" style="font-size:.9rem">{c["quotes_note"]}</p>
    <div class="quotes">{quotes}</div>
  </section>

  <section id="contact">
    <div class="contact rv">
      <div class="label">{c["contact_label"]}</div>
      <h2 class="title">{c["contact_title"]}</h2>
      <p class="sub">{c["contact_sub"]}</p>
      <div class="cta"><a class="btn btn--primary" href="{LINKEDIN}" rel="noopener">{c["c1"]}</a><a class="btn btn--ghost" href="{GITHUB}" rel="noopener">{c["c2"]}</a><a class="btn btn--ghost" href="{COLLECTIVE}" rel="noopener">{c["c3"]}</a></div>
    </div>
    <div class="foot"><span>{c["foot"]}</span><a href="#top">{c["top"]}</a></div>
  </section>
</div>
</main>
<script src="{pre}assets/site.js"></script>
<script src="{pre}assets/scene.js" defer></script>
</body>
</html>
'''


(ROOT / "index.html").write_text(render("en"), encoding="utf-8")
(ROOT / "fr").mkdir(exist_ok=True)
(ROOT / "fr" / "index.html").write_text(render("fr"), encoding="utf-8")
print("built index.html and fr/index.html")
