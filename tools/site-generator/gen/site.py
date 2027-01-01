"""Page shell: <head> with SEO/JSON-LD, footer, scripts. Language-aware paths."""
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path
from dataclasses import dataclass, field
from datetime import date
from .html import esc, icon
from .media import responsive_images, optical_header
from .content_dates import content_modified as _content_modified

SITE = 'https://pugliai.com'
GA_ID = 'G-L7711R1PDP'
FORMCARRY = 'https://formcarry.com/s/xWKwXtJvS4C'
# Applications use the configured PugliAI inbox; their source field identifies them.
FORMCARRY_ACCELERATOR = FORMCARRY
# Separate PugliAI profiles keep the greeting, voice and conversation history in the page language.
CHATBOT_IDS = {'it': 'cmy94w15h011a12aab4db6811', 'en': 'cmy94w1bdc9b1598bcfced168'}
OG_IMAGE = SITE + '/src/assets/img/2026/og-pugliai-2026.jpg'
OG_IMAGE_SIZE = ('1200', '630')
# Rendered from the same text with node tools/cinematic/build-social.mjs.
SOCIAL = json.loads(Path(__file__).with_name('social.json').read_text(encoding='utf-8'))
OG_IMAGE_ALT = {'it': 'PugliAI — consulenza AI e prodotti on-premise per le PMI italiane',
                'en': 'PugliAI — AI consulting and on-premise products for Italian SMEs'}
LOGO_URL = SITE + '/src/assets/img/pugliai_pittogramma.png'
UPDATED = '2026-09-07'
UPDATED_IT = '7 settembre 2026'
UPDATED_EN = '7 September 2026'


def versioned_asset(path):
    """Refresh changed local assets for returning visitors."""
    root = Path(__file__).resolve().parents[3]
    version = sha256((root / path.lstrip('/')).read_bytes()).hexdigest()[:12]
    return f'{path}?v={version}'


def content_modified(path, fallback=UPDATED):
    """Date of a meaningful page edit, independent of shared asset builds."""
    return _content_modified(path, fallback)


def modified_date_text(path, lang):
    """Display the same page revision used in JSON-LD and the sitemap."""
    modified = date.fromisoformat(content_modified(path))
    months = (
        ('gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno',
         'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre')
        if lang == 'it' else
        ('January', 'February', 'March', 'April', 'May', 'June',
         'July', 'August', 'September', 'October', 'November', 'December')
    )
    return f'{modified.day} {months[modified.month - 1]} {modified.year}'

# Footer copyright. COPYRIGHT_FROM is the year the company was founded; bump
# COPYRIGHT_YEAR every January and rebuild — the site is static, so nothing
# updates it on its own.
COPYRIGHT_FROM = '2023'
COPYRIGHT_YEAR = '2026'

ORG = {
    'name': 'PugliAI', 'legal': 'PugliAI S.r.l.', 'vat': 'IT02735920742', 'rea': 'BR-170874',
    'capital_it': '€10.000 i.v.', 'capital_en': '€10,000 fully paid',
    'email': 'sales@pugliai.com', 'founded': '2023',
    'addr1': ('Via Giovanni Forleo 45', 'Latiano', 'BR', '72022'),
    'addr2': ('Via Angelo Maj 16', 'Bergamo', 'BG', '24121'),
    'linkedin': 'https://www.linkedin.com/company/pugliai',
    'twitter': 'https://twitter.com/pugliai',
    'founder_linkedin': 'https://www.linkedin.com/in/maricgregor',
}


@dataclass
class Page:
    lang: str                 # 'it' | 'en'
    path: str                 # 'servizi.html', 'en/services.html', 'guida-ai/x.html'
    title: str
    description: str
    alt: str | None = None    # path of the other-language mirror
    og_image: str = OG_IMAGE
    og_type: str = 'website'
    canonical: str | None = None   # set when the page is superseded and points elsewhere
    jsonld: list = field(default_factory=list)
    noindex: bool = False
    chat: bool = False
    form_source: str | None = None   # when set, the shared lead form handler is included
    body_class: str = ''
    extra_head: str = ''
    extra_scripts: str = ''
    own_header: bool = False  # funnel landings render their own minimal header
    sticky_cta: str = ''      # html for the mobile sticky CTA (landings)
    main_class: str = ''
    stylesheet: str = 'src/assets/css/stylesheet.css'
    theme_color: str = '#080d13'
    early_head: str = ''
    inline_styles: bool = False
    standalone_body: bool = False  # custom home layout supplies its own header/main/footer

    @property
    def depth(self):
        return self.path.count('/')

    @property
    def prefix(self):
        return '../' * self.depth

    @property
    def url(self):
        if self.path == 'index.html':
            return SITE + '/'
        if self.path == 'en/index.html':
            return SITE + '/en/'
        return SITE + '/' + self.path

    @property
    def canonical_url(self):
        return self.canonical or self.url

    def asset(self, rel):
        return self.prefix + rel

    def href(self, target):
        """Link to a site-root-relative page from this page (same language directory assumed for bare names)."""
        if target.startswith(('http', '#', 'mailto:')):
            return target
        if self.lang == 'en' and not target.startswith('en/') and not target.startswith('guida-ai/') and not target.startswith('src/'):
            return target  # bare EN filename, same directory
        if self.lang == 'en' and target.startswith('en/'):
            return target[3:]
        return self.prefix + target


def url_of(path):
    if path == 'index.html':
        return SITE + '/'
    if path == 'en/index.html':
        return SITE + '/en/'
    return SITE + '/' + path


# ---------- JSON-LD ----------

def ld_org(lang='it'):
    return {
        '@context': 'https://schema.org', '@type': 'Organization', '@id': SITE + '/#organization',
        'name': 'PugliAI', 'alternateName': 'PugliAI S.r.l.', 'legalName': 'PugliAI S.r.l.', 'vatID': ORG['vat'],
        'url': SITE, 'logo': LOGO_URL, 'image': OG_IMAGE, 'foundingDate': ORG['founded'], 'email': ORG['email'],
        'description': ('PugliAI sviluppa e gestisce server MCP per le PMI italiane. Collega gli assistenti AI a gestionali, '
                        'CRM e documenti e offre consulenza e formazione.' if lang == 'it' else
                        'PugliAI builds and hosts MCP servers for Italian SMEs. It connects AI assistants to business '
                        'software, CRM and documents and provides consulting and training.'),
        'address': [
            {'@type': 'PostalAddress', 'streetAddress': ORG['addr1'][0], 'addressLocality': ORG['addr1'][1], 'addressRegion': ORG['addr1'][2], 'postalCode': ORG['addr1'][3], 'addressCountry': 'IT'},
            {'@type': 'PostalAddress', 'streetAddress': ORG['addr2'][0], 'addressLocality': ORG['addr2'][1], 'addressRegion': ORG['addr2'][2], 'postalCode': ORG['addr2'][3], 'addressCountry': 'IT'},
        ],
        'contactPoint': [{'@type': 'ContactPoint', 'email': ORG['email'], 'contactType': 'sales', 'areaServed': 'IT', 'availableLanguage': ['Italian', 'English']}],
        'sameAs': [ORG['linkedin'], ORG['twitter']],
        'founder': {'@type': 'Person', '@id': SITE + '/gregor-maric.html#person', 'name': 'Gregor Marić', 'jobTitle': 'CEO & Founder', 'sameAs': ORG['founder_linkedin']},
        'areaServed': {'@type': 'Country', 'name': 'Italy'},
        'knowsAbout': ['Intelligenza artificiale', 'Agenti AI', 'Model Context Protocol', 'Sviluppo server MCP', 'Hosting MCP', 'Plugin AI', 'Automazione dei processi', 'AI on-premise', 'Consulenza AI per PMI'],
    }


def ld_website(lang='it'):
    return {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'PugliAI', 'url': SITE,
            'inLanguage': ['it-IT', 'en'], 'publisher': {'@id': SITE + '/#organization'}}


def ld_breadcrumb(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': name, 'item': url} for i, (name, url) in enumerate(items)]}


def ld_webpage(page, name, types=None, extra=None, date_modified=None):
    d = {'@context': 'https://schema.org', '@type': types or 'WebPage', 'name': name, 'url': page.url,
         'description': page.description, 'inLanguage': 'it-IT' if page.lang == 'it' else 'en',
         'dateModified': date_modified if date_modified is not None else content_modified(page.path),
         'isPartOf': {'@type': 'WebSite', 'url': SITE, 'name': 'PugliAI'},
         'publisher': {'@id': SITE + '/#organization'}}
    if extra:
        d.update(extra)
    return d


def ld_faq(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': _strip(a)}} for q, a in items]}


def _strip(html_text):
    import re
    return re.sub(r'<[^>]+>', '', html_text).strip()


def ld_service(page, name, desc, service_type, offers=None, area='IT'):
    d = {'@context': 'https://schema.org', '@type': 'Service', 'name': name, 'description': desc, 'serviceType': service_type,
         'url': page.url, 'provider': {'@id': SITE + '/#organization'}, 'areaServed': {'@type': 'Country', 'name': 'Italy'},
         'audience': {'@type': 'BusinessAudience', 'name': 'PMI italiane' if page.lang == 'it' else 'Italian SMEs'}}
    if offers:
        d['offers'] = offers
    return d


def offer(price=None, low=None, high=None, unit=None, desc=None):
    if low is not None and high is not None:
        o = {'@type': 'AggregateOffer', 'priceCurrency': 'EUR', 'lowPrice': str(low), 'highPrice': str(high)}
    else:
        o = {'@type': 'Offer', 'priceCurrency': 'EUR', 'price': str(price)}
        if unit:
            o['priceSpecification'] = {'@type': 'UnitPriceSpecification', 'price': str(price), 'priceCurrency': 'EUR', 'unitText': unit}
    if desc:
        o['description'] = desc
    o['availability'] = 'https://schema.org/InStock'
    return o


def ld_product(page, name, desc, offers, category, image=OG_IMAGE):
    # Google's optional Product audience field only accepts PeopleAudience
    # (age/gender). Our B2B audience remains in page copy and Service markup.
    return {'@context': 'https://schema.org', '@type': 'Product', 'name': name, 'description': desc, 'url': page.url, 'image': image,
            'brand': {'@type': 'Brand', 'name': 'PugliAI'}, 'category': category, 'offers': offers}


def ld_person():
    return {'@context': 'https://schema.org', '@type': 'Person', '@id': SITE + '/gregor-maric.html#person', 'name': 'Gregor Marić',
            'jobTitle': 'CEO & Founder', 'url': SITE + '/gregor-maric.html', 'worksFor': {'@id': SITE + '/#organization'},
            'sameAs': [ORG['founder_linkedin']], 'knowsAbout': ['Intelligenza artificiale', 'RPA', 'Automazione dei processi', 'Agenti AI'],
            'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'American University of Paris'}}


def link_article_entities(article, url):
    """Use one publisher identity for the guide hub and the individual guides."""
    article['@id'] = url + '#article'
    for key in ('author', 'publisher'):
        entity = article.get(key)
        if isinstance(entity, dict) and entity.get('@type') == 'Organization' and entity.get('name') == 'PugliAI':
            entity['@id'] = SITE + '/#organization'
    return article


def ld_article(page, headline, date_published, date_modified, section, image=OG_IMAGE, keywords=None, author_person=True):
    d = {'@context': 'https://schema.org', '@type': 'Article', 'headline': headline, 'description': page.description, 'image': image,
         'author': ({'@type': 'Person', 'name': 'Gregor Marić', 'url': SITE + '/gregor-maric.html'} if author_person else {'@type': 'Organization', 'name': 'PugliAI', 'url': SITE}),
         'publisher': {'@type': 'Organization', 'name': 'PugliAI', 'logo': {'@type': 'ImageObject', 'url': LOGO_URL}},
         'datePublished': date_published, 'dateModified': date_modified, 'mainEntityOfPage': {'@type': 'WebPage', '@id': page.url},
         'articleSection': section, 'inLanguage': 'it-IT' if page.lang == 'it' else 'en'}
    if keywords:
        d['keywords'] = keywords
    return link_article_entities(d, page.url)


# ---------- Footer ----------

FOOTER = {
    'it': {
        'cols': [
            ('Servizi', [('Sviluppo server MCP', 'sviluppo-mcp.html'), ('Plugin AI e connettori', 'plugin-ai.html'), ('Consulenza strategica', 'consulenza-strategica.html'), ('Agenti AI', 'agenti-ai.html'), ('Infrastrutture AI', 'infrastrutture-ai.html'), ('POC Framework', 'poc-framework.html'), ('PugliAI Accelerator', 'acceleratore.html'), ('Tutti i servizi', 'servizi.html')]),
            ('Prodotti', [('Prezzi e piani', 'investimenti-ai.html'), ('VoiceAI On-Premise', 'voiceai-on-premise.html'), ('KnowledgeAI Enterprise', 'knowledgeai-enterprise.html'), ('Hosting MCP', 'hosting-mcp.html'), ('Architettura tecnica', 'architettura-tecnica.html'), ('Tutti i prodotti', 'prodotti.html')]),
            ('Settori', [('Manifatturiero', 'manifatturiero.html'), ('Moda e lusso', 'moda-lusso.html'), ('Servizi finanziari', 'servizi-finanziari.html'), ('Tutti i settori', 'settori.html')]),
            ('Risorse', [('Cos’è MCP?', 'cos-e-mcp.html'), ('Guida AI per CEO', 'guida-ai-ceo-2025.html'), ('Scenari per settore', 'casi-studio.html'), ('Calcolatore ROI', 'roi-calculator.html'), ('Risorse formative', 'risorse-formative.html'), ('Chi siamo', 'chi-siamo.html'), ('Contatti', 'contatti.html'), ('Tutte le risorse', 'risorse.html')]),
        ],
        'tagline': 'Sviluppo e hosting di server MCP per le PMI italiane. Colleghiamo l’AI agli strumenti che usi ogni giorno.',
        'legal': [('Privacy', 'privacy.html'), ('Cookie', 'cookie.html'), ('Termini', 'termini.html')],
        'prefs': 'Preferenze cookie',
        'reply': 'Risposta entro 2 ore lavorative, lun–ven 9:00–18:00',
        'nav_label': 'Link del footer',
        'rights': 'Tutti i diritti riservati',
        'vat_label': 'P.IVA', 'capital_label': 'Capitale sociale', 'capital': ORG['capital_it'],
    },
    'en': {
        'cols': [
            ('Services', [('MCP server development', 'mcp-development.html'), ('AI plugins and connectors', 'ai-plugins.html'), ('Strategic consulting', 'strategic-consulting.html'), ('AI agents', 'ai-agents.html'), ('AI infrastructure', 'ai-infrastructure.html'), ('POC Framework', 'poc-framework.html'), ('PugliAI Accelerator', 'accelerator.html'), ('All services', 'services.html')]),
            ('Products', [('Plans and pricing', 'ai-investment.html'), ('VoiceAI On-Premise', 'voiceai-on-premise.html'), ('KnowledgeAI Enterprise', 'knowledgeai-enterprise.html'), ('MCP Hosting', 'mcp-hosting.html'), ('Technical architecture', 'technical-architecture.html'), ('All products', 'products.html')]),
            ('Sectors', [('Manufacturing', 'manufacturing.html'), ('Fashion & luxury', 'fashion-luxury.html'), ('Financial services', 'financial-services.html'), ('All sectors', 'sectors.html')]),
            ('Resources', [('What is MCP?', 'what-is-mcp.html'), ('CEO AI guide', 'ceo-ai-guide-2025.html'), ('Sector examples', 'case-studies.html'), ('ROI calculator', 'roi-calculator.html'), ('Training resources', 'training-resources.html'), ('About us', 'about-us.html'), ('Contact', 'contact.html'), ('All resources', 'resources.html')]),
        ],
        'tagline': 'MCP server development and hosting for Italian SMEs. We connect AI to the tools you use every day.',
        'legal': [('Privacy', 'privacy.html'), ('Cookies', 'cookie.html'), ('Terms', 'terms.html')],
        'prefs': 'Cookie preferences',
        'reply': 'Reply within 2 business hours, Mon–Fri 9:00–18:00 CET',
        'nav_label': 'Footer links',
        'rights': 'All rights reserved',
        'vat_label': 'VAT', 'capital_label': 'Share capital', 'capital': ORG['capital_en'],
    },
}


def footer(page):
    f = FOOTER[page.lang]
    p = page.prefix                                   # assets: relative to the site root
    lp = page.prefix if page.lang == 'it' else ''     # page links: IT pages live at the root, EN pages in en/
    cols = ''.join(
        f'<div class="footer__col"><h2>{esc(title)}</h2>' + ''.join(f'<a href="{esc(page_link(page, href))}">{esc(label)}</a>' for label, href in links) + '</div>'
        for title, links in f['cols'])
    legal = ''.join(f'<a href="{lp + href}">{esc(label)}</a>' for label, href in f['legal'])
    legal += f'<a href="{lp}cookie.html" data-cookie-prefs>{esc(f["prefs"])}</a>'
    a1, a2 = ORG['addr1'], ORG['addr2']
    tagline = 'Intelligenza applicata.<br>Al tuo lavoro.' if page.lang == 'it' else 'Applied intelligence.<br>For your work.'
    top_label = 'Torna all’inizio' if page.lang == 'it' else 'Back to top'
    return (f'<footer class="footer" role="contentinfo"><div class="container"><div class="footer__top">'
            f'<div class="footer__brand"><a class="footer__wordmark" href="{url_of("index.html" if page.lang == "it" else "en/index.html")}"><img class="brand-logo-full" src="/src/assets/img/brand/pugliai-logo.svg" alt="PugliAI" width="306" height="258"></a>'
            f'<p class="footer__tagline">{tagline}</p><a class="footer__back" href="#main-content">{top_label} {icon("arrow", 20)}</a></div>'
            f'<nav class="footer__cols" aria-label="{esc(f["nav_label"])}">{cols}</nav></div>'
            f'<div class="footer__bottom"><div class="footer__legal">'
            f'<p>© {COPYRIGHT_FROM}–{COPYRIGHT_YEAR} {ORG["legal"]} · {esc(f["rights"])}</p>'
            f'<p>{esc(f["vat_label"])} {ORG["vat"]} · REA {ORG["rea"]} · {esc(f["capital_label"])} {esc(f["capital"])}</p>'
            f'<p>{a1[0]}, {a1[3]} {a1[1]} ({a1[2]}) · {a2[0]}, {a2[3]} {a2[1]} ({a2[2]})</p>'
            f'<p><a href="mailto:{ORG["email"]}">{ORG["email"]}</a> · {esc(f["reply"])}</p></div>'
            f'<div class="footer__links">{legal}</div></div></div></footer>')


# ---------- Head & shell ----------

def page_link(page, href):
    if href in ('contatti.html', 'contact.html') and not page.standalone_body:
        return contact_href(page)
    return page.href(href)


def contact_href(page):
    """Use the same destination with and without the enhanced menu."""
    from .offer_links import enquiry_url

    if page.standalone_body:
        return '#contatti'
    source = page.path if page.lang == 'it' else page.alt
    if source == 'contatti.html':
        return '#richiesta'
    topics = {
        'sviluppo-mcp.html': 'mcp', 'hosting-mcp.html': 'mcp',
        'plugin-ai.html': 'mcp', 'cos-e-mcp.html': 'mcp',
        'voiceai-on-premise.html': 'voiceai', 'knowledgeai-enterprise.html': 'knowledgeai',
        'agenti-ai.html': 'agents', 'infrastrutture-ai.html': 'infrastructure',
        'architettura-tecnica.html': 'technical', 'consulenza-strategica.html': 'consulting',
        'poc-framework.html': 'poc', 'investimenti-ai.html': 'quote',
        'risorse-formative.html': 'training', 'roi-calculator.html': 'roi',
    }
    topic = topics.get(source)
    if topic:
        return page.href(enquiry_url(page.lang, topic))
    return page.href('contatti.html' if page.lang == 'it' else 'contact.html') + '#richiesta'


def navigation_fallback(page, main_id='main-content'):
    """Native disclosure navigation remains usable before JS loads or without it."""
    it = page.lang == 'it'
    links = ([('Sviluppo MCP', 'sviluppo-mcp.html'), ('Prezzi e piani', 'investimenti-ai.html'), ('Servizi', 'servizi.html'), ('Prodotti', 'prodotti.html'), ('Settori', 'settori.html'),
              ('Risorse', 'risorse.html'), ('Chi siamo', 'chi-siamo.html'), ('Contatti', 'contatti.html')]
             if it else
             [('MCP development', 'mcp-development.html'), ('Plans and pricing', 'ai-investment.html'), ('Services', 'services.html'), ('Products', 'products.html'), ('Sectors', 'sectors.html'),
              ('Resources', 'resources.html'), ('About', 'about-us.html'), ('Contact', 'contact.html')])
    contact = contact_href(page)
    menu_links = ''.join(f'<a href="{esc(page_link(page, href))}">{esc(label)} <span aria-hidden="true">↗</span></a>' for label, href in links)
    other_lang = 'en' if it else 'it'
    alternate = url_of(page.alt or ('en/index.html' if it else 'index.html'))
    language = 'English' if it else 'Italiano'
    skip = 'Vai al contenuto principale' if it else 'Skip to main content'
    label = 'Menu principale' if it else 'Main menu'
    home_label = 'PugliAI — torna alla home' if it else 'PugliAI — back to the homepage'
    cta = 'Parliamone' if it else 'Let’s talk'
    return (f'<div id="nav-placeholder"><a class="skip-link" href="#{main_id}">{skip}</a>'
            f'<header class="cinematic-nav" data-navigation-fallback><div class="c-nav__capsule">'
            f'<details class="c-nav__fallback"><summary class="c-nav__toggle"><span>Menu</span><span class="c-nav__toggle-icon" aria-hidden="true"></span></summary>'
            f'<nav class="c-nav__panel" aria-label="{label}"><div class="c-nav__fallback-links">{menu_links}'
            f'<a href="{alternate}" hreflang="{other_lang}" lang="{other_lang}">{language} <span aria-hidden="true">↗</span></a>'
            f'</div></nav></details><a class="c-nav__wordmark" href="{url_of("index.html" if page.lang == "it" else "en/index.html")}" aria-label="{home_label}"><img class="brand-logo-nav" src="/src/assets/img/brand/pugliai-logo-white-horizontal.svg" alt="" width="126" height="41"></a>'
            f'<a class="c-nav__contact" href="{esc(contact)}">{cta}<span aria-hidden="true">↗</span></a>'
            '</div></header></div>')

def stylesheet_markup(path, inline=False):
    if not inline:
        return f'<link rel="stylesheet" href="{esc(path)}">'
    root = Path(__file__).resolve().parents[3]
    css = (root / path.split('?', 1)[0].lstrip('/')).read_text()
    if '</style' in css.lower():
        raise ValueError('Unexpected closing style tag in stylesheet')
    return f'<style data-asset="{esc(path)}">{css}</style>'


def ga_snippet():
    loader = f'<script src="{versioned_asset("/src/assets/js/consent-analytics.js")}" defer data-analytics-id="{GA_ID}"></script>'
    return f'''<script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      (function(){{var c=null;try{{c=JSON.parse(localStorage.getItem('cookieConsent')||'null');}}catch(e){{}}
      var a=(c&&c.analytics===true)?'granted':'denied';
      gtag('consent','default',{{analytics_storage:a,ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',wait_for_update:500}});}})();
      gtag('js', new Date());
      gtag('config', '{GA_ID}', {{ anonymize_ip: true, allow_google_signals: false, allow_ad_personalization_signals: false }});
    </script>
    {loader}'''


def head(page, optical_background=False):
    it_path = page.path if page.lang == 'it' else page.alt
    en_path = page.alt if page.lang == 'it' else page.path
    hreflang = ''
    if it_path:
        hreflang += f'\n    <link rel="alternate" hreflang="it-IT" href="{url_of(it_path)}">'
    if en_path:
        hreflang += f'\n    <link rel="alternate" hreflang="en" href="{url_of(en_path)}">'
    x_default = url_of(it_path) if it_path else page.url
    hreflang += f'\n    <link rel="alternate" hreflang="x-default" href="{x_default}">'
    if page.canonical_url != page.url:
        hreflang = ''
    locale = 'it_IT' if page.lang == 'it' else 'en_US'
    og_image = page.og_image
    og_alt = OG_IMAGE_ALT[page.lang] if og_image == OG_IMAGE else page.title
    slug = page.path.removesuffix('.html')
    if slug in SOCIAL:
        topic, title, caption, heading, *rows = SOCIAL[slug]
        og_image = f'{SITE}/src/assets/img/social/{slug.replace("/", "-")}.png'
        og_alt = ' · '.join([topic, title.replace('|', ' '), caption, heading, *(' '.join(row) for row in rows)])
    alt_locale = 'en_US' if page.lang == 'it' else 'it_IT'
    alternate_og = (f'\n    <meta property="og:locale:alternate" content="{alt_locale}">'
                    if page.alt and hreflang else '')
    author = next((item['author'].get('name') for item in page.jsonld
                   if item.get('@type') == 'Article' and isinstance(item.get('author'), dict)), None)
    author_meta = f'\n    <meta name="author" content="{esc(author)}">' if author else ''
    robots = '\n    <meta name="robots" content="noindex, follow">' if page.noindex else ''
    ld = ''.join(f'\n    <script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in page.jsonld)
    p = page.prefix
    optical_preload = ('\n    <link rel="preload" href="/src/assets/img/cinematic/hero-light-960.webp" as="image" fetchpriority="high">' if optical_background else '')
    interior_styles = '' if page.standalone_body else (f'\n    <link rel="stylesheet" href="{p}{versioned_asset("src/assets/css/cinematic-interior.css")}">'
                                                      f'\n    <link rel="stylesheet" href="{p}{versioned_asset("src/assets/css/cinematic-navigation.css")}">')
    return f'''<!DOCTYPE html>
<html lang="{page.lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(page.title)}</title>
    <meta name="description" content="{esc(page.description)}">{author_meta}{robots}
    <link rel="canonical" href="{page.canonical_url}">{hreflang}
    <meta property="og:title" content="{esc(page.title)}">
    <meta property="og:description" content="{esc(page.description)}">
    <meta property="og:type" content="{page.og_type}">
    <meta property="og:url" content="{page.url}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:image:width" content="{OG_IMAGE_SIZE[0]}">
    <meta property="og:image:height" content="{OG_IMAGE_SIZE[1]}">
    <meta property="og:image:alt" content="{esc(og_alt)}">
    <meta property="og:site_name" content="PugliAI">
    <meta property="og:locale" content="{locale}">{alternate_og}
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(page.title)}">
    <meta name="twitter:description" content="{esc(page.description)}">
    <meta name="twitter:image" content="{og_image}">
    <meta name="twitter:image:alt" content="{esc(og_alt)}">
    <meta name="twitter:site" content="@PugliAI">
    <meta name="theme-color" content="{page.theme_color}">
    <link rel="icon" href="/favicon.ico" type="image/x-icon">
    <link rel="icon" href="/src/assets/img/brand/pugliai-symbol.svg" type="image/svg+xml">
    <link rel="preload" href="{p}src/assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>{page.early_head}
    {stylesheet_markup('/' + page.stylesheet.lstrip('/') if page.inline_styles else p + versioned_asset(page.stylesheet), page.inline_styles)}{interior_styles}{optical_preload}
    {ga_snippet()}{ld}{page.extra_head}
    {stylesheet_markup(versioned_asset('/src/assets/css/brand.css'), page.inline_styles)}
</head>'''


def shell(page, body_html):
    # Use canonical home links in breadcrumbs, article bodies and landing pages.
    home = '/en/' if page.lang == 'en' else '/'
    body_html = body_html.replace('href="index.html"', f'href="{home}"').replace('href="../index.html"', 'href="/"')
    body_html = responsive_images(body_html)
    if not page.standalone_body:
        body_html = optical_header(body_html, 'has-sticky-cta' in page.body_class)
    p = page.prefix
    nav = '' if page.own_header else '\n    ' + navigation_fallback(page)
    scripts = ''
    if not page.own_header:
        scripts += f'\n    <script src="{p}{versioned_asset("src/assets/js/navigation.js")}" defer></script>'
    scripts += f'\n    <script src="{p}{versioned_asset("src/assets/js/consent.js")}" defer></script>'
    scripts += f'\n    <script src="{p}{versioned_asset("src/assets/js/lead-attribution.js")}" defer></script>'
    if page.form_source == 'contatti':
        scripts += f'\n    <script src="{p}{versioned_asset("src/assets/js/process-intake.js")}" defer></script>'
    if page.form_source:
        scripts += f'\n    <script src="{p}{versioned_asset("src/assets/js/form-security.js")}" defer></script>'
    if page.extra_scripts:
        scripts += '\n    ' + page.extra_scripts
    if page.chat:
        scripts += (f'\n    <script src="https://chatniuexa.onrender.com/widget.js" '
                    f'data-chatbot-id="{CHATBOT_IDS[page.lang]}" defer></script>'
                    f'\n    <script src="{p}{versioned_asset("src/assets/js/pugliai-chat.js")}" defer></script>')
    if not page.standalone_body:
        scripts += f'\n    <script type="module" src="{p}{versioned_asset("src/assets/js/cinematic/interior.js")}"></script>'
    classes = page.body_class if page.standalone_body else ('cinematic-interior ' + page.body_class).strip()
    body_cls = f' class="{classes}"' if classes else ''
    main_cls = f' class="{page.main_class}"' if page.main_class else ''
    if page.standalone_body:
        return f'{head(page)}\n<body{body_cls}>\n{body_html}\n{scripts}\n</body>\n</html>\n'
    motion_label = 'Pause effects' if page.lang == 'en' else 'Pausa effetti'
    motion_controls = ('\n    <button class="motion-toggle" type="button" aria-pressed="false" hidden>'
                       '<span class="motion-toggle-icon" aria-hidden="true">Ⅱ</span>'
                       f'<span class="motion-toggle-label">{motion_label}</span></button>'
                       '\n    <span class="motion-progress" aria-hidden="true"></span>')
    optical_background = any(marker in body_html for marker in ('class="page-head', 'class="article-hero', 'success-hero')) or 'has-sticky-cta' in page.body_class
    return (f'{head(page, optical_background)}\n<body{body_cls}>{nav}{motion_controls}\n    <main id="main-content"{main_cls}>\n{body_html}\n    </main>\n    '
            f'{footer(page)}{page.sticky_cta}{scripts}\n</body>\n</html>\n')
