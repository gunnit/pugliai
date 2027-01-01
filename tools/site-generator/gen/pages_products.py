"""Products hub + product pages (IT/EN)."""
from .html import *
from .site import ld_product, modified_date_text, SITE, url_of
from .templates import detail_page
from .offer_links import enquiry_url, tier_offers

IMG_WORK = 'src/assets/img/2026/officina.jpg'
IMG_DESK = 'src/assets/img/2026/scrivania.jpg'
IMG_MEET = 'src/assets/img/2026/incontro.jpg'


def _pg(lang, path):
    class P:  # minimal stand-in for ld_* helpers before the Page exists
        pass
    p = P(); p.lang = lang; p.url = url_of(path)
    return p


BAND = {
    'it': ('band', 'On-premise', 'Più controllo sui tuoi dati.', 'Modelli e documenti possono restare sui tuoi server. Definiamo il perimetro dei dati e le eventuali integrazioni esterne; la conformità a GDPR e AI Act richiede una valutazione del caso d’uso, delle responsabilità e delle misure adottate.', 'Richiedi una demo', enquiry_url('it', 'demo', request='demo'), ['Elaborazione locale', 'Accessi tracciati', 'Integrazioni sotto controllo'], IMG_WORK),
    'en': ('band', 'On-premise', 'More control over your data.', 'Models and documents can stay on your servers. We define the data boundary and any external integrations; GDPR and AI Act compliance requires an assessment of the use case, responsibilities and measures in place.', 'Request a demo', enquiry_url('en', 'demo', request='demo'), ['Local processing', 'Logged access', 'Controlled integrations'], IMG_WORK),
}


# ---------------------------------------------------------------- prodotti / products

def prodotti(lang):
    if lang == 'it':
        products = [
            ('mic', 'VoiceAI On-Premise', 'Assistente vocale per il centralino e il servizio clienti. Starter risponde in italiano in orario d’ufficio. Dal piano Business risponde anche in inglese, 24 ore su 24.', ['Risposta automatica in italiano naturale', 'Integrazione con CRM, gestionale e ticketing', 'Latenza misurata sul carico concordato', 'Controllo degli accessi e trattamento locale'], 'voiceai-on-premise.html', 'Scopri VoiceAI', 'da €25.000'),
            ('book', 'KnowledgeAI Enterprise', 'Chat aziendale che interroga i tuoi documenti (manuali, contratti, procedure) con tecnologia RAG. Risposte corredate di riferimenti ai documenti, da verificare nel contesto della richiesta.', ['PDF, Word, Excel, email e database indicizzati', 'Riferimenti ai documenti consultati', 'Permessi per ruolo e per documento', 'Tracciabilità completa delle richieste'], 'knowledgeai-enterprise.html', 'Scopri KnowledgeAI', 'da €30.000'),
            ('plug', 'Hosting MCP', 'Il tuo assistente AI può consultare il gestionale per dirti se un ordine è partito. Gestiamo il server MCP in azienda o nel tuo cloud privato.', ['Connettori per gestionale, CRM e documenti', 'Aggiornamenti e monitoraggio', 'Permessi per ogni operazione', 'Registro degli accessi'], 'hosting-mcp.html', 'Vedi i piani di hosting MCP', 'da €290/mese'),
            ('bolt', 'Agenti AI autonomi', 'Agenti che leggono i dati dai tuoi sistemi, pianificano ed eseguono attività complete su più strumenti, con supervisione umana sui passaggi critici.', ['Processi eseguiti end-to-end', 'Integrazione con i tuoi strumenti tramite MCP', 'Supervisione umana sui passaggi critici', 'Registro completo delle attività'], 'agenti-ai.html', 'Scopri gli agenti AI', 'da €490 al mese per agente'),
        ]
        spec = dict(
            path='prodotti.html', alt='en/products.html', chat=True,
            title='Prodotti AI on-premise: VoiceAI, KnowledgeAI, MCP | PugliAI',
            description='Quattro prodotti AI sui server della tua azienda: VoiceAI On-Premise, KnowledgeAI Enterprise, hosting MCP e agenti autonomi. Accessi e integrazioni controllati.',
            eyebrow='Prodotti on-premise', h1='Soluzioni AI pronte, installate sui tuoi server.',
            lead='Quattro prodotti che girano nella tua infrastruttura: elaborazione locale, integrazioni controllate e costi definiti in anticipo.',
            cta=('Richiedi una demo', enquiry_url(lang, 'demo', request='demo')), ghost=('On-premise o cloud?', '#confronto'),
            image=(IMG_WORK, 'Tecnica che controlla un tablet accanto a una macchina utensile in officina'), glass=('Server MCP · esempio', ['Connettori: gestionale, CRM, PEC, archivio', 'Aggiornamenti e monitoraggio inclusi']),
            sections=[
                ('answer', '<strong>PugliAI offre quattro prodotti AI on-premise per le PMI italiane</strong>: VoiceAI, KnowledgeAI Enterprise, hosting MCP e agenti AI autonomi. «On-premise» significa che il software gira sui server dell’azienda; è disponibile anche il cloud privato. I flussi verso servizi esterni dipendono da modelli, connettori e configurazione scelti.',
                 [('VoiceAI On-Premise', 'Centralino intelligente e servizio clienti vocale, integrato con CRM, gestionale e ticketing. Licenza una tantum per Starter €25.000, Business €45.000, Enterprise da €75.000. Chiedi il costo del supporto annuale.'),
                  ('KnowledgeAI Enterprise', 'Chat sui documenti aziendali con tecnologia RAG e fonti citate. Licenza una tantum per Team €30.000, Business €55.000, Enterprise da €85.000. Chiedi il costo del supporto annuale.'),
                  ('Hosting MCP', 'Server MCP gestiti in azienda o nel tuo cloud privato, con aggiornamenti e monitoraggio. Da €290 al mese.'),
                  ('Agenti AI autonomi', 'Eseguono processi end-to-end sui tuoi strumenti tramite MCP, con supervisione umana. Da €490 al mese per agente, hosting MCP escluso.'),
                  ('Dove girano', 'Sui server dell’azienda o in cloud privato europeo. Il perimetro locale e le integrazioni esterne vengono definiti nel progetto.'),
                  ('Supporto alla conformità', 'Registro delle attività e controllo degli accessi. Obblighi GDPR e AI Act da valutare per uso, dati e ruoli coinvolti.')],
                 f'A cura del team PugliAI · Prezzi IVA esclusa · Aggiornato il {modified_date_text("prodotti.html", lang)}'),
                ('services', 'I prodotti', 'Quattro soluzioni per la tua azienda.', 'Acquistabili singolarmente o insieme ai percorsi di consulenza.', products),
                ('table', 'Confronto', 'On-premise o cloud: le differenze che contano.', None, ['', 'On-premise PugliAI', 'Cloud di terzi'], [
                    ('Dove vengono elaborati i dati', 'Sui tuoi server e negli eventuali servizi esterni collegati', 'Sui server dei fornitori coinvolti'),
                    ('Latenza', 'Dipende da hardware, modello e carico locale', 'Dipende da servizio, carico e connessione'),
                    ('GDPR e AI Act', 'Valutazione di uso, dati, ruoli e misure locali', 'Valutazione di uso, dati, ruoli, fornitori e trasferimenti'),
                    ('Costi', 'Progetto e gestione definiti nel preventivo', 'Abbonamento, consumo o accordo con il fornitore')], 'confronto'),
                BAND['it'],
                ('faq', [
                    ('Cosa sono i prodotti AI on-premise?', 'Soluzioni di intelligenza artificiale installate nell’infrastruttura IT della tua azienda. L’elaborazione può restare locale, ma eventuali modelli cloud, connettori o servizi esterni vanno valutati per conoscere tutti i flussi di dati.'),
                    ('Perché scegliere l’on-premise invece del cloud?', 'Per avere controllo diretto su dati, accessi e infrastruttura e ridurre la dipendenza dalla connessione per le funzioni locali. La scelta dipende da dati trattati, integrazioni, competenze IT e costi; l’on-premise non rende automaticamente conforme un trattamento.'),
                    ('L’on-premise garantisce la conformità a GDPR e AI Act?', '<p>No. L’hosting locale è una scelta tecnica, non una certificazione di conformità. Occorre valutare finalità e basi giuridiche, ruoli, misure di sicurezza, diritti delle persone e, per l’AI Act, tipo di sistema e obblighi applicabili. Riferimenti: <a href="https://eur-lex.europa.eu/eli/reg/2016/679/oj/ita">GDPR</a> e <a href="https://eur-lex.europa.eu/eli/reg/2024/1689/oj/ita">AI Act</a>.</p>'),
                    ('Quanto costano i prodotti on-premise di PugliAI?', 'La licenza una tantum parte da €25.000 per VoiceAI e da €30.000 per KnowledgeAI. Le versioni Enterprise partono rispettivamente da €75.000 e €85.000. Per il supporto annuale chiedi un preventivo. L’hosting MCP parte da €290 al mese e gli agenti autonomi da €490 al mese per agente, hosting escluso. Prezzi IVA esclusa.'),
                    ('Posso collegare l’AI al gestionale che uso già?', '<p>Verifichiamo la versione del gestionale, i permessi e le funzioni disponibili per il collegamento. Se manca un connettore adatto, valutiamo lo <a href="sviluppo-mcp.html">sviluppo di un server MCP su misura</a>. Con l’<a href="hosting-mcp.html">hosting MCP</a> ci occupiamo anche di installazione, aggiornamenti e monitoraggio.</p>'),
                    ('Serve hardware dedicato?', 'Per VoiceAI e KnowledgeAI serve un server con GPU; forniamo i requisiti oppure un server preconfigurato in opzione. L’hosting MCP e gli agenti possono girare anche su un cloud privato europeo che controlli tu.')]),
                ('cta_default',),
            ])
        page, body = detail_page(lang, spec)
        page.jsonld.append({'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Prodotti AI on-premise PugliAI', 'url': page.url, 'numberOfItems': 4, 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'VoiceAI On-Premise', 'url': url_of('voiceai-on-premise.html')},
            {'@type': 'ListItem', 'position': 2, 'name': 'KnowledgeAI Enterprise', 'url': url_of('knowledgeai-enterprise.html')},
            {'@type': 'ListItem', 'position': 3, 'name': 'Hosting MCP gestito', 'url': url_of('hosting-mcp.html')},
            {'@type': 'ListItem', 'position': 4, 'name': 'Agenti AI autonomi', 'url': url_of('agenti-ai.html')}]})
        return page, body
    products = [
        ('mic', 'VoiceAI On-Premise', 'A voice assistant for your switchboard and customer service team. Starter answers in Italian during office hours. Business adds English and 24/7 coverage.', ['Automated call answering and transcription', 'Integration with CRM, ERP and ticketing', 'Latency measured on the agreed workload', 'Access control and local processing'], 'voiceai-on-premise.html', 'Explore VoiceAI', 'from €25,000'),
        ('book', 'KnowledgeAI Enterprise', 'A company chat that queries your documents (manuals, contracts, procedures) with RAG technology. Answers with document references to verify in the context of the request.', ['PDF, Word, Excel, email and databases indexed', 'References to the documents consulted', 'Permissions per role and per document', 'Full traceability of requests'], 'knowledgeai-enterprise.html', 'Explore KnowledgeAI', 'from €30,000'),
        ('plug', 'MCP Hosting', 'Your AI assistant can check your order system and tell you if an order has shipped. We manage the MCP server on your premises or in your private cloud.', ['Connectors for ERP, CRM and documents', 'Updates and monitoring', 'Permissions for each action', 'Access log'], 'mcp-hosting.html', 'See MCP hosting plans', 'from €290/month'),
        ('bolt', 'Autonomous AI agents', 'Agents that read data from your systems, plan and execute complete tasks across several tools, with human oversight on critical steps.', ['End-to-end processes', 'Integration with your tools via MCP', 'Human oversight on critical steps', 'Full activity log'], 'ai-agents.html', 'Explore AI agents', 'from €490 per agent per month'),
    ]
    spec = dict(
        path='en/products.html', alt='prodotti.html', chat=True,
        title='On-premise AI products: VoiceAI, KnowledgeAI, MCP | PugliAI',
        description='Four AI products installed on your servers: VoiceAI On-Premise, KnowledgeAI Enterprise, MCP hosting and autonomous agents. Controlled access and integrations.',
        eyebrow='On-premise products', h1='Ready-made AI solutions, installed on your servers.',
        lead='Four products that run inside your infrastructure: local processing, controlled integrations and costs set upfront.',
        cta=('Request a demo', enquiry_url(lang, 'demo', request='demo')), ghost=('On-premise or cloud?', '#comparison'),
        image=(IMG_WORK, 'Technician checking a tablet next to a machine tool in a workshop'), glass=('MCP server · sample', ['Connectors: ERP, CRM, certified email, archive', 'Updates and monitoring included']),
        sections=[
            ('answer', '<strong>PugliAI offers four on-premise AI products for Italian SMEs</strong>: VoiceAI, KnowledgeAI Enterprise, MCP hosting and autonomous AI agents. “On-premise” means the software runs on the company’s servers; private cloud is also available. Data flows to external services depend on the models, connectors and configuration selected.',
             [('VoiceAI On-Premise', 'Intelligent switchboard and voice customer service, integrated with CRM, ERP and ticketing. One-off licences cost €25,000 for Starter and €45,000 for Business. Enterprise starts at €75,000. Ask for annual support costs.'),
              ('KnowledgeAI Enterprise', 'Chat with company documents using RAG technology and cited sources. One-off licences cost €30,000 for Team and €55,000 for Business. Enterprise starts at €85,000. Ask for annual support costs.'),
              ('MCP Hosting', 'Managed MCP servers on your premises or in your private cloud, with updates and monitoring. From €290 per month.'),
              ('Autonomous AI agents', 'Run end-to-end processes on your tools via MCP, with human oversight. From €490 per agent per month, excluding MCP hosting.'),
              ('Where they run', 'On the company’s servers or in a European private cloud. The local data boundary and external integrations are defined for each project.'),
              ('Compliance support', 'Activity log and access control. GDPR and AI Act obligations must be assessed for the use, data and roles involved.')],
             f'By the PugliAI team · Prices exclude VAT · Updated on {modified_date_text("en/products.html", lang)}'),
            ('services', 'The products', 'Four solutions for your business.', 'Available individually or together with the consulting programmes.', products),
            ('table', 'Comparison', 'On-premise or cloud: the differences that matter.', None, ['', 'PugliAI on-premise', 'Third-party cloud'], [
                ('Where data is processed', 'On your servers and by any connected external services', 'On the servers of the providers involved'),
                ('Latency', 'Depends on hardware, model and local load', 'Depends on service, load and connection'),
                ('GDPR and AI Act', 'Assess use, data, roles and local safeguards', 'Assess use, data, roles, vendors and transfers'),
                ('Costs', 'Project and operation specified in the quote', 'Subscription, usage or vendor agreement')], 'comparison'),
            BAND['en'],
            ('faq', [
                ('What are on-premise AI products?', 'Artificial-intelligence solutions installed in your company’s IT infrastructure. Processing can stay local, but any cloud models, connectors or external services must be assessed to understand all data flows.'),
                ('Why choose on-premise over the cloud?', 'For direct control over data, access and infrastructure, and less dependence on connectivity for local functions. The choice depends on the data, integrations, IT capabilities and costs; on-premise deployment does not automatically make processing compliant.'),
                ('Does on-premise deployment guarantee GDPR and AI Act compliance?', '<p>No. Local hosting is a technical choice, not a compliance certification. Purposes and lawful bases, roles, security measures, individual rights and, under the AI Act, the system type and applicable obligations must be assessed. References: <a href="https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng">GDPR</a> and <a href="https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng">AI Act</a>.</p>'),
                ('How much do PugliAI’s on-premise products cost?', 'One-off licences start at €25,000 for VoiceAI and €30,000 for KnowledgeAI. Enterprise versions start at €75,000 and €85,000 respectively. Ask for a quote for annual support. MCP hosting starts at €290 per month. Autonomous agents start at €490 per agent per month, excluding hosting. Prices exclude VAT.'),
                ('Can I connect AI to my existing business software?', '<p>We check the software version, permissions and available integration options. If there is no suitable connector, we assess whether you need <a href="mcp-development.html">custom MCP server development</a>. With <a href="mcp-hosting.html">MCP hosting</a>, we also handle installation, updates and monitoring.</p>'),
                ('Is dedicated hardware required?', 'VoiceAI and KnowledgeAI need a server with a GPU; we provide the requirements or an optional pre-configured server. MCP hosting and agents can also run on a European private cloud you control.')]),
            ('cta_default',),
        ])
    page, body = detail_page(lang, spec)
    page.jsonld.append({'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'PugliAI on-premise AI products', 'url': page.url, 'numberOfItems': 4, 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'VoiceAI On-Premise', 'url': url_of('en/voiceai-on-premise.html')},
        {'@type': 'ListItem', 'position': 2, 'name': 'KnowledgeAI Enterprise', 'url': url_of('en/knowledgeai-enterprise.html')},
        {'@type': 'ListItem', 'position': 3, 'name': 'Managed MCP hosting', 'url': url_of('en/mcp-hosting.html')},
        {'@type': 'ListItem', 'position': 4, 'name': 'Autonomous AI agents', 'url': url_of('en/ai-agents.html')}]})
    return page, body


# ---------------------------------------------------------------- VoiceAI

def voiceai(lang):
    if lang == 'it':
        spec = dict(
            path='voiceai-on-premise.html', alt='en/voiceai-on-premise.html', chat=False,
            title='VoiceAI On-Premise: assistente vocale AI aziendale | PugliAI',
            description='Assistente vocale sui tuoi server. Starter da €25.000 in italiano in orario d’ufficio. Business a €45.000 con italiano e inglese 24 ore su 24.',
            eyebrow='Prodotto on-premise', h1='VoiceAI On-Premise: l’assistente vocale che risponde per la tua azienda.',
            lead='Centralino intelligente e trascrizione delle chiamate. Servizio clienti 24 ore su 24 dal piano Business. Motore vocale sui tuoi server, con integrazioni definite nel progetto.',
            cta=('Richiedi una demo di VoiceAI', enquiry_url(lang, 'voiceai', request='demo')), ghost=('Vedi i prezzi', '#prezzi'),
            image=(IMG_MEET, 'Due persone a colloquio di lavoro a un tavolo davanti a una finestra'), glass=('Chiamata in corso · esempio', ['Richiesta riconosciuta: stato ordine', 'Dati letti dal gestionale', 'Passaggio a operatore non necessario']),
            breadcrumb=[('Home', 'index.html'), ('Prodotti', 'prodotti.html'), ('VoiceAI On-Premise', '')], crumb_urls=['index.html', 'prodotti.html', 'voiceai-on-premise.html'],
            sections=[
                ('answer', '<strong>Trascrizione di esempio con dati inventati.</strong> «Buongiorno, è partito l’ordine 482?»',
                 [('Verifica', 'Dopo aver verificato l’identità e i permessi del chiamante, VoiceAI consulta lo stato della spedizione.'),
                  ('Risposta', '«Il ritiro è previsto oggi alle 16. Vuole parlare con la logistica per cambiare l’orario?»'),
                  ('Passaggio a un operatore', 'Se il cliente vuole modificare il ritiro o il gestionale non risponde, VoiceAI propone il trasferimento e lascia invariato l’ordine.')],
                 link('Come si collega il gestionale', 'sviluppo-mcp.html')),
                ('features', 'Casi d’uso', 'Cosa fa VoiceAI per la tua azienda.', 'Gestisce le comunicazioni vocali con elaborazione locale e accessi controllati.', [
                    ('phone', 'Centralino intelligente', 'Risponde alle chiamate, smista ai reparti giusti, prende appuntamenti e gestisce le richieste ricorrenti in autonomia.'),
                    ('clock', 'Servizio clienti 24 ore su 24', 'Risolve le richieste di primo livello, raccoglie le informazioni per i casi complessi e passa la chiamata a un operatore quando serve.'),
                    ('doc', 'Trascrizione e archivio', 'Trascrive e analizza le conversazioni, estrae i dati utili e archivia tutto con la riservatezza richiesta dai settori regolamentati.'),
                    ('globe', 'Italiano e inglese', 'Voce naturale in italiano, inglese fluente per la clientela internazionale, riconoscimento automatico della lingua. Altre lingue su richiesta.'),
                    ('plug', 'Integrazione con i sistemi', 'Crea contatti, aggiorna ticket e sincronizza i dati con CRM, gestionale e agenda in tempo reale.'),
                    ('chart', 'Cruscotto e report', 'Monitoraggio in tempo reale di chiamate, risoluzioni e tempi, con report periodici per la direzione.')], 3),
                ('features_white', 'Perché on-premise', 'Sei ragioni per tenere le voci dei clienti in azienda.', None, [
                    ('lock', 'Sovranità dei dati', 'Il motore vocale elabora le conversazioni sui tuoi server. Telefonia, CRM e altre integrazioni richiedono una verifica dei rispettivi flussi di dati.'),
                    ('bolt', 'Elaborazione locale', 'Tempi di risposta da validare su hardware, modello, rete e numero di chiamate contemporanee previsti.'),
                    ('shield', 'Controlli per la protezione dei dati', 'Registro delle attività, conservazione e cancellazione configurabili. Basi giuridiche, informative e procedure vanno definite e verificate nel progetto.'),
                    ('wallet', 'Costi prevedibili', 'Investimento iniziale e manutenzione fissa: nessun costo per minuto o per chiamata.'),
                    ('server', 'Funzioni locali', 'Il motore vocale può funzionare senza accesso a internet. Telefonia e integrazioni mantengono i propri requisiti di connettività.'),
                    ('hand', 'Controllo dell’infrastruttura', 'Gestisci i server e puoi valutare componenti sostituibili. Licenze e servizi collegati restano soggetti alle condizioni dei fornitori.')], 3),
                ('packages', 'Prezzi', 'Scegli in base al numero di linee.', 'Licenze una tantum, IVA esclusa. Chiedi il costo del supporto annuale. Il server è incluso in Enterprise e disponibile su richiesta per gli altri piani.', [
                    ('Starter', '€25.000', '1 linea', 'Per iniziare con l’automazione vocale.', ['Orario d’ufficio (8:00–18:00)', 'Solo italiano', 'Integrazione CRM di base', 'Cruscotto analitico', 'Formazione del team (4 ore)'], enquiry_url(lang, 'voiceai', 'starter', 'quote'), 'Richiedi un preventivo'),
                    ('Business', '€45.000', '5 linee', 'Per volumi di chiamate medio-alti.', ['24 ore su 24, 7 giorni su 7', 'Italiano e inglese', 'Integrazione CRM e gestionale', 'Report personalizzati', 'Formazione del team (8 ore)'], enquiry_url(lang, 'voiceai', 'business', 'demo'), 'Richiedi una demo'),
                    ('Enterprise', 'da €75.000', 'linee illimitate', 'Per organizzazioni con più sedi.', ['Livello di servizio garantito', 'Più lingue e voce personalizzata', 'Integrazioni su misura senza limiti', 'Supporto dedicato', 'Server preconfigurato incluso'], enquiry_url(lang, 'voiceai', 'enterprise', 'quote'), 'Richiedi un preventivo')], 'Abbinando VoiceAI a KnowledgeAI Enterprise si ottiene uno sconto del 15% sul totale.', ('Scopri KnowledgeAI', 'knowledgeai-enterprise.html'), 'prezzi'),
                ('specs', 'Specifiche', 'Cosa serve per l’installazione.', None, [
                    ('Requisiti hardware', ['GPU NVIDIA RTX 4090 (consigliata) o A100, 24 GB di VRAM', 'RAM 64 GB (128 GB consigliati)', 'Archiviazione 1 TB NVMe SSD', 'CPU 16+ core', 'Rete locale 1 Gbps', 'Server preconfigurato disponibile in opzione']),
                    ('Integrazioni supportate', ['Telefonia: SIP trunk, PBX, VoIP', 'CRM: Salesforce, HubSpot, Zoho, Pipedrive', 'Gestionali: Zucchetti, TeamSystem, SAP, Odoo', 'Ticketing: Zendesk, Freshdesk, ServiceNow', 'Agende: Google, Outlook, Calendly', 'API REST e webhook per sistemi su misura'])]),
                ('faq', [
                    ('Quanto costa VoiceAI On-Premise?', 'Starter costa €25.000 per una linea in orario d’ufficio. Business costa €45.000 per cinque linee attive 24 ore su 24. Enterprise parte da €75.000 con linee illimitate e server incluso. Prezzi IVA esclusa.'),
                    ('Come si integra con il mio centralino?', 'Tramite SIP trunk, PBX o VoIP. Durante l’installazione configuriamo lo smistamento, gli orari e i casi in cui passare la chiamata a un operatore.'),
                    ('Quanto tempo serve per attivarlo?', 'La stima iniziale è di 4–6 settimane, comprese integrazioni e formazione. La pianificazione viene confermata dopo la verifica di hardware, accessi, dati e sistemi da collegare.'),
                    ('I dati vocali restano davvero in azienda?', 'Riconoscimento vocale, sintesi e trascrizione possono girare sul server aziendale o in un cloud privato. I flussi verso telefonia, CRM e altri servizi collegati vengono definiti nella configurazione: l’installazione locale da sola non esclude trasferimenti esterni.')]),
                ('cta_default',),
            ])
        ld = [ld_product(_pg(lang, 'voiceai-on-premise.html'), 'VoiceAI On-Premise', spec['description'], tier_offers([('Starter', 25000), ('Business', 45000)], ('Enterprise', 75000)), 'Voice AI')]
    else:
        spec = dict(
            path='en/voiceai-on-premise.html', alt='voiceai-on-premise.html', chat=False,
            title='VoiceAI On-Premise: AI voice assistant | PugliAI',
            description='Voice AI on your servers. Starter costs €25,000 for Italian during office hours. Business costs €45,000 for Italian and English around the clock.',
            eyebrow='On-premise product', h1='VoiceAI On-Premise: the voice assistant that answers for your company.',
            lead='Intelligent switchboard and call transcription, with 24/7 customer service from the Business plan. Voice engine on your servers, with integrations defined for the project.',
            cta=('Request a VoiceAI demo', enquiry_url(lang, 'voiceai', request='demo')), ghost=('See pricing', '#pricing'),
            image=(IMG_MEET, 'Two people in a business conversation at a table by a window'), glass=('Call in progress · sample', ['Request recognised: order status', 'Data read from the ERP', 'No hand-off needed']),
            breadcrumb=[('Home', 'index.html'), ('Products', 'products.html'), ('VoiceAI On-Premise', '')], crumb_urls=['en/index.html', 'en/products.html', 'en/voiceai-on-premise.html'],
            sections=[
                ('answer', '<strong>Fictional call transcript.</strong> “Hello, has order 482 shipped?”',
                 [('Check', 'After verifying the caller’s identity and permissions, VoiceAI looks up the shipment status.'),
                  ('Reply', '“Pickup is scheduled for 4 pm today. Would you like to speak to logistics about changing the time?”'),
                  ('Handoff', 'If the caller wants to reschedule or the system is unavailable, VoiceAI offers to transfer the call and leaves the order unchanged.')],
                 link('How to connect an order system', 'mcp-development.html')),
                ('features', 'Use cases', 'What VoiceAI does for your company.', 'It handles voice communications with local processing and controlled access.', [
                    ('phone', 'Intelligent switchboard', 'Answers calls, routes them to the right department, books appointments and handles recurring requests on its own.'),
                    ('clock', '24/7 customer service', 'Resolves first-level requests, collects information for complex cases and hands the call to an operator when needed.'),
                    ('doc', 'Transcription and archive', 'Transcribes and analyses conversations, extracts useful data and archives everything with the confidentiality regulated sectors require.'),
                    ('globe', 'Italian and English', 'Natural Italian voice, fluent English for international customers, automatic language detection. Other languages on request.'),
                    ('plug', 'Systems integration', 'Creates contacts, updates tickets and syncs data with CRM, ERP and calendars in real time.'),
                    ('chart', 'Dashboard and reports', 'Real-time monitoring of calls, resolutions and timing, with periodic reports for management.')], 3),
                ('features_white', 'Why on-premise', 'Six reasons to keep customers’ voices in the company.', None, [
                    ('lock', 'Data sovereignty', 'The voice engine processes conversations on your servers. Telephony, CRM and other integrations require a review of their respective data flows.'),
                    ('bolt', 'Local processing', 'Response times to validate against the planned hardware, model, network and number of concurrent calls.'),
                    ('shield', 'Data protection controls', 'Activity log, configurable retention and deletion. Lawful bases, privacy notices and procedures must be defined and verified for the project.'),
                    ('wallet', 'Predictable costs', 'Upfront investment and fixed maintenance: no cost per minute or per call.'),
                    ('server', 'Local functions', 'The voice engine can run without internet access. Telephony and integrations retain their own connectivity requirements.'),
                    ('hand', 'Infrastructure control', 'You manage the servers and can evaluate replaceable components. Licences and connected services remain subject to vendor terms.')], 3),
                ('packages', 'Pricing', 'Choose a plan by number of lines.', 'One-off licence prices exclude VAT. Ask for annual support costs. Enterprise includes a server. Other plans can include one on request.', [
                    ('Starter', '€25,000', '1 line', 'To start with voice automation.', ['Office hours (8:00–18:00)', 'Italian only', 'Basic CRM integration', 'Analytics dashboard', 'Team training (4 hours)'], enquiry_url(lang, 'voiceai', 'starter', 'quote'), 'Request a quote'),
                    ('Business', '€45,000', '5 lines', 'For medium-to-high call volumes.', ['24/7', 'Italian and English', 'CRM and ERP integration', 'Custom reports', 'Team training (8 hours)'], enquiry_url(lang, 'voiceai', 'business', 'demo'), 'Request a demo'),
                    ('Enterprise', 'from €75,000', 'unlimited lines', 'For organisations with several sites.', ['Guaranteed service level', 'More languages and custom voice', 'Unlimited custom integrations', 'Dedicated support', 'Pre-configured server included'], enquiry_url(lang, 'voiceai', 'enterprise', 'quote'), 'Request a quote')], 'Combining VoiceAI with KnowledgeAI Enterprise gives a 15% discount on the total.', ('Explore KnowledgeAI', 'knowledgeai-enterprise.html'), 'pricing'),
                ('specs', 'Specifications', 'What the installation requires.', None, [
                    ('Hardware requirements', ['NVIDIA RTX 4090 (recommended) or A100 GPU, 24 GB VRAM', '64 GB RAM (128 GB recommended)', '1 TB NVMe SSD storage', '16+ core CPU', '1 Gbps local network', 'Pre-configured server available as an option']),
                    ('Supported integrations', ['Telephony: SIP trunk, PBX, VoIP', 'CRM: Salesforce, HubSpot, Zoho, Pipedrive', 'ERP: Zucchetti, TeamSystem, SAP, Odoo', 'Ticketing: Zendesk, Freshdesk, ServiceNow', 'Calendars: Google, Outlook, Calendly', 'REST APIs and webhooks for custom systems'])]),
                ('faq', [
                    ('How much does VoiceAI On-Premise cost?', 'Starter costs €25,000 for one line during office hours. Business costs €45,000 for five lines operating 24/7. Enterprise starts at €75,000 with unlimited lines and a server included. Prices exclude VAT.'),
                    ('How does it integrate with my switchboard?', 'Through SIP trunk, PBX or VoIP. During installation we configure routing, hours and the cases in which to hand the call to an operator.'),
                    ('How long does activation take?', 'The initial estimate is 4–6 weeks, including integrations and training. The schedule is confirmed after reviewing hardware, access, data and the systems to connect.'),
                    ('Does voice data really stay in the company?', 'Speech recognition, synthesis and transcription can run on the company server or in a private cloud. Flows to telephony, CRM and other connected services are defined in the configuration: local installation alone does not exclude external transfers.')]),
                ('cta_default',),
            ])
        ld = [ld_product(_pg(lang, 'en/voiceai-on-premise.html'), 'VoiceAI On-Premise', spec['description'], tier_offers([('Starter', 25000), ('Business', 45000)], ('Enterprise', 75000)), 'Voice AI')]
    return detail_page(lang, spec, ld)


# ---------------------------------------------------------------- KnowledgeAI

def knowledgeai(lang):
    if lang == 'it':
        spec = dict(
            path='knowledgeai-enterprise.html', alt='en/knowledgeai-enterprise.html', chat=False,
            title='KnowledgeAI Enterprise: chat RAG on-premise | PugliAI',
            description='Chat aziendale che interroga manuali, contratti e procedure con tecnologia RAG, sui tuoi server: fonte citata, permessi per ruolo. Da €30.000.',
            eyebrow='Prodotto on-premise', h1='KnowledgeAI Enterprise: le risposte sono nei tuoi documenti.',
            lead='Una chat che interroga manuali, contratti e procedure con tecnologia RAG e collega le risposte ai documenti consultati. Installata sui tuoi server, con permessi per ruolo e tracciabilità completa.',
            cta=('Richiedi una demo di KnowledgeAI', enquiry_url(lang, 'knowledgeai', request='demo')), ghost=('Vedi i prezzi', '#prezzi'),
            image=(IMG_DESK, 'Scrivania con computer portatile e quaderno di appunti'), glass=('Risposta · esempio', ['Domanda: garanzia sui pezzi di ricambio?', 'Fonte: Condizioni generali 2026, art. 7', 'Consultabile solo dal team commerciale']),
            breadcrumb=[('Home', 'index.html'), ('Prodotti', 'prodotti.html'), ('KnowledgeAI Enterprise', '')], crumb_urls=['index.html', 'prodotti.html', 'knowledgeai-enterprise.html'],
            sections=[
                ('answer', '<strong>Esempio su un documento inventato.</strong> «Quanto dura la garanzia sui ricambi?»',
                 [('Fonte', 'Condizioni generali 2026, articolo 7. «I ricambi della serie A sono coperti per 12 mesi dalla consegna.»'),
                  ('Risposta con riferimento', '«Per la serie A sono 12 mesi dalla consegna (art. 7). Per altre serie la fonte non indica una durata.»'),
                  ('Senza permessi', 'Se il ruolo non può leggere il documento e mancano altre fonti autorizzate, la risposta attesa è «Non ho una fonte consultabile per confermarlo».')],
                 link('Come verifichiamo gli accessi', 'architettura-tecnica.html')),
                ('features', 'Casi d’uso', 'Dove KnowledgeAI fa risparmiare tempo.', 'La conoscenza aziendale diventa accessibile con una domanda in linguaggio naturale.', [
                    ('book', 'Base di conoscenza interna', 'Procedure, regolamenti e buone pratiche interrogabili senza cercare tra i documenti. Utile per l’inserimento dei nuovi assunti.'),
                    ('cog', 'Documentazione tecnica', 'Tecnici e progettisti trovano specifiche, manuali e schemi senza sfogliare centinaia di PDF.'),
                    ('doc', 'Contratti e ufficio legale', 'Ricerca di clausole, confronto tra contratti, scadenze e rinnovi con riferimenti ai documenti, a supporto della verifica professionale.'),
                    ('users', 'Risorse umane', 'Risposte su ferie, permessi, welfare e procedure di rimborso senza passare dall’ufficio personale.'),
                    ('chart', 'Analisi e report', 'La direzione interroga report, analisi di mercato e dati storici per decidere rapidamente.'),
                    ('chat', 'Supporto interno al servizio clienti', 'Gli operatori trovano subito guide, storico dei casi e procedure di escalation.')], 3),
                ('steps', 'Come funziona la tecnologia RAG', 'Cerca nei tuoi documenti, poi genera la risposta.', 'RAG (Retrieval Augmented Generation) fornisce al modello passaggi recuperati dai tuoi documenti. La qualità dipende dalle fonti, dal recupero e dalla generazione: le citazioni aiutano a verificarla, ma non escludono errori.', [
                    ('Indicizzazione', 'PDF, Word, email e database vengono elaborati e indicizzati in un archivio vettoriale locale.'),
                    ('Ricerca semantica', 'Alla domanda, il sistema trova i passaggi più pertinenti anche senza le parole esatte.'),
                    ('Generazione con contesto', 'Il modello riceve i passaggi recuperati e viene configurato per basare la risposta su quel contesto.'),
                    ('Risposta con citazioni', 'I riferimenti permettono di aprire i passaggi recuperati e controllare se sostengono la risposta.')]),
                ('table', 'Criteri di scelta', 'Come confrontare un assistente sui documenti.', 'Le funzioni degli altri prodotti dipendono da piano e configurazione: verificare ogni alternativa sulla stessa prova.', ['', 'KnowledgeAI Enterprise', 'Cosa verificare in un’alternativa'], [
                    ('Fonte delle risposte', 'Documenti collegati al contesto del modello, con riferimenti', 'Fonti utilizzate, citazioni e gestione delle informazioni mancanti'),
                    ('Dove vanno i dati', 'Elaborazione locale; flussi dei connettori da definire', 'Luogo del trattamento, destinatari e conservazione'),
                    ('Controllo degli accessi', 'Permessi per ruolo, team e documento da configurare', 'Rispetto dei permessi originali e prove tra ruoli diversi'),
                    ('Tracciabilità', 'Registro di domande e documenti consultati', 'Contenuto, esportabilità e conservazione dei log')]),
                ('features_white', 'Funzioni', 'Pensato per l’uso in azienda.', None, [
                    ('lock', 'Permessi per ruolo', 'Ogni utente vede solo i documenti autorizzati. Integrazione con Active Directory, LDAP e SAML.'),
                    ('doc', 'Tutti i formati', 'PDF, Word, Excel, PowerPoint, email, HTML e Markdown, con riconoscimento del testo nelle scansioni e accesso ai database SQL.'),
                    ('plug', 'Connettori', 'SharePoint, Google Drive, Confluence, Notion e Dropbox, con indicizzazione automatica dei nuovi documenti.'),
                    ('eye', 'Tracciabilità completa', 'Registro di ogni domanda, risposta e documento consultato, esportabile per le verifiche GDPR.'),
                    ('chat', 'Più canali', 'Applicazione web, Slack, Microsoft Teams, widget da integrare nel sito e API REST.'),
                    ('chart', 'Analisi d’uso', 'Domande più frequenti, lacune nella documentazione e tendenze di utilizzo.')], 3),
                ('steps', 'Collaudo prima del rilascio', 'Una prova ripetibile sui tuoi documenti.', 'Definisci prima del test il campione, i criteri di accettazione e chi verifica le risposte. È un metodo di valutazione, non un risultato già ottenuto.', [
                    ('Prepara le domande', 'Raccogli richieste reali, risposte attese e passaggi di riferimento. Includi domande senza risposta nei documenti, versioni obsolete e ruoli con accessi diversi.'),
                    ('Misura qualità e fonti', 'Sul campione fisso conta risposte corrette, citazioni che sostengono la risposta e casi senza contesto gestiti correttamente. Riporta numeratore e totale, con revisione umana.'),
                    ('Prova permessi e carico', 'Verifica che un ruolo non recuperi documenti riservati ad altri. Registra errori e tempi di risposta mediani e al 95° percentile con il carico previsto.'),
                    ('Confronta tempo e costo', 'Misura il tempo per completare lo stesso compito prima e dopo, includendo la verifica umana. Considera implementazione, hardware e gestione nel costo totale.')]),
                ('links', 'Estendi il progetto', 'Documenti, voce e azioni collegate.', [
                    ('VoiceAI On-Premise', 'Porta le informazioni approvate nel servizio clienti vocale, definendo quando passare a un operatore.', 'voiceai-on-premise.html'),
                    ('Hosting MCP', 'Collega gli strumenti aziendali con permessi e registrazione degli accessi.', 'hosting-mcp.html'),
                    ('Agenti AI', 'Aggiungi azioni sui sistemi solo dopo avere definito approvazioni e controlli.', 'agenti-ai.html')]),
                ('packages', 'Prezzi', 'Tre formule in base a utenti e archivio.', 'Licenze una tantum, IVA esclusa. Nessun costo per singola domanda. Chiedi il costo del supporto annuale.', [
                    ('Team', '€30.000', 'fino a 50 utenti', 'Per un team o un reparto.', ['10 GB di documenti indicizzati', 'PDF, Word ed Excel', 'Applicazione web', 'Supporto via email', 'Formazione del team (4 ore)'], enquiry_url(lang, 'knowledgeai', 'team', 'quote'), 'Richiedi un preventivo'),
                    ('Business', '€55.000', 'fino a 200 utenti', 'Per aziende con esigenze di controllo degli accessi.', ['100 GB di documenti', 'Permessi per ruolo', 'Tutti i formati e riconoscimento del testo', 'Connettori SharePoint e Drive, Slack e Teams', 'Formazione del team (8 ore)'], enquiry_url(lang, 'knowledgeai', 'business', 'demo'), 'Richiedi una demo'),
                    ('Enterprise', 'da €85.000', 'utenti illimitati', 'Per organizzazioni con requisiti avanzati.', ['Archivio illimitato', 'Accesso unico (SSO) e Active Directory', 'Modelli personalizzati', 'Livello di servizio garantito e supporto dedicato', 'Server preconfigurato incluso'], enquiry_url(lang, 'knowledgeai', 'enterprise', 'quote'), 'Richiedi un preventivo')], 'Abbinando KnowledgeAI a VoiceAI On-Premise si ottiene uno sconto del 15% sul totale.', ('Scopri VoiceAI', 'voiceai-on-premise.html'), 'prezzi'),
                ('specs', 'Specifiche', 'Cosa serve per l’installazione.', None, [
                    ('Requisiti hardware', ['GPU NVIDIA RTX 4090 o A100, 24 GB di VRAM (48 GB per i modelli più grandi)', 'RAM 128 GB (256 GB consigliati)', 'Archiviazione 2 TB NVMe SSD', 'CPU 32+ core per l’indicizzazione', 'Rete locale 1 Gbps', 'I requisiti crescono con il volume dei documenti']),
                    ('Integrazioni supportate', ['Archivi: SharePoint, Google Drive, Confluence', 'Chat: Slack, Microsoft Teams', 'Autenticazione: Active Directory, LDAP, SAML, OAuth', 'Database: PostgreSQL, MySQL, SQL Server', 'Gestionali: Zucchetti, TeamSystem, SAP', 'API REST, webhook, GraphQL'])]),
                ('faq', [
                    ('Quanto costa KnowledgeAI Enterprise?', 'Team costa €30.000 per un massimo di 50 utenti. Business costa €55.000 per un massimo di 200 utenti con permessi per ruolo. Enterprise parte da €85.000 per un numero illimitato di utenti. Prezzi IVA esclusa, nessun costo per domanda.'),
                    ('Cosa vuol dire «risposte con fonte citata»?', 'Le risposte includono riferimenti ai passaggi recuperati. Una citazione permette la verifica, ma non prova da sola che la risposta sia corretta. Configuriamo il sistema per segnalare quando il contesto non è sufficiente; questo comportamento e gli eventuali errori vanno misurati nel collaudo.'),
                    ('I documenti restano in azienda?', 'Indicizzazione, ricerca e generazione possono avvenire sul server aziendale o in un cloud privato. Connettori ad archivi esterni e canali come Slack o Teams hanno flussi propri: il progetto deve definire dove transitano e vengono conservati documenti, domande e risposte.'),
                    ('Quanto tempo serve per l’attivazione?', 'La stima iniziale è di 4–8 settimane per installazione, archivi, indicizzazione, permessi e formazione. Volumi, qualità dei documenti e integrazioni possono modificare la pianificazione.')]),
                ('cta_default',),
            ])
        ld = [ld_product(_pg(lang, 'knowledgeai-enterprise.html'), 'KnowledgeAI Enterprise', spec['description'], tier_offers([('Team', 30000), ('Business', 55000)], ('Enterprise', 85000)), 'Enterprise knowledge assistant')]
    else:
        spec = dict(
            path='en/knowledgeai-enterprise.html', alt='knowledgeai-enterprise.html', chat=False,
            title='KnowledgeAI Enterprise: on-premise RAG chat | PugliAI',
            description='A company chat that queries manuals, contracts and procedures with RAG, on your own servers: cited sources, role-based permissions. From €30,000.',
            eyebrow='On-premise product', h1='KnowledgeAI Enterprise: the answers are in your documents.',
            lead='A chat that queries manuals, contracts and procedures with RAG technology and links answers to the documents consulted. Installed on your servers, with permissions per role and full traceability.',
            cta=('Request a KnowledgeAI demo', enquiry_url(lang, 'knowledgeai', request='demo')), ghost=('See pricing', '#pricing'),
            image=(IMG_DESK, 'Desk with a laptop and a notebook'), glass=('Answer · sample', ['Question: warranty on spare parts?', 'Source: General terms 2026, art. 7', 'Visible to the sales team only']),
            breadcrumb=[('Home', 'index.html'), ('Products', 'products.html'), ('KnowledgeAI Enterprise', '')], crumb_urls=['en/index.html', 'en/products.html', 'en/knowledgeai-enterprise.html'],
            sections=[
                ('answer', '<strong>Fictional document example.</strong> “How long is the warranty on spare parts?”',
                 [('Source', 'General terms 2026, article 7. “Series A spare parts are covered for 12 months from delivery.”'),
                  ('Answer with citation', '“For Series A it is 12 months from delivery (article 7). The source gives no duration for other series.”'),
                  ('Without permission', 'If the user cannot access the document and no other authorised source is available, the expected reply is “I have no accessible source to confirm that.”')],
                 link('How we check access', 'technical-architecture.html')),
                ('features', 'Use cases', 'Where KnowledgeAI saves time.', 'Company knowledge becomes accessible with a question in natural language.', [
                    ('book', 'Internal knowledge base', 'Procedures, policies and best practices queried without searching through documents. Useful for onboarding new hires.'),
                    ('cog', 'Technical documentation', 'Technicians and designers find specifications, manuals and drawings without leafing through hundreds of PDFs.'),
                    ('doc', 'Contracts and legal', 'Clause search, contract comparison, deadlines and renewals with document references to support professional review.'),
                    ('users', 'Human resources', 'Answers on leave, benefits and expense procedures without going through the HR office.'),
                    ('chart', 'Analysis and reports', 'Management queries reports, market analyses and historical data to decide quickly.'),
                    ('chat', 'Internal customer-service support', 'Operators immediately find guides, case history and escalation procedures.')], 3),
                ('steps', 'How RAG technology works', 'It searches your documents, then generates the answer.', 'RAG (Retrieval Augmented Generation) supplies the model with passages retrieved from your documents. Quality depends on the sources, retrieval and generation: citations help verify it but do not rule out errors.', [
                    ('Indexing', 'PDF, Word, email and databases are processed and indexed in a local vector store.'),
                    ('Semantic search', 'For each question the system finds the most relevant passages, even without the exact words.'),
                    ('Generation with context', 'The model receives the retrieved passages and is configured to ground its answer in that context.'),
                    ('Answer with citations', 'References let you open the retrieved passages and check whether they support the answer.')]),
                ('table', 'Selection criteria', 'How to compare document assistants.', 'Other products vary by plan and configuration: evaluate each alternative with the same test.', ['', 'KnowledgeAI Enterprise', 'What to check in an alternative'], [
                    ('Source of answers', 'Documents supplied as model context, with references', 'Sources used, citations and handling of missing information'),
                    ('Where data goes', 'Local processing; connector data flows to be defined', 'Processing location, recipients and retention'),
                    ('Access control', 'Configurable permissions per role, team and document', 'Source permissions preserved and tests across different roles'),
                    ('Traceability', 'Log of questions and documents consulted', 'Log contents, export and retention')]),
                ('features_white', 'Features', 'Built for company use.', None, [
                    ('lock', 'Permissions per role', 'Every user sees only authorised documents. Integration with Active Directory, LDAP and SAML.'),
                    ('doc', 'All formats', 'PDF, Word, Excel, PowerPoint, email, HTML and Markdown, with text recognition on scans and access to SQL databases.'),
                    ('plug', 'Connectors', 'SharePoint, Google Drive, Confluence, Notion and Dropbox, with automatic indexing of new documents.'),
                    ('eye', 'Full traceability', 'Log of every question, answer and document consulted, exportable for GDPR audits.'),
                    ('chat', 'Multiple channels', 'Web app, Slack, Microsoft Teams, embeddable website widget and REST API.'),
                    ('chart', 'Usage analytics', 'Most frequent questions, documentation gaps and usage trends.')], 3),
                ('steps', 'Acceptance testing', 'A repeatable test on your documents.', 'Define the sample, acceptance criteria and answer reviewers before testing. This is an evaluation method, not an achieved result.', [
                    ('Prepare the questions', 'Collect real requests, expected answers and reference passages. Include questions not answered by the documents, outdated versions and roles with different access.'),
                    ('Measure quality and sources', 'On the fixed sample, count correct answers, citations that support the answer and insufficient-context cases handled correctly. Report numerator and total, with human review.'),
                    ('Test permissions and load', 'Check that one role cannot retrieve documents restricted to another. Record errors and median and 95th-percentile response times under the expected load.'),
                    ('Compare time and cost', 'Measure time to complete the same task before and after, including human verification. Include implementation, hardware and operation in total cost.')]),
                ('links', 'Extend the project', 'Connect documents, voice and actions.', [
                    ('VoiceAI On-Premise', 'Bring approved information into voice customer service, defining when to hand off to an operator.', 'voiceai-on-premise.html'),
                    ('MCP hosting', 'Connect business tools with permissions and access logging.', 'mcp-hosting.html'),
                    ('AI agents', 'Add actions in business systems after defining approvals and controls.', 'ai-agents.html')]),
                ('packages', 'Pricing', 'Three formats based on users and archive size.', 'One-off licence prices exclude VAT. There is no per-question fee. Ask for annual support costs.', [
                    ('Team', '€30,000', 'up to 50 users', 'For a team or department.', ['10 GB of indexed documents', 'PDF, Word and Excel', 'Web application', 'Email support', 'Team training (4 hours)'], enquiry_url(lang, 'knowledgeai', 'team', 'quote'), 'Request a quote'),
                    ('Business', '€55,000', 'up to 200 users', 'For companies needing access control.', ['100 GB of documents', 'Permissions per role', 'All formats and text recognition', 'SharePoint and Drive, Slack and Teams connectors', 'Team training (8 hours)'], enquiry_url(lang, 'knowledgeai', 'business', 'demo'), 'Request a demo'),
                    ('Enterprise', 'from €85,000', 'unlimited users', 'For organisations with advanced requirements.', ['Unlimited archive', 'Single sign-on and Active Directory', 'Custom models', 'Guaranteed service level and dedicated support', 'Pre-configured server included'], enquiry_url(lang, 'knowledgeai', 'enterprise', 'quote'), 'Request a quote')], 'Combining KnowledgeAI with VoiceAI On-Premise gives a 15% discount on the total.', ('Explore VoiceAI', 'voiceai-on-premise.html'), 'pricing'),
                ('specs', 'Specifications', 'What the installation requires.', None, [
                    ('Hardware requirements', ['NVIDIA RTX 4090 or A100 GPU, 24 GB VRAM (48 GB for larger models)', '128 GB RAM (256 GB recommended)', '2 TB NVMe SSD storage', '32+ core CPU for indexing', '1 Gbps local network', 'Requirements grow with document volume']),
                    ('Supported integrations', ['Repositories: SharePoint, Google Drive, Confluence', 'Chat: Slack, Microsoft Teams', 'Authentication: Active Directory, LDAP, SAML, OAuth', 'Databases: PostgreSQL, MySQL, SQL Server', 'ERP: Zucchetti, TeamSystem, SAP', 'REST API, webhooks, GraphQL'])]),
                ('faq', [
                    ('How much does KnowledgeAI Enterprise cost?', 'Team costs €30,000 for up to 50 users. Business costs €55,000 for up to 200 users with role-based permissions. Enterprise starts at €85,000 for unlimited users. Prices exclude VAT, no cost per question.'),
                    ('What does “answers with cited sources” mean?', 'Answers include references to retrieved passages. A citation enables verification but does not by itself prove that the answer is correct. We configure the system to flag insufficient context; this behaviour and any errors must be measured during acceptance testing.'),
                    ('Do the documents stay in the company?', 'Indexing, search and generation can run on the company server or in a private cloud. External repositories and channels such as Slack or Teams have their own data flows: the project must define where documents, questions and answers travel and are stored.'),
                    ('How long does activation take?', 'The initial estimate is 4–8 weeks for installation, repositories, indexing, permissions and training. Document volume, quality and integrations can change the schedule.')]),
                ('cta_default',),
            ])
        ld = [ld_product(_pg(lang, 'en/knowledgeai-enterprise.html'), 'KnowledgeAI Enterprise', spec['description'], tier_offers([('Team', 30000), ('Business', 55000)], ('Enterprise', 85000)), 'Enterprise knowledge assistant')]
    return detail_page(lang, spec, ld)


# ---------------------------------------------------------------- Hosting MCP

def hosting_mcp(lang):
    if lang == 'it':
        path = 'hosting-mcp.html'
        contact = enquiry_url(lang, 'mcp', request='assessment')
        spec = dict(
            path=path, alt='en/mcp-hosting.html', chat=False,
            title='Hosting server MCP per PMI italiane da €290/mese | PugliAI',
            description='PugliAI installa e gestisce il server MCP che collega l’AI al tuo gestionale. In azienda o in cloud privato, da €290 al mese con monitoraggio e aggiornamenti.',
            eyebrow='Server in azienda o in cloud privato', h1='Hosting MCP per le PMI italiane.',
            lead='«È partito l’ordine 482?» Il tuo assistente AI può verificarlo nel gestionale. Noi installiamo, aggiorniamo e teniamo sotto controllo il programma che li collega, da €290 al mese.',
            cta=('Richiedi una valutazione gratuita', contact), ghost=('Confronta i piani', '#prezzi'),
            image=(IMG_WORK, 'Officina meccanica con macchine utensili alla luce del tramonto'), glass=('Esempio · Ufficio vendite', ['Lettura dello stato dell’ordine', 'Modifiche disattivate', 'Consultazione registrata']),
            breadcrumb=[('Home', 'index.html'), ('Prodotti', 'prodotti.html'), ('Hosting MCP', '')], crumb_urls=['index.html', 'prodotti.html', path],
            sections=[
                ('answer', '<strong>Un server MCP è un programma che permette all’assistente AI di usare alcune funzioni del tuo software.</strong> MCP sta per Model Context Protocol, lo standard che l’assistente e il server usano per comunicare. Con l’hosting gestito, PugliAI si occupa del server anche dopo l’installazione.',
                 [('Dove lo installiamo', 'Sui server della tua azienda oppure in un cloud privato che controlli tu.'),
                  ('Cosa decidi tu', 'Chi può fare una richiesta, quali dati può leggere e se può anche modificarli.'),
                  ('Cosa gestiamo noi', 'Configurazione dei collegamenti, aggiornamenti, monitoraggio della disponibilità e registro degli accessi.'),
                  ('Quanto costa', 'Starter €290 al mese, Business €590 al mese, Enterprise su preventivo. Prezzi IVA esclusa.')],
                 f'A cura del team PugliAI · Aggiornato il {modified_date_text(path, lang)}'),
                ('steps', 'Un esempio di sola lettura', 'Il cliente chiama per una spedizione.', 'Ecco come potrebbe rispondere l’ufficio vendite senza copiare i dati dell’ordine nella chat.', [
                    ('La domanda', 'La persona che segue il cliente chiede all’assistente se l’ordine 482 è partito.'),
                    ('La verifica', 'Il server MCP controlla i permessi e chiede al gestionale solo lo stato della spedizione e la data prevista per il ritiro.'),
                    ('La risposta', 'Se il gestionale indica un ritiro programmato, l’assistente può rispondere «Il ritiro dell’ordine 482 è previsto oggi alle 16». Con questi permessi non può cambiare la consegna.')]),
                ('features', 'Il servizio di hosting', 'Chi si occupa del server MCP?', 'Tu scegli quali attività affidare all’assistente. Il team PugliAI si occupa della gestione tecnica.', [
                    ('server', 'Installazione', 'Con il tuo referente tecnico scegliamo dove far funzionare il server e come collegarlo ai programmi aziendali.'),
                    ('plug', 'Connettori', 'Cerchiamo un collegamento già pronto per il tuo gestionale, il CRM o l’archivio documenti. Se manca, valutiamo con te come realizzarlo.', 'sviluppo-mcp.html', 'Quando serve un server MCP su misura?'),
                    ('lock', 'Gestione degli accessi', 'Configuriamo i permessi per ogni operazione e registriamo gli accessi per consentire le verifiche.'),
                    ('eye', 'Monitoraggio', 'Controlliamo se il server risponde e configuriamo avvisi in caso di problemi. Il piano Business include un rapporto mensile sull’utilizzo.'),
                    ('cog', 'Aggiornamenti', 'Applichiamo gli aggiornamenti del server MCP e le correzioni di sicurezza. Sono inclusi in tutti i piani.'),
                    ('users', 'Supporto e formazione', 'Affianchiamo il tuo personale tecnico e documentiamo le funzioni disponibili e le regole di accesso.')], 3),
                ('packages', 'Prezzi', 'Quanto costa l’hosting MCP?', 'Il canone copre la gestione, gli aggiornamenti e il monitoraggio. Verifichiamo a parte i costi del server o del cloud privato e dello sviluppo su misura. IVA esclusa.', [
                    ('Starter', '€290/mese', '1 server', 'Per iniziare con uno o due collegamenti.', ['Fino a 2 connettori standard', 'Aggiornamenti e correzioni di sicurezza', 'Monitoraggio della disponibilità', 'Registro degli accessi', 'Supporto via email'], enquiry_url(lang, 'mcp', 'starter', 'assessment'), 'Valuta il piano Starter'),
                    ('Business', '€590/mese', 'alta affidabilità', 'Per collegare più sistemi e reparti.', ['Fino a 5 connettori', 'Accesso unico (SSO)', 'Registro degli accessi avanzato', 'Livello di servizio garantito', 'Rapporti mensili sull’utilizzo'], enquiry_url(lang, 'mcp', 'business', 'demo'), 'Richiedi una demo'),
                    ('Enterprise', 'su misura', 'più sedi', 'Per infrastrutture complesse.', ['Connettori illimitati', 'Integrazioni su misura', 'Alta disponibilità e ridondanza', 'Regole di accesso avanzate', 'Supporto dedicato'], enquiry_url(lang, 'mcp', 'enterprise', 'quote'), 'Richiedi un preventivo')], 'Prima di scegliere un piano, indicaci quali programmi usi e quali operazioni deve poter eseguire l’assistente.', ('Scopri lo sviluppo di server MCP', 'sviluppo-mcp.html'), 'prezzi'),
                ('faq', [
                    ('Che differenza c’è tra sviluppo e hosting MCP?', 'Lo sviluppo serve a creare il collegamento e a definire le operazioni disponibili, come cercare una spedizione. L’hosting serve a far funzionare il server nel tempo. Se hai già un server MCP, possiamo prima valutarne la compatibilità con la tua infrastruttura.'),
                    ('Serve un nuovo server fisico in ufficio?', 'Dipende dalle risorse disponibili. Possiamo valutare i server che usi già in azienda, una soluzione detta anche on-premise, oppure un cloud privato che controlli tu.'),
                    ('Se installo il server MCP in azienda, dove vanno i dati?', 'Se usi un assistente AI in cloud, i risultati della ricerca possono arrivare al suo fornitore anche quando il server MCP è in azienda. Prima di attivare il collegamento, verifichiamo quali informazioni servono, chi le riceve e quali campi escludere.'),
                    ('Posso usare ChatGPT o Claude con il mio gestionale?', '<p>Verifichiamo il piano dell’assistente, le autorizzazioni e la versione del gestionale, per esempio Zucchetti, TeamSystem o SAP. Controlliamo poi quali funzioni il produttore permette di collegare. Leggi la guida a <a href="plugin-ai.html">plugin AI, app e connettori</a>.</p>'),
                    ('Devo acquistare anche un agente AI?', '<p>Puoi iniziare con un assistente compatibile e una richiesta alla volta. Per automatizzare più passaggi, come controllare gli ordini e preparare un riepilogo ogni mattina, puoi valutare gli <a href="agenti-ai.html">agenti AI</a>.</p>'),
                    ('Che cosa significa MCP in parole semplici?', '<p>È un insieme di regole comuni che permette all’assistente AI di chiedere informazioni a un altro programma e ricevere il risultato. Nella guida <a href="cos-e-mcp.html">Che cos’è MCP?</a> trovi esempi per capire come funziona e cosa puoi autorizzare.</p>')]),
                ('cta', 'Quale programma vuoi collegare?', 'Indicaci il nome del software, l’assistente che usi e una domanda che vorresti fargli. Bastano dati di esempio.', 'Richiedi una valutazione gratuita', contact, 'Scrivi a sales@pugliai.com', 'mailto:sales@pugliai.com'),
            ])
    else:
        path = 'en/mcp-hosting.html'
        contact = enquiry_url(lang, 'mcp', request='assessment')
        spec = dict(
            path=path, alt='hosting-mcp.html', chat=False,
            title='MCP hosting for Italian SMEs from €290/month | PugliAI',
            description='PugliAI manages the MCP server connecting AI to your business software. On site or in a private cloud, from €290 per month with monitoring and updates.',
            eyebrow='On site or in a private cloud', h1='Managed MCP hosting for Italian SMEs.',
            lead='“Has order 482 shipped?” Your AI assistant can check your order system. We install, update and monitor the software that connects the two, starting at €290 per month.',
            cta=('Request a free assessment', contact), ghost=('Compare plans', '#pricing'),
            image=(IMG_WORK, 'Machine workshop with machine tools in sunset light'), glass=('Example · Sales team', ['Read order status', 'Changes disabled', 'Lookup logged']),
            breadcrumb=[('Home', 'index.html'), ('Products', 'products.html'), ('MCP hosting', '')], crumb_urls=['en/index.html', 'en/products.html', path],
            sections=[
                ('answer', '<strong>An MCP server is a program that lets an AI assistant use selected features of your business software.</strong> MCP stands for Model Context Protocol, the standard the assistant and server use to communicate. With managed hosting, PugliAI keeps the server running once it’s installed.',
                 [('Where it runs', 'On your company’s servers or in a private cloud you control.'),
                  ('What you decide', 'Who can make a request, what they can read and whether they can also make changes.'),
                  ('What we manage', 'Connection settings, updates, availability monitoring and access logs.'),
                  ('How much it costs', 'Starter €290 per month, Business €590 per month, Enterprise by quotation. Prices exclude VAT.')],
                 f'By the PugliAI team · Updated on {modified_date_text(path, lang)}'),
                ('steps', 'A read-only example', 'A customer calls about a shipment.', 'Here’s how sales staff could respond without copying order details into the chat.', [
                    ('The question', 'The sales representative asks the assistant if order 482 has shipped.'),
                    ('The lookup', 'The MCP server checks permissions and requests only the shipment status and scheduled pickup time from the order system.'),
                    ('The answer', 'If the system shows a scheduled pickup, the assistant can reply “Order 482 is due for pickup at 4 pm today.” With these permissions it cannot change the delivery.')]),
                ('features', 'Managed hosting', 'Who looks after the MCP server?', 'You choose which tasks to give the assistant. PugliAI handles the technical work.', [
                    ('server', 'Installation', 'We work with your IT team to choose where to run the server and how to connect it to your software.'),
                    ('plug', 'Connectors', 'We check for an existing connector to your ERP, CRM or document library. If you need a new one, we discuss how to build it with you.', 'mcp-development.html', 'When do you need a custom MCP server?'),
                    ('lock', 'Access management', 'We configure permissions for each operation and log access for review.'),
                    ('eye', 'Monitoring', 'We check that the server responds and set up alerts for issues. The Business plan includes a monthly usage report.'),
                    ('cog', 'Updates', 'We apply MCP server updates and security patches. These are included in all plans.'),
                    ('users', 'Support and training', 'We work with your IT staff and document the available functions and access rules.')], 3),
                ('packages', 'Pricing', 'How much does MCP hosting cost?', 'The monthly fee covers management, updates and monitoring. We assess server or private cloud costs and custom development separately. Prices exclude VAT.', [
                    ('Starter', '€290/month', '1 server', 'For your first one or two connections.', ['Up to 2 standard connectors', 'Updates and security patches', 'Availability monitoring', 'Access log', 'Email support'], enquiry_url(lang, 'mcp', 'starter', 'assessment'), 'Discuss the Starter plan'),
                    ('Business', '€590/month', 'high availability', 'For multiple systems and teams.', ['Up to 5 connectors', 'Single sign-on', 'Advanced access log', 'Guaranteed service level', 'Monthly usage reports'], enquiry_url(lang, 'mcp', 'business', 'demo'), 'Request a demo'),
                    ('Enterprise', 'custom pricing', 'multi-site', 'For complex infrastructure.', ['Unlimited connectors', 'Custom integrations', 'High availability and redundancy', 'Advanced access rules', 'Dedicated support'], enquiry_url(lang, 'mcp', 'enterprise', 'quote'), 'Request a quote')], 'Before choosing a plan, tell us which programs you use and what the assistant should be allowed to do.', ('Explore MCP server development', 'mcp-development.html'), 'pricing'),
                ('faq', [
                    ('What is the difference between MCP development and hosting?', 'Development creates the connection and defines available actions, such as looking up a shipment. Hosting keeps the server running. If you already have an MCP server, we can check whether it fits your infrastructure.'),
                    ('Do I need a new physical server in my office?', 'That depends on your available capacity. We can assess your existing on-premise servers or a private cloud you control.'),
                    ('Where does data go if I host the MCP server on site?', 'If you use a cloud AI assistant, its provider may receive search results even when you host the MCP server on site. Before enabling a connection, we review what information is needed, who receives it and which fields to exclude.'),
                    ('Can I use ChatGPT or Claude with my business software?', '<p>We check your AI plan, permissions and software version, for example Zucchetti, TeamSystem or SAP. We then check which functions the vendor supports for integration. Read our guide to <a href="ai-plugins.html">AI plugins, apps and connectors</a>.</p>'),
                    ('Do I also need to buy an AI agent?', '<p>You can start with a compatible assistant and one question at a time. For multi-step tasks such as checking orders and preparing a summary each morning, consider <a href="ai-agents.html">AI agents</a>.</p>'),
                    ('What does MCP mean in plain English?', '<p>It is a common set of rules an AI assistant can use to request information from another program and get a result. Our <a href="what-is-mcp.html">introduction to MCP</a> shows how this works and what you can authorise.</p>')]),
                ('cta', 'Which software do you want to connect?', 'Tell us which software and assistant you use and give us one question you’d like to ask. Sample data is enough.', 'Request a free assessment', contact, 'Email sales@pugliai.com', 'mailto:sales@pugliai.com'),
            ])
    name = 'Hosting MCP gestito' if lang == 'it' else 'Managed MCP hosting'
    ld = [ld_product(_pg(lang, path), name, spec['description'], tier_offers([('Starter', 290), ('Business', 590)], unit='MONTH'), 'Managed MCP servers')]
    return detail_page(lang, spec, ld)


# ---------------------------------------------------------------- architettura tecnica

def architettura(lang):
    if lang == 'it':
        spec = dict(
            path='architettura-tecnica.html', alt='en/technical-architecture.html', chat=False,
            title='Architettura tecnica delle soluzioni AI PugliAI | PugliAI',
            description='Come sono costruite le soluzioni AI di PugliAI: livelli di interfaccia, applicazione, modelli, dati e infrastruttura; stack, sicurezza e integrazioni.',
            eyebrow='Architettura tecnica', h1='Come sono costruite le nostre soluzioni.',
            lead='Un’architettura a livelli, con componenti aperti e sostituibili, pensata per integrarsi con i sistemi che l’azienda usa già e per girare dove i dati devono restare.',
            cta=('Chiedi una verifica tecnica', enquiry_url(lang, 'technical', request='assessment')), ghost=('Vedi le infrastrutture AI', 'infrastrutture-ai.html'),
            image=(IMG_WORK, 'Officina meccanica con macchine utensili alla luce del tramonto'), glass=('Livelli · esempio', ['Interfaccia: cruscotto web e API', 'Modelli: LLM on-premise', 'Dati: archivio vettoriale locale']),
            breadcrumb=[('Home', 'index.html'), ('Prodotti', 'prodotti.html'), ('Architettura tecnica', '')], crumb_urls=['index.html', 'prodotti.html', 'architettura-tecnica.html'],
            sections=[
                ('answer', '<strong>Percorso dei dati, esempio con un ordine inventato.</strong> «Quando parte l’ordine 482 e quanto ci costa?»',
                 [('Identità e permessi', 'Il sistema verifica il ruolo commerciale. Il connettore può leggere la spedizione ma blocca la richiesta del costo.'),
                  ('Gestionale e modello', 'Il gestionale restituisce solo lo stato e l’ora di ritiro. Il modello formula la risposta con questi dati e segnala il limite di accesso.'),
                  ('Registro', 'Il registro riporta operazione, ruolo, ora ed esito del controllo. Il valore riservato rimane escluso.')],
                 link('Prova la verifica dei permessi', 'cos-e-mcp.html#esempio')),
                ('features', 'I cinque livelli', 'Dall’interfaccia all’infrastruttura.', None, [
                    ('eye', 'Interfaccia', 'Cruscotti web, chat e API REST per integrare le funzioni AI negli strumenti che il team usa ogni giorno.'),
                    ('cog', 'Applicazione', 'Microservizi in container per orchestrare modelli, regole di business e flussi di lavoro.'),
                    ('cpu', 'Modelli', 'Modelli linguistici, visione artificiale ed elaborazione del linguaggio, ospitati on-premise o in cloud privato.'),
                    ('database', 'Dati', 'Database relazionali e vettoriali, code di messaggi e pipeline per dati strutturati e non.'),
                    ('server', 'Infrastruttura', 'Server on-premise, cloud privato europeo o architetture ibride, con infrastruttura come codice.'),
                    ('plug', 'Integrazioni', 'Un server MCP collega l’assistente ai tuoi programmi. Può cercare un ordine nel gestionale o una scheda cliente nel CRM, nei limiti dei permessi che decidi tu.', 'sviluppo-mcp.html', 'Come colleghiamo i tuoi programmi')], 3),
                ('specs', 'Stack tecnologico', 'Componenti sostituibili, con licenze e dipendenze esplicite.', None, [
                    ('Modelli e orchestrazione', ['Modelli linguistici open e commerciali (OpenAI, Anthropic, Mistral, Meta)', 'PyTorch, Hugging Face, vLLM per l’esecuzione locale', 'LangChain e server MCP per l’orchestrazione', 'MLflow per il ciclo di vita dei modelli']),
                    ('Dati e applicazione', ['PostgreSQL, Redis, database vettoriali', 'Apache Kafka per i flussi in tempo reale', 'FastAPI e Kubernetes per i servizi', 'Docker e Terraform per rilasci ripetibili']),
                    ('Sicurezza e monitoraggio', ['Cifratura a riposo e in transito', 'Controllo degli accessi per ruolo, autenticazione unica (SSO)', 'Registro delle attività per le verifiche GDPR', 'Prometheus e Grafana per il monitoraggio'])]),
                ('features_white', 'Sicurezza', 'Protezione dei dati integrata nel progetto.', None, [
                    ('lock', 'Protezione dei dati', 'Cifratura, mascheramento e gestione sicura delle chiavi.'),
                    ('shield', 'Privacy fin dalla progettazione', 'Minimizzazione dei dati, tempi di conservazione e gestione dei diritti. Basi giuridiche e misure di protezione vengono valutate in base al trattamento.'),
                    ('users', 'Controllo degli accessi', 'Permessi per ruolo, autenticazione a più fattori e registro completo delle attività.'),
                    ('flag', 'Conformità', 'Supporto alle verifiche GDPR e AI Act del cliente e dei suoi consulenti, in base a uso, dati, ruoli e rischi del sistema.')], 4),
                ('table', 'Integrazioni', 'Quali programmi possiamo collegare?', 'Ecco alcuni esempi. Prima di iniziare verifichiamo la versione del programma, la licenza e le operazioni consentite dal fornitore.', ['Categoria', 'Sistemi', 'Modalità'], [
                    ('Gestionali ed ERP', 'Zucchetti, TeamSystem, SAP, Odoo', 'Connettori MCP e API'),
                    ('CRM', 'Salesforce, HubSpot, Zoho, Pipedrive', 'Connettori MCP e API'),
                    ('Collaborazione', 'Microsoft 365, Google Workspace, Slack, Teams', 'API e webhook'),
                    ('Assistenza', 'Zendesk, Freshdesk, ServiceNow', 'API e webhook')]),
                ('faq', [
                    ('Le soluzioni funzionano senza cloud?', 'Sì. Modelli, dati e applicazione possono girare interamente su server in azienda. Il cloud privato europeo è un’opzione, non un requisito.'),
                    ('Posso cambiare modello linguistico in seguito?', 'Sì. L’architettura separa i modelli dall’applicazione: si può passare da un modello open a uno commerciale, o viceversa, senza riscrivere le integrazioni.'),
                    ('Come vengono gestiti gli aggiornamenti?', 'Con rilasci controllati e ripetibili (infrastruttura come codice), test automatici e possibilità di tornare alla versione precedente.')]),
                ('cta_default',),
            ])
    else:
        spec = dict(
            path='en/technical-architecture.html', alt='architettura-tecnica.html', chat=False,
            title='Technical architecture of PugliAI’s AI solutions | PugliAI',
            description='How PugliAI’s AI solutions are built: interface, application, model, data and infrastructure layers; technology stack, security and integrations.',
            eyebrow='Technical architecture', h1='How our solutions are built.',
            lead='A layered architecture with open, replaceable components, designed to integrate with the systems the company already uses and to run where the data has to stay.',
            cta=('Request a technical review', enquiry_url(lang, 'technical', request='assessment')), ghost=('See AI infrastructure', 'ai-infrastructure.html'),
            image=(IMG_WORK, 'Machine workshop with machine tools in sunset light'), glass=('Layers · sample', ['Interface: web dashboard and API', 'Models: on-premise LLM', 'Data: local vector store']),
            breadcrumb=[('Home', 'index.html'), ('Products', 'products.html'), ('Technical architecture', '')], crumb_urls=['en/index.html', 'en/products.html', 'en/technical-architecture.html'],
            sections=[
                ('answer', '<strong>Sample data flow for a fictional order.</strong> “When will order 482 ship and what did it cost us?”',
                 [('Identity and access', 'The system checks the sales role. The connector permits a shipment lookup and blocks the request for cost.'),
                  ('Order system and model', 'The order system returns only the status and pickup time. The model answers from those fields and explains the access restriction.'),
                  ('Audit log', 'The log records the operation, role, time and outcome of the access check. The restricted value stays out of the log.')],
                 link('Try the access check', 'what-is-mcp.html#example')),
                ('features', 'The five layers', 'From interface to infrastructure.', None, [
                    ('eye', 'Interface', 'Web dashboards, chat and REST APIs to integrate AI functions into the tools the team uses every day.'),
                    ('cog', 'Application', 'Containerised microservices orchestrating models, business rules and workflows.'),
                    ('cpu', 'Models', 'Language models, computer vision and language processing, hosted on-premise or in a private cloud.'),
                    ('database', 'Data', 'Relational and vector databases, message queues and pipelines for structured and unstructured data.'),
                    ('server', 'Infrastructure', 'On-premise servers, European private cloud or hybrid architectures, with infrastructure as code.'),
                    ('plug', 'Integrations', 'An MCP server connects the assistant to your software. It can look up an order in your ERP or a customer record in your CRM, within the permissions you set.', 'mcp-development.html', 'How we connect your software')], 3),
                ('specs', 'Technology stack', 'Replaceable components, with explicit licences and dependencies.', None, [
                    ('Models and orchestration', ['Open and commercial language models (OpenAI, Anthropic, Mistral, Meta)', 'PyTorch, Hugging Face, vLLM for local execution', 'LangChain and MCP servers for orchestration', 'MLflow for the model lifecycle']),
                    ('Data and application', ['PostgreSQL, Redis, vector databases', 'Apache Kafka for real-time flows', 'FastAPI and Kubernetes for services', 'Docker and Terraform for repeatable releases']),
                    ('Security and monitoring', ['Encryption at rest and in transit', 'Role-based access control, single sign-on', 'Activity log for GDPR audits', 'Prometheus and Grafana for monitoring'])]),
                ('features_white', 'Security', 'Data protection built into the design.', None, [
                    ('lock', 'Data protection', 'Encryption, masking and secure key management.'),
                    ('shield', 'Privacy by design', 'Data minimisation, retention periods and rights management. Lawful bases and safeguards are assessed for the processing involved.'),
                    ('users', 'Access control', 'Role-based permissions, multi-factor authentication and a full activity log.'),
                    ('flag', 'Compliance', 'Support for GDPR and AI Act assessments by the client and its advisers, based on the system’s use, data, roles and risks.')], 4),
                ('table', 'Integrations', 'Which systems can we connect?', 'Here are some examples. Before we start, we check your software version, licence and the operations the vendor allows.', ['Category', 'Systems', 'Method'], [
                    ('ERP', 'Zucchetti, TeamSystem, SAP, Odoo', 'MCP connectors and APIs'),
                    ('CRM', 'Salesforce, HubSpot, Zoho, Pipedrive', 'MCP connectors and APIs'),
                    ('Collaboration', 'Microsoft 365, Google Workspace, Slack, Teams', 'APIs and webhooks'),
                    ('Support', 'Zendesk, Freshdesk, ServiceNow', 'APIs and webhooks')]),
                ('faq', [
                    ('Do the solutions work without the cloud?', 'Yes. Models, data and application can run entirely on servers in the company. The European private cloud is an option, not a requirement.'),
                    ('Can I switch language model later?', 'Yes. The architecture separates models from the application: you can move from an open model to a commercial one, or vice versa, without rewriting the integrations.'),
                    ('How are updates managed?', 'With controlled, repeatable releases (infrastructure as code), automated tests and the ability to roll back to the previous version.')]),
                ('cta_default',),
            ])
    return detail_page(lang, spec)


def build_all():
    for lang in ('it', 'en'):
        yield prodotti(lang)
        yield voiceai(lang)
        yield knowledgeai(lang)
        yield hosting_mcp(lang)
        yield architettura(lang)
