"""Approved cinematic homepage, kept bilingual and reproducible.

The editable body templates live in gen/cinematic/. Shared head, consent,
attribution and company data continue to come from site.py.
"""
from pathlib import Path
import re
from .html import esc, icon
from .offer_links import enquiry_url
from .site import content_modified, modified_date_text
from .site import Page, FOOTER, ORG, ld_org, ld_website, ld_webpage, ld_faq, SITE, navigation_fallback, versioned_asset, stylesheet_markup

TEMPLATES = Path(__file__).with_name('cinematic')


META = {
    'it': ('Sviluppo e hosting server MCP in Italia | PugliAI',
           'PugliAI collega ChatGPT e Claude al tuo gestionale, al CRM e ai documenti. Sviluppo di server MCP, plugin AI e hosting gestito per le PMI italiane.'),
    'en': ('MCP server development and hosting in Italy | PugliAI',
           'PugliAI connects ChatGPT and Claude to your business software, CRM and documents. Custom MCP servers, AI plugins and managed hosting for Italian SMEs.'),
}


COMPANY_LOGOS = [
    ('MyCIA', 'mycia_logo.svg', 793, 223, 134),
    ('Tiledesk', 'tiledesk-logo.png', 1000, 237, 150),
    ('bebit', 'bebit-home.webp', 320, 170, 118),
    ('Maxlube', 'maxlube_logo300.png', 300, 132, 130),
    ('DBridge', 'dbridge_logo.svg', 138, 24, 120),
    ('BCC Studio', 'bcc_studio_logo.png', 768, 219, 154),
]
PARTNER_LOGOS = [
    ('Assist Digital', 'assist_digital_logo.png', 456, 260, 220),
    ('Merantix', 'merantix_partner_logo.png', 457, 260, 220),
    ('Plug and Play', 'plug_and_play_logo.png', 456, 260, 220),
    ('Puglia Women Lead', 'puglia_woman_lead_logo.png', 457, 260, 220),
    ('Politecnico di Bari', 'universita_bari_logo.png', 456, 260, 220),
    ('Università del Salento', 'universita_salento_logo.png', 457, 260, 220),
]


def logo_strip(lang, partners=False):
    """Use the same existing marks and accessible names in both languages."""
    kind = 'partners' if partners else 'companies'
    folder = 'partners' if partners else 'clients'
    title = ({'it': 'Il nostro ecosistema', 'en': 'Our ecosystem'} if partners else
             {'it': 'Alcune delle realtà con cui lavoriamo', 'en': 'Some of the companies we work with'})[lang]
    logos = PARTNER_LOGOS if partners else COMPANY_LOGOS
    items = ''.join(
        f'<li style="--logo-width:{size}px"><img src="/src/assets/img/{folder}/{filename}" '
        f'width="{width}" height="{height}" alt="{esc(name)}" loading="lazy" decoding="async"></li>'
        for name, filename, width, height, size in logos)
    shell = '' if partners else ' section-shell'
    return (f'<section class="logo-strip logo-strip--{kind}{shell}" aria-labelledby="{kind}-title">'
            f'<div class="logo-strip-content reveal"><h2 class="logo-strip-title" id="{kind}-title">{title}</h2>'
            f'<ul class="logo-grid">{items}</ul></div></section>')


def home_enquiry(lang, topic, request, task=None):
    prefix = '/' if lang == 'it' else '/en/'
    return esc(prefix + enquiry_url(lang, topic, request=request, task=task))


def order_demo(lang):
    """Keep the initial order and its access rules readable without scripting."""
    it = lang == 'it'
    order, sample, pickup, today, tomorrow = (
        ('Ordine 482', 'Dati simulati', 'Ritiro previsto', 'Oggi alle 16:00', 'Domani alle 16:00') if it else
        ('Order 482', 'Sample data', 'Scheduled pickup', 'Today at 4 pm', 'Tomorrow at 4 pm'))
    role, sales, logistics = (('Scegli il reparto', 'Vendite', 'Logistica') if it else
                              ('Choose a department', 'Sales', 'Logistics'))
    responses = [
        ('sales', 'lock', 'Sola lettura', 'Le vendite possono consultare la spedizione. Solo la logistica può spostare il ritiro.'),
        ('logistics', 'calendar', 'Confermi la nuova data?', 'Il ritiro passerà da oggi a domani, sempre alle 16:00.'),
        ('changed', 'check', 'Ritiro spostato', 'Il ritiro è confermato per domani alle 16:00. Passa a Vendite per verificare la nuova data.'),
        ('updated', 'lock', 'Nuova data visibile', 'Il ritiro è previsto per domani alle 16:00. Le vendite vedono la modifica senza poter cambiare la data.'),
    ] if it else [
        ('sales', 'lock', 'Read only', 'Sales can check the shipment. Only Logistics can reschedule the pickup.'),
        ('logistics', 'calendar', 'Confirm the new date?', 'Pickup will move from today to tomorrow at the same time, 4 pm.'),
        ('changed', 'check', 'Pickup rescheduled', 'Pickup is confirmed for tomorrow at 4 pm. Switch to Sales to check the new date.'),
        ('updated', 'lock', 'New date visible', 'Pickup is scheduled for tomorrow at 4 pm. Sales can see the change but cannot edit the date.'),
    ]
    answers = ''.join(
        f'<div data-reply="{key}"{" hidden" if key != "sales" else ""}>'
        f'{icon(glyph, 21)}<div><strong>{title}</strong><p>{detail}</p></div></div>'
        for key, glyph, title, detail in responses)
    confirm, reset = (('Conferma modifica', 'Ripristina la demo') if it else
                      ('Confirm change', 'Reset demo'))
    cta = 'Valuta un collegamento simile' if it else 'Discuss a similar integration'
    return f'''<div class="order-demo" data-order-demo>
            <div class="order-header">
              <h3>{icon('truck', 27)}{order}</h3>
              <span class="small-label">{sample}</span>
            </div>
            <div class="order-date">{pickup}<strong data-pickup data-today="{today}" data-tomorrow="{tomorrow}">{today}</strong></div>
            <fieldset hidden>
              <legend>{role}</legend>
              <div class="order-roles">
                <label><input type="radio" name="department" value="sales" checked><span>{sales}</span></label>
                <label><input type="radio" name="department" value="logistics"><span>{logistics}</span></label>
              </div>
            </fieldset>
            <div class="order-result">
              <div role="status" aria-atomic="true">{answers}</div>
              <button type="button" class="button" data-confirm="{confirm}" data-reset="{reset}" hidden>{confirm}</button>
            </div>
            <a class="text-link" href="{home_enquiry(lang, 'mcp', 'assessment', 'updates')}">{cta} <span aria-hidden="true">↗</span></a>
          </div>'''


def footer_directory(lang):
    prefix = '/' if lang == 'it' else '/en/'
    columns = []
    for title, links in FOOTER[lang]['cols']:
        items = ''.join(f'<a href="{prefix}{href}">{esc(label)}</a>' for label, href in links)
        columns.append(f'<div><h2>{esc(title)}</h2>{items}</div>')
    return f'<nav class="footer-directory" aria-label="{esc(FOOTER[lang]["nav_label"])}">' + ''.join(columns) + '</nav>'


def legal_links(lang):
    prefix = '/' if lang == 'it' else '/en/'
    f = FOOTER[lang]
    links = ''.join(f'<a href="{prefix}{href}">{esc(label)}</a>' for label, href in f['legal'])
    return f'<div>{links}<a href="{prefix}cookie.html" data-cookie-prefs>{esc(f["prefs"])}</a></div>'


def company_details(lang):
    f = FOOTER[lang]
    addresses = ' · '.join(f'{a[0]}, {a[3]} {a[1]} ({a[2]})' for a in (ORG['addr1'], ORG['addr2']))
    return (f'<p class="company-details">{esc(ORG["legal"])} · {f["vat_label"]} {ORG["vat"]} · '
            f'REA {ORG["rea"]} · {f["capital_label"]} {esc(f["capital"])}<br>{esc(addresses)}</p>')


# Each question has one stable, language-specific link and one answer for HTML and JSON-LD.
FAQ = {
    'it': [
        ("compatibilita", "Posso collegare ChatGPT o Claude al mio gestionale?",
         "La compatibilità dipende dalla versione del gestionale, dalle funzioni che espone e dai permessi del tuo account AI. PugliAI verifica una richiesta concreta, come leggere la data di ritiro di un ordine, con i profili di chi dovrà usarla.",
         [("Come verifichiamo il gestionale", "/sviluppo-mcp.html"),
          ("Permessi in ChatGPT", "https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt"),
          ("Connettori in Claude", "https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp")]),
        ("plugin-mcp", "Che differenza c’è tra un plugin AI e un server MCP?",
         "Un plugin aggiunge una funzione all’assistente, per esempio cercare una spedizione. Un server MCP mette a disposizione quella funzione usando uno standard aperto, il Model Context Protocol. Più assistenti compatibili possono così usare lo stesso collegamento.",
         [("Guida a MCP", "/cos-e-mcp.html"),
          ("Documentazione ufficiale MCP", "https://modelcontextprotocol.io/docs/getting-started/intro")]),
        ("connettore", "Quando serve un server MCP su misura?",
         "Un connettore esistente può bastare se recupera i dati giusti e rispetta i permessi. Se mostra 80 pezzi in magazzino ma ignora i 45 già prenotati, il commerciale rischia di prometterne troppi. In questo esempio un server MCP su misura calcola la disponibilità effettiva di 35 pezzi.",
         [("Confronta quattro casi pratici", "/plugin-ai.html#scelta"),
          ("Prova il calcolo delle scorte", "/sviluppo-mcp.html#magazzino")]),
        ("costi-mcp", "Quanto costa collegare il gestionale all’AI?",
         "PugliAI prepara un preventivo per lo sviluppo in base ai sistemi, alle operazioni e ai ruoli coinvolti. L’hosting MCP gestito si paga a parte. Starter costa €290 al mese, Business €590 al mese ed Enterprise è su preventivo. Prezzi IVA esclusa.",
         [("Confronta i piani di hosting", "/hosting-mcp.html#prezzi")]),
        ("permessi", "Chi può modificare un ordine tramite l’AI?",
         "L’azienda decide quali operazioni abilitare per ogni ruolo. Nella demo di PugliAI, le vendite possono leggere la data di ritiro. Solo la logistica può spostarla, dopo una conferma esplicita. La demo usa dati simulati.",
         [("Prova i due ruoli", "#demo")]),
        ("dati", "Se il server MCP è in azienda, dove vanno i dati?",
         "Il server MCP può funzionare in azienda o in un cloud privato. Se usi un assistente in cloud, i dati restituiti dal gestionale possono arrivare al suo fornitore. Prima di attivare il collegamento, verifica quali campi vengono trasmessi e chi può richiederli.",
         [("Segui il percorso dei dati", "/cos-e-mcp.html")]),
        ("prima-sessione", "Cosa serve per la prima consulenza?",
         "La prima sessione con PugliAI dura 45 minuti ed è gratuita. Porta il nome del software, la versione se la conosci e un esempio di ciò che vuoi chiedere all’AI. Puoi usare dati inventati. Dopo la sessione ricevi un report con le priorità e una stima del ritorno sull’investimento.",
         [("Come richiedere la sessione", "/sessione-strategica.html")]),
    ],
    'en': [
        ("compatibility", "Can I connect ChatGPT or Claude to my business software?",
         "Compatibility depends on the software version, the functions it exposes and your AI account permissions. PugliAI tests a specific request, such as looking up a pickup date, with the access levels of the people who will use it.",
         [("How we check your software", "/en/mcp-development.html"),
          ("ChatGPT permissions", "https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt"),
          ("Claude connectors", "https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp")]),
        ("plugin-mcp", "What is the difference between an AI plugin and an MCP server?",
         "A plugin adds a capability to an assistant, such as looking up a shipment. An MCP server can provide that capability through an open standard called the Model Context Protocol. Different compatible assistants can then use the same connection.",
         [("Guide to MCP", "/en/what-is-mcp.html"),
          ("Official MCP documentation", "https://modelcontextprotocol.io/docs/getting-started/intro")]),
        ("connector", "When do I need a custom MCP server?",
         "An existing connector may be enough if it returns the right data and respects permissions. If it shows 80 units in stock but overlooks 45 already reserved, sales could promise too many. In this example a custom MCP server calculates that only 35 units are available.",
         [("Compare four use cases", "/en/ai-plugins.html#options"),
          ("Try the stock calculation", "/en/mcp-development.html#warehouse")]),
        ("mcp-cost", "How much does it cost to connect AI to my software?",
         "PugliAI quotes development based on the systems, tasks and user roles involved. Managed MCP hosting is billed separately. Starter costs €290 per month, Business costs €590 per month and Enterprise is available on request. Prices exclude VAT.",
         [("Compare hosting plans", "/en/mcp-hosting.html#pricing")]),
        ("permissions", "Who can change an order through AI?",
         "Your company decides which actions each role can perform. In the PugliAI demo, Sales can see the pickup date. Only Logistics can change it, after explicit confirmation. The demo uses fictional data.",
         [("Try both roles", "#demo")]),
        ("data", "Does hosting the MCP server on site keep all data in-house?",
         "An MCP server can run on your premises or in a private cloud. If you use a cloud assistant, its provider may receive data returned by your business software. Check which fields are shared and who can request them before you enable the connection.",
         [("Trace the data flow", "/en/what-is-mcp.html")]),
        ("first-session", "What should I bring to the first consultation?",
         "The first PugliAI session is free and lasts 45 minutes. Bring the name of your software, its version if known, and an example of what you want to ask AI. Fictional data is fine. After the session you receive a report with priorities and an estimated return on investment.",
         [("How to request a session", "/en/strategy-session.html")]),
    ],
}


def home_faq(lang):
    rows = []
    for slug, question, answer, links in FAQ[lang]:
        references = ''.join(f'<a href="{esc(href)}">{esc(label)}</a>' for label, href in links)
        rows.append(
            f'<details id="{slug}"><summary>{esc(question)}<span aria-hidden="true">+</span></summary>'
            f'<div class="answer"><p>{esc(answer)}</p>'
            f'<div class="answer-links">{references}</div></div></details>')
    return '\n          '.join(rows)


def home_metadata(page, title, product_list):
    lang = page.lang
    website = ld_website(lang)
    website['@id'] = SITE + '/#website'
    webpage = ld_webpage(page, title)
    webpage['isPartOf']['@id'] = website['@id']
    webpage['about'] = {'@id': SITE + '/#organization'}
    faq = ld_faq([(question, answer) for _, question, answer, _ in FAQ[lang]])
    faq['@id'] = page.url + '#faq'
    faq['inLanguage'] = webpage['inLanguage']
    faq['author'] = webpage['about']
    for item, (slug, *_) in zip(faq['mainEntity'], FAQ[lang], strict=True):
        item['@id'] = page.url + '#' + slug
        item['url'] = item['@id']
    webpage['hasPart'] = {'@id': faq['@id']}
    return [website, ld_org(lang), webpage, product_list, faq]


def motion_preloads():
    """Discover the built entry's shared dependency while parsing the HTML."""
    root = Path(__file__).resolve().parents[3]
    entry = root / 'src/assets/js/cinematic/home.js'
    imports = re.findall(r'from\s+["\']\./(motion-[\w-]+\.js)["\']', entry.read_text())
    return ''.join(f'\n    <link rel="modulepreload" href="/src/assets/js/cinematic/{name}">' for name in imports)


def build(lang):
    path, alt = ('index.html', 'en/index.html') if lang == 'it' else ('en/index.html', 'index.html')
    title, description = META[lang]
    stylesheet = versioned_asset('src/assets/css/cinematic.css')
    home_script = versioned_asset('/src/assets/js/cinematic/home.js')
    page = Page(lang=lang, path=path, title=title, description=description, alt=alt,
                chat=True, own_header=True, standalone_body=True, inline_styles=True,
                body_class='cinematic-home', stylesheet=stylesheet, theme_color='#080d13',
                early_head='\n    <link rel="preload" href="/src/assets/img/cinematic/hero-higgsfield-mobile-poster.webp" as="image" fetchpriority="high" media="(max-width: 700px)">\n    <link rel="preload" href="/src/assets/img/cinematic/hero-higgsfield-poster.webp" as="image" fetchpriority="high" media="(min-width: 701px)">' + f'\n    <link rel="modulepreload" href="{home_script}">' + motion_preloads(),
                extra_head='\n    <meta name="author" content="PugliAI">\n    ' + stylesheet_markup(versioned_asset('/src/assets/css/cinematic-navigation.css'), True),
                extra_scripts=f'<script src="{versioned_asset("/src/assets/js/navigation.js")}" defer></script>\n    <script type="module" src="{home_script}" async fetchpriority="high"></script>')
    body = (TEMPLATES / f'home-{lang}.html').read_text(encoding='utf-8')
    body = body.replace('{{NAVIGATION}}', navigation_fallback(page, 'main'))
    body = body.replace('{{COMPANY_LOGOS}}', logo_strip(lang))
    body = body.replace('{{ORDER_DEMO}}', order_demo(lang))
    body = body.replace('{{HOME_FAQ}}', home_faq(lang))
    body = body.replace('{{HOME_DATE}}', content_modified(path))
    body = body.replace('{{HOME_DATE_TEXT}}', modified_date_text(path, lang))
    body = body.replace('{{MCP_ASSESSMENT}}', home_enquiry(lang, 'mcp', 'assessment'))
    for topic in ('agents', 'knowledgeai', 'voiceai'):
        body = body.replace('{{' + topic.upper() + '_DEMO}}', home_enquiry(lang, topic, 'demo'))
    body = body.replace('{{PARTNER_LOGOS}}', logo_strip(lang, partners=True))
    body = body.replace('{{FOOTER_DIRECTORY}}', footer_directory(lang))
    body = body.replace('{{LEGAL_LINKS}}', legal_links(lang))
    body = body.replace('{{COMPANY_DETAILS}}', company_details(lang))
    products = ([('Sviluppo server MCP', '/sviluppo-mcp.html'), ('Hosting MCP', '/hosting-mcp.html'),
                 ('Plugin AI e connettori', '/plugin-ai.html'), ('Agenti AI', '/agenti-ai.html'),
                 ('KnowledgeAI', '/knowledgeai-enterprise.html'), ('VoiceAI', '/voiceai-on-premise.html')]
                if lang == 'it' else
                [('MCP server development', '/en/mcp-development.html'), ('MCP hosting', '/en/mcp-hosting.html'),
                 ('AI plugins and connectors', '/en/ai-plugins.html'), ('AI agents', '/en/ai-agents.html'),
                 ('KnowledgeAI', '/en/knowledgeai-enterprise.html'), ('VoiceAI', '/en/voiceai-on-premise.html')])
    product_list = {'@context': 'https://schema.org', '@type': 'ItemList',
                    'name': 'Soluzioni PugliAI' if lang == 'it' else 'PugliAI solutions',
                    'numberOfItems': len(products), 'itemListElement': [
                        {'@type': 'ListItem', 'position': i + 1, 'name': name, 'url': SITE + href}
                        for i, (name, href) in enumerate(products)]}
    page.jsonld = home_metadata(page, title, product_list)
    return page, body
