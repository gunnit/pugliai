"""Contact page, strategy-session landing, success and login pages (IT/EN)."""
from .html import *
from .site import Page, ld_webpage, ld_faq, ld_org, FORMCARRY, SITE, modified_date_text, ORG
from .templates import FAQ_TITLE
from .connector_tasks import TASKS

C_IT = dict(
    path='contatti.html', alt='en/contact.html',
    title='Contatti PugliAI | Demo, preventivi e sessioni AI gratuite',
    description='Scrivici per una demo, un preventivo o una sessione strategica gratuita di 45 minuti. Rispondiamo entro 2 ore lavorative.',
    eyebrow='Contatti', h1='Parliamo della tua impresa.',
    lead='Richiedi una demo, un preventivo o una sessione gratuita di 45 minuti.',
    answer_lead='<strong>Puoi contattare PugliAI scrivendo a sales@pugliai.com o compilando il modulo in questa pagina.</strong> Rispondiamo entro 2 ore lavorative. Se vuoi una sessione gratuita, concordiamo insieme la data.',
    answer_facts=[('Email', 'sales@pugliai.com — unico indirizzo ufficiale.'), ('Tempi di risposta', 'Entro 2 ore lavorative, lun–ven 9:00–18:00. Le richieste del fine settimana ricevono risposta il lunedì mattina.'),
                  ('Sede legale', 'Via Giovanni Forleo 45, 72022 Latiano (BR), Puglia'), ('Sede operativa', 'Via Angelo Maj 16, 24121 Bergamo (BG), Lombardia'),
                  ('Se richiedi una sessione', 'Concordiamo una videochiamata di 45 minuti. Dopo la sessione ricevi un report scritto con le opportunità AI prioritarie e una stima del ROI.'),
                  ('Costo', 'La sessione strategica è gratuita e senza obbligo di acquisto.'), ('Lingue', 'Italiano e inglese.')],
    answer_meta=f'Ultimo aggiornamento: {modified_date_text("contatti.html", "it")}',
    fields=[('Nome e cognome', 'name', 'name', 'text', 'name'), ('Email aziendale', 'email', 'email', 'email', 'email'), ('Azienda', 'company', 'company', 'text', 'organization'), ('Telefono (facoltativo)', 'phone', 'phone', 'tel', 'tel')],
    consent_html='Ho letto l’<a href="privacy.html" target="_blank" rel="noopener">informativa sulla privacy</a> e acconsento al trattamento dei dati per rispondere alla mia richiesta (Reg. UE 2016/679).',
    helper='La richiesta non comporta alcun impegno.',
    success_h3='Grazie, richiesta ricevuta.', success_p='Ti rispondiamo entro 2 ore lavorative. Se hai richiesto una sessione, concorderemo insieme la data.',
    info=[('mail', 'Email', 'sales@pugliai.com'), ('clock', 'Tempi di risposta', 'Entro 2 ore lavorative, lun–ven 9:00–18:00'), ('pin', 'Sede legale', 'Via Giovanni Forleo 45, 72022 Latiano (BR)'), ('pin', 'Sede operativa', 'Via Angelo Maj 16, 24121 Bergamo (BG)')],
    next_h3='Cosa succede dopo', next=['Ti rispondiamo entro 2 ore lavorative.', 'Se vuoi, concordiamo una sessione gratuita di 45 minuti.', 'Dopo la sessione ricevi un report scritto con le opportunità AI e una stima del ROI.'],
    faq=[('Cosa devo preparare per la sessione?', 'Una panoramica dei processi principali, le sfide operative, gli obiettivi di crescita e gli strumenti digitali già in uso. Non servono dati tecnici.'),
         ('La sessione è davvero gratuita?', 'Sì, e senza obbligo di acquisto: serve a capire se e da dove conviene partire con l’AI nella tua impresa.'),
         ('In quanto tempo ricevo risposta?', 'Entro 2 ore lavorative, dal lunedì al venerdì dalle 9:00 alle 18:00, spesso prima. Le richieste inviate nel fine settimana ricevono risposta il lunedì mattina.'),
         ('La consulenza è adatta alla mia PMI?', 'Lavoriamo con PMI da 10 a 500 dipendenti in tutti i settori. Durante la sessione valutiamo insieme le opportunità più promettenti per il tuo caso.')],
)

C_EN = dict(
    path='en/contact.html', alt='contatti.html',
    title='Contact PugliAI | Demos, quotes and free AI strategy sessions',
    description='Ask for a demo, a quote or a free 45-minute strategy session. We reply within 2 business hours.',
    eyebrow='Contact', h1='Let’s talk about your business.',
    lead='Ask for a demo, a quote or a free 45-minute strategy session.',
    answer_lead='<strong>Contact PugliAI at sales@pugliai.com or use the form on this page.</strong> We reply within 2 business hours. If you request a free session, we will agree on a time with you.',
    answer_facts=[('Email', 'sales@pugliai.com — the only official address.'), ('Response time', 'Within 2 business hours, Mon–Fri 9:00–18:00 CET. Weekend requests are answered on Monday morning.'),
                  ('Registered office', 'Via Giovanni Forleo 45, 72022 Latiano (BR), Puglia, Italy'), ('Operating office', 'Via Angelo Maj 16, 24121 Bergamo (BG), Lombardy, Italy'),
                  ('If you request a session', 'We arrange a 45-minute video call. Afterwards you receive a written report with priority AI opportunities and an ROI estimate.'),
                  ('Cost', 'The strategy session is free and carries no obligation to buy.'), ('Languages', 'Italian and English.')],
    answer_meta=f'Last updated: {modified_date_text("en/contact.html", "en")}',
    fields=[('Full name', 'name', 'name', 'text', 'name'), ('Business email', 'email', 'email', 'email', 'email'), ('Company', 'company', 'company', 'text', 'organization'), ('Phone (optional)', 'phone', 'phone', 'tel', 'tel')],
    consent_html='I have read the <a href="privacy.html" target="_blank" rel="noopener">privacy policy</a> and consent to the processing of my data to answer my request (EU Reg. 2016/679).',
    helper='There is no obligation to buy.',
    success_h3='Thank you, request received.', success_p='We will reply within 2 business hours. If you requested a session, we will agree on a time with you.',
    info=[('mail', 'Email', 'sales@pugliai.com'), ('clock', 'Response time', 'Within 2 business hours, Mon–Fri 9:00–18:00 CET'), ('pin', 'Registered office', 'Via Giovanni Forleo 45, 72022 Latiano (BR)'), ('pin', 'Operating office', 'Via Angelo Maj 16, 24121 Bergamo (BG)')],
    next_h3='What happens next', next=['We reply within 2 business hours.', 'If you like, we arrange a free 45-minute session.', 'After the session, you receive a written report with AI opportunities and an ROI estimate.'],
    faq=[('What should I prepare for the session?', 'An overview of your main processes, operational challenges, growth goals and the digital tools already in use. No technical data needed.'),
         ('Is the session really free?', 'Yes, and with no obligation to buy: it helps you understand whether and where it makes sense to start with AI in your company.'),
         ('How quickly will I get a reply?', 'Within 2 business hours, Monday to Friday from 9:00 to 18:00 CET, often sooner. Requests sent over the weekend are answered on Monday morning.'),
         ('Is the consulting right for my company?', 'We work with SMEs from 10 to 500 employees across all sectors. During the session we assess together the most promising opportunities for your case.')],
)


# This intake belongs only to the contact page; the strategy landing keeps its form.
C_IT.update(
    form_h2='Raccontaci cosa vuoi fare',
    form_intro='Rispondiamo entro 2 ore lavorative. Preferisci scriverci?',
    message='Come possiamo aiutarti?', message_ph='Descrivi in breve la tua esigenza. Puoi usare un esempio inventato.',
    message_hint='Evita dati personali, credenziali e informazioni riservate nel messaggio.',
    inquiry_label='Di cosa vuoi parlare?',
    task_message='Quali programmi usi per questa attività?',
    task_placeholder='Indica il software e, se li conosci, la versione e il piano di ChatGPT o Claude.',
    topics=[
        ('mcp', 'Collegare l’AI (MCP)', 'Quale programma vuoi collegare e cosa vuoi fare con l’AI?', 'Uso TeamSystem e vorrei chiedere a ChatGPT quali ordini sono in ritardo.'),
        ('voiceai', 'VoiceAI On-Premise', 'Quali chiamate vuoi gestire?', 'Vorrei gestire le richieste sullo stato degli ordini e passare le eccezioni a un operatore.'),
        ('knowledgeai', 'KnowledgeAI Enterprise', 'Che cosa vuoi cercare nei tuoi documenti?', 'Il team deve trovare le condizioni di garanzia nei manuali e controllare la fonte.'),
        ('agents', 'Agenti AI', 'Quale attività vuoi affidare a un agente?', 'Vorrei preparare i solleciti per le fatture scadute e approvarli prima dell’invio.'),
        ('process', 'Automazione di un processo', 'Quale processo vuoi migliorare?', 'Descrivi cosa avvia il processo e il risultato atteso. Ad esempio, registrare nel gestionale gli ordini ricevuti via email.'),
        ('demo', 'Richiesta di demo', 'Che cosa vorresti vedere in una demo?', 'Indicaci il prodotto e un’attività da provare.'),
        ('quote', 'Preventivo', 'Per cosa desideri un preventivo?', 'Indicaci il prodotto o il servizio e il risultato che vuoi ottenere.'),
        ('consulting', 'Consulenza AI', 'Quale obiettivo vuoi discutere?', 'Vorremmo capire da quale processo iniziare e come misurare i risultati.'),
        ('poc', 'Progetto pilota', 'Che cosa vuoi verificare con il pilota?', 'Vorremmo misurare se il controllo degli ordini richiede meno tempo.'),
        ('training', 'Formazione AI', 'A chi è rivolta la formazione?', 'Indica i ruoli, il tema e se preferisci la formazione in sede o a distanza.'),
        ('infrastructure', 'Infrastruttura AI', 'Dove vorresti eseguire i tuoi modelli?', 'Stiamo confrontando un server in sede e un cloud privato.'),
        ('technical', 'Domanda tecnica', 'Quale aspetto tecnico vuoi verificare?', 'Descrivi i sistemi coinvolti e il dubbio da chiarire.'),
        ('roi', 'Rivedere una stima del ROI', 'Quale ipotesi vuoi verificare?', 'Se vuoi, incolla il riepilogo del calcolatore dopo aver controllato i dati.'),
    ],
    general_topic='Richiesta generale', plan_label='Piano', request_label='Richiesta',
    plan_empty='Da definire', request_empty='Informazioni',
    request_choices=[('demo', 'Demo'), ('quote', 'Preventivo'), ('assessment', 'Valutazione')],
    custom_plans=[('advanced', 'POC avanzato'), ('executive', 'Dirigenti'), ('technical', 'Percorso tecnico'), ('tailored', 'Su misura')],
    process_legend='Dettagli del processo',
    systems_label='Quali sistemi sono coinvolti? Indicane fino a due.',
    systems_ph='Outlook e TeamSystem',
    volume_label='Volume di lavoro (facoltativo)',
    volume_ph='Circa 50 ordini al mese',
    role_label='Ruolo nel processo (facoltativo)',
    role_choices=[('approver', 'Responsabile con delega'), ('owner', 'Responsabile operativo'), ('team', 'Membro del team'), ('consultant', 'Consulente esterno'), ('other', 'Altro / da definire')],
    timing_label='Quando vorresti iniziare? (facoltativo)',
    timing_choices=[('month', 'Entro un mese'), ('quarter', 'Tra uno e tre mesi'), ('later', 'Oltre tre mesi'), ('research', 'Sto raccogliendo informazioni')],
    choose='Seleziona un’opzione',
    discovery_label='Come hai conosciuto PugliAI? (facoltativo)',
    discovery_choices=[('chatgpt', 'ChatGPT'), ('google_ai', 'Google AI / AI Overview'), ('copilot_bing', 'Copilot / Bing'), ('perplexity', 'Perplexity'), ('search', 'Ricerca Google o Bing'), ('referral', 'Passaparola'), ('other_unknown', 'Altro / non ricordo')],
    discovery_empty='Preferisco non indicarlo',
    submit='Invia la richiesta', process_submit='Richiedi la valutazione del processo',
    nojs='Puoi inviare una richiesta generale compilando il messaggio. Per una valutazione di processo, descrivi anche gli strumenti e il volume di lavoro nel messaggio.',
)
C_EN.update(
    form_h2='Tell us what you want to do',
    form_intro='We reply within 2 business hours. Prefer email?',
    message='How can we help?', message_ph='Briefly describe what you need. A fictional example is fine.',
    message_hint='Leave personal details, credentials and confidential information out of your message.',
    inquiry_label='What would you like to discuss?',
    task_message='What software do you use for this task?',
    task_placeholder='Name the software and, if you know them, the version and your ChatGPT or Claude plan.',
    topics=[
        ('mcp', 'Connect AI (MCP)', 'Which software would you like to connect and what should AI help you do?', 'We use TeamSystem and I’d like to ask ChatGPT which orders are overdue.'),
        ('voiceai', 'VoiceAI On-Premise', 'What calls would you like to handle?', 'I want to answer order status queries and pass exceptions to a person.'),
        ('knowledgeai', 'KnowledgeAI Enterprise', 'What information do you need to find?', 'Our team needs to look up warranty terms in manuals and check the source.'),
        ('agents', 'AI agents', 'What task would you give an agent?', 'I want to draft reminders for overdue invoices and approve them before sending.'),
        ('process', 'Process automation', 'Which process would you like to improve?', 'Describe what starts the process and the result you need. For example, enter emailed orders into your ERP.'),
        ('demo', 'Demo request', 'What would you like to see in a demo?', 'Tell us which product and task you want to try.'),
        ('quote', 'Quote', 'What would you like a quote for?', 'Tell us which product or service you need and your intended outcome.'),
        ('consulting', 'AI consulting', 'What goal would you like to discuss?', 'We want to choose our first workflow and decide how to measure the results.'),
        ('poc', 'Pilot project', 'What would you like to test?', 'We want to measure whether it takes less time to check orders.'),
        ('training', 'AI training', 'Who is the training for?', 'Describe the roles and topic. Mention any preference for on-site or remote training.'),
        ('infrastructure', 'AI infrastructure', 'Where would you like to run your models?', 'We are comparing an on-site server with a private cloud.'),
        ('technical', 'Technical question', 'What would you like to check?', 'Describe the systems involved and your technical question.'),
        ('roi', 'Review an ROI estimate', 'Which assumption would you like to check?', 'If you like, review the calculator summary and paste it here.'),
    ],
    general_topic='General enquiry', plan_label='Plan', request_label='Request',
    plan_empty='Undecided', request_empty='Information',
    request_choices=[('demo', 'Demo'), ('quote', 'Quote'), ('assessment', 'Assessment')],
    custom_plans=[('advanced', 'Advanced POC'), ('executive', 'Executive'), ('technical', 'Technical'), ('tailored', 'Tailored')],
    process_legend='Process details',
    systems_label='Which systems are involved? Name up to two.',
    systems_ph='Outlook and TeamSystem',
    volume_label='Work volume (optional)',
    volume_ph='About 50 orders per month',
    role_label='Your role (optional)',
    role_choices=[('approver', 'Owner with approval rights'), ('owner', 'Operational owner'), ('team', 'Team member'), ('consultant', 'External consultant'), ('other', 'Other / to be defined')],
    timing_label='When would you like to start? (optional)',
    timing_choices=[('month', 'Within one month'), ('quarter', 'In one to three months'), ('later', 'After three months'), ('research', 'I am gathering information')],
    choose='Select an option',
    discovery_label='How did you hear about PugliAI? (optional)',
    discovery_choices=[('chatgpt', 'ChatGPT'), ('google_ai', 'Google AI / AI Overview'), ('copilot_bing', 'Copilot / Bing'), ('perplexity', 'Perplexity'), ('search', 'Google or Bing search'), ('referral', 'Referral'), ('other_unknown', 'Other / cannot remember')],
    discovery_empty='Prefer not to say',
    submit='Send enquiry', process_submit='Request a process assessment',
    nojs='You can send a general enquiry by completing the message. For a process assessment, also describe the tools and volume of work in your message.',
)


def discovery_source(c):
    return select(c['discovery_label'], 'discovery-source', 'discovery_source',
                  c['discovery_choices'], required=False, placeholder=c['discovery_empty'])


def contact_intake(c, lang):
    """The topic and message work without JS. Only valid URL choices activate the extra row."""
    topics = [('other', c['general_topic'], c['message'], c['message_ph']), *c['topics']]
    options = ''.join(f'<option value="{key}" data-message="{esc(prompt)}" data-placeholder="{esc(example)}">{esc(label)}</option>'
                      for key, label, prompt, example in topics)
    inquiry = (f'<div class="field form-group"><label for="inquiry-type" class="form-label form-label--required">{esc(c["inquiry_label"])}</label>'
               f'<select id="inquiry-type" name="inquiry_type" class="form-input" required aria-required="true">{options}</select></div>')
    plans = [('starter', 'Starter'), ('team', 'Team'), ('business', 'Business'), ('enterprise', 'Enterprise'),
             ('accelerator', 'AI Accelerator'), ('transformation', 'AI Transformation'), ('partnership', 'AI Partnership'),
             ('rapid', 'Rapid POC'), ('standard', 'Standard POC'), *c['custom_plans']]
    plan = select(c['plan_label'], 'plan', 'plan', plans, required=False, placeholder=c['plan_empty'])
    task = select('Attività' if lang == 'it' else 'Task', 'connector-task', 'connector_task',
                  [(key, label) for key, _, label, *_ in TASKS[lang]], required=False,
                  placeholder='Altra attività' if lang == 'it' else 'Another task')
    request = select(c['request_label'], 'request-type', 'request_type', c['request_choices'], required=False, placeholder=c['request_empty'])
    inquiry += (f'<div data-intake-options hidden><div class="form__row">'
                f'<div data-task-choice hidden data-message="{esc(c["task_message"])}" data-placeholder="{esc(c["task_placeholder"])}">{task}</div>'
                f'<div data-plan-choice hidden>{plan}</div><div data-request-choice hidden>{request}</div></div></div>').replace('<select ', '<select disabled ')
    process = (field(c['systems_label'], 'process-systems', 'process_systems', required=False, placeholder=c['systems_ph'])
               + field(c['volume_label'], 'work-volume', 'work_volume', required=False, placeholder=c['volume_ph'])
               + select(c['role_label'], 'process-role', 'process_role', c['role_choices'], required=False, placeholder=c['choose'])
               + select(c['timing_label'], 'process-timing', 'process_timing', c['timing_choices'], required=False, placeholder=c['choose']))
    process = process.replace('class="form-input"', 'class="form-input" disabled')
    after = (f'<fieldset data-process-fields hidden disabled class="stack" style="display:none;border:0;padding:0;margin:0;min-width:0;">'
             f'<legend class="label">{esc(c["process_legend"])}</legend>{process}</fieldset>'
             + f'<noscript><p class="caption muted">{esc(c["nojs"])}</p></noscript>')
    return inquiry, after


def contact_form(c, source, lang, select_html=''):
    common = C_IT if lang == 'it' else C_EN
    phone_hint = 'Includi il prefisso internazionale.' if lang == 'it' else 'Include the country code.'
    fields = ''.join(field(l, i, n, t, autocomplete=ac, required=(t != 'tel'), hint=phone_hint if t == 'tel' else '')
                     for l, i, n, t, ac in c['fields'])
    intake_attrs = ''
    before = after = ''
    if source == 'contatti':
        before, after = contact_intake(c, lang)
        intake_attrs = f' data-process-intake data-process-submit="{esc(c["process_submit"])}" data-general-submit="{esc(c["submit"])}"'
    consent = (f'<div class="form-checkbox-group required"><input type="checkbox" id="privacy-consent" name="privacy_consent" class="form-checkbox" required aria-required="true" aria-describedby="privacy-error">'
               f'<label for="privacy-consent" class="form-checkbox-label">{c["consent_html"]}</label></div><span id="privacy-error" class="form-error" style="display:none;" aria-live="polite"></span>')
    return (f'<form action="{FORMCARRY}" method="POST" class="contact-form form" id="contact-form" data-ajax="true"{intake_attrs}>'
            f'<input type="hidden" name="source" value="{source}">{before}<div class="form__row form__row--2">{fields}</div>{select_html}'
            f'{field(c["message"], "message", "message", "textarea", placeholder=c["message_ph"], hint=common["message_hint"])}'
            f'{after}{discovery_source(common)}{consent}'
            f'<button type="submit" class="btn btn--primary btn--block btn--lg" style="white-space:normal;text-align:center;padding-top:12px;padding-bottom:12px;"><span data-submit-label>{esc(c["submit"])}</span>{icon("arrow", 16, 1.75)}</button>'
            f'<p class="caption muted" style="margin:0;">{esc(c["helper"])}</p></form>'
            f'<div id="form-success" class="form-success" style="display:none;" role="status"><h3>{esc(c["success_h3"])}</h3><p>{esc(c["success_p"])}</p></div>')


def contatti(lang):
    c = C_IT if lang == 'it' else C_EN
    page = Page(lang=lang, path=c['path'], title=c['title'], description=c['description'], alt=c['alt'], chat=True, form_source='contatti')
    a = page.asset
    head = page_head(c['eyebrow'], c['h1'], c['lead'])
    form = card(f'<h2 id="richiesta" class="h3" style="margin-bottom:12px;">{esc(c["form_h2"])}</h2>'
                f'<p class="muted body-sm" style="margin-bottom:24px;">{esc(c["form_intro"])} '
                f'<a href="mailto:{ORG["email"]}">{ORG["email"]}</a></p>' + contact_form(c, 'contatti', lang), cls='card--pad-lg')
    info = card('<div class="stack stack--lg">' + ''.join(f'<div class="info-row">{icon_badge(ic)}<div><p class="caption">{esc(k)}</p><p class="label">{esc(v)}</p></div></div>' for ic, k, v in c['info']) + '</div>', cls='card--pad-lg')
    nxt = card(f'<h3 class="h4" style="margin-bottom:16px;">{esc(c["next_h3"])}</h3><ol class="numbered">' + ''.join(f'<li>{esc(s)}</li>' for s in c['next']) + '</ol>', cls='card--pad-lg')
    side = f'<div class="stack stack--lg">{info}{nxt}<img class="photo" src="{a("src/assets/img/2026/incontro.jpg")}" alt="" loading="lazy" width="1600" height="900" style="aspect-ratio:16/9;"></div>'
    main = section(f'<div class="grid grid--7-5" style="align-items:start;">{form}{side}</div>', cls='section--flush-top', id_='valuta-processo')
    answer = section(answer_block(c['answer_lead'], c['answer_facts'], c['answer_meta']), cls='section--flush-top', container='container--narrow')
    faqs = faq_section(c['faq'], FAQ_TITLE[lang])
    body = head + main + answer + faqs
    org = ld_org(lang)
    page.jsonld = [ld_webpage(page, c['title'], types='ContactPage', extra={'mainEntity': {'@id': SITE + '/#organization'}}), org, ld_faq(c['faq'])]
    return page, body


# ---------------------------------------------------------------- strategy-session landing

L_IT = dict(
    path='sessione-strategica.html', alt='en/strategy-session.html',
    title='Sessione strategica AI gratuita per PMI | PugliAI',
    description='Richiedi una sessione gratuita di 45 minuti con un consulente PugliAI. Entro 48 ore dalla sessione ricevi un piano con le priorità e una stima del ROI.',
    tag='Sessione gratuita · 45 minuti', h1='Dove conviene usare l’AI nella tua impresa?',
    lead='Valuta con un consulente senior 2–3 applicazioni dell’AI per i tuoi processi. Entro 48 ore dalla videochiamata ricevi un piano con le priorità e una stima del ritorno sull’investimento (ROI).',
    bullets=['Risposta entro 2 ore lavorative', 'Nessun obbligo di acquisto', 'Dati trattati secondo il GDPR'],
    form_h2='Richiedi una sessione gratuita', form_p='Ti scriviamo entro 2 ore lavorative per concordare giorno e ora (lun–ven, 9:00–18:00).',
    fields=[('Nome e cognome', 'name', 'name', 'text', 'name'), ('Email aziendale', 'email', 'email', 'email', 'email'), ('Azienda', 'company', 'company', 'text', 'organization'), ('Telefono (facoltativo)', 'phone', 'phone', 'tel', 'tel')],
    when_label='Quando vorresti iniziare il progetto? (facoltativo)', when=[('', 'Da definire'), ('subito', 'Il prima possibile'), ('3-mesi', 'Nei prossimi tre mesi'), ('valutazione', 'Sto solo valutando')],
    message='Cosa vorresti migliorare?', message_ph='Due righe sui processi che ti fanno perdere più tempo.',
    consent_html='Ho letto l’<a href="privacy.html" target="_blank" rel="noopener">informativa sulla privacy</a> e acconsento al trattamento dei dati per rispondere alla mia richiesta (Reg. UE 2016/679).',
    submit='Richiedi la sessione gratuita', helper='La sessione è gratuita e senza impegno.',
    success_h3='Richiesta ricevuta.', success_p='Ti ricontattiamo entro 2 ore lavorative per fissare la sessione.',
    logos_caption='Clienti e partner',
    stats=[('2 h', 'lavorative per la risposta'), ('45 min', 'di videochiamata'), ('2–3', 'applicazioni AI da valutare'), ('48 h', 'dalla sessione per ricevere il piano')],
    why_eyebrow='Durante la sessione', why_h2='Su cosa lavoriamo insieme?',
    why=[('clock', 'Tempo impiegato', 'Scegliamo un’attività ricorrente, come la preparazione dei preventivi, e stimiamo quante ore richiede al mese.'),
         ('flag', 'Passaggi da automatizzare', 'Verifichiamo quali dati sono disponibili, quali strumenti usi e dove serve l’approvazione di una persona.'),
         ('trend', 'Risultati da misurare', 'Confrontiamo i costi previsti con il risparmio potenziale e scegliamo come verificare i risultati.')],
    get_eyebrow='Cosa ottieni', get_h2='Un piano per decidere da dove iniziare.',
    get=['Una valutazione preliminare dei tuoi processi', '2–3 possibili applicazioni dell’AI nel tuo settore', 'Una stima del ROI basata sui tuoi dati', 'Priorità, tempi e prossimi passi per iscritto'],
    roi_note='La stima è indicativa. Per i progetti con garanzia contrattuale misuriamo il ROI sugli indicatori concordati. Se non raggiungiamo il 150% entro 12 mesi, continuiamo a lavorare senza costi aggiuntivi.',
    roi_link=('Prezzi e condizioni della garanzia', 'investimenti-ai.html'),
    get_note='Nessun contratto da firmare. Se non emergono opportunità concrete, te lo diciamo con chiarezza.',
    how_eyebrow='Come funziona', how_h2='Tre passaggi.',
    how=[('Invia la richiesta', 'Ti scriviamo entro 2 ore lavorative per concordare la data.'), ('Partecipa alla sessione', 'Dedichi 45 minuti al tuo progetto in videochiamata con un consulente senior.'), ('Ricevi il piano', 'Entro 48 ore dalla sessione ricevi le priorità, una stima del ROI e i prossimi passi.')],
    who_eyebrow='Chi tiene la sessione', who_h2='Un consulente senior del team PugliAI.',
    who_p='Gregor Marić, fondatore e CEO di PugliAI, guida il team di consulenza.',
    who=['Oltre quindici anni di esperienza in automazione e intelligenza artificiale per le imprese', 'Autore del libro «Oltre il divario digitale»', 'PugliAI tra le startup vincitrici di ComNext, iniziativa di Comtel e WDA', 'Fondatore del canale YouTube RPA Champion'],
    faq=[('La sessione strategica è davvero gratuita?', 'Sì, completamente gratuita e senza obbligo di acquisto. Dura 45 minuti e comprende una valutazione preliminare, l’analisi delle opportunità AI per il tuo settore, una stima del ROI e una mini-roadmap.'),
         ('La mia azienda è troppo piccola per l’AI?', 'Lavoriamo con PMI da 10 a 500 dipendenti in tutti i settori. Durante la sessione valutiamo insieme le opportunità adatte alle tue dimensioni e al tuo budget.'),
         ('Cosa devo preparare?', 'Una panoramica dei processi principali, le sfide operative, gli obiettivi di crescita e un budget indicativo per l’innovazione. Non servono dati tecnici.')],
    final_h2='Quale processo vorresti migliorare?', final_lead='Descrivilo in poche righe. Ti scriveremo per concordare la data della sessione.',
    sticky='Richiedi la sessione gratuita', header_cta='Vai al modulo', lang_link='EN',
)

L_EN = dict(
    path='en/strategy-session.html', alt='sessione-strategica.html',
    title='Free AI strategy session for SMEs (45 minutes) | PugliAI',
    description='Request a free 45-minute session with a PugliAI consultant. Get a plan with your priorities and an ROI estimate within 48 hours of the session.',
    tag='Free session · 45 minutes', h1='Where could AI help your business?',
    lead='Explore 2–3 uses for AI in your workflows with a senior consultant. Within 48 hours of your video call, you’ll receive a plan with your priorities and an estimate of your return on investment (ROI).',
    bullets=['Reply within 2 business hours', 'No obligation to buy', 'Data handled under GDPR'],
    form_h2='Request a free session', form_p='We’ll email you within 2 business hours to agree on a date and time (Mon–Fri, 9:00–18:00 Italian time).',
    fields=[('Full name', 'name', 'name', 'text', 'name'), ('Business email', 'email', 'email', 'email', 'email'), ('Company', 'company', 'company', 'text', 'organization'), ('Phone (optional)', 'phone', 'phone', 'tel', 'tel')],
    when_label='When would you like to start the project? (optional)', when=[('', 'Undecided'), ('subito', 'As soon as possible'), ('3-mesi', 'Within the next three months'), ('valutazione', 'Just evaluating')],
    message='What would you like to improve?', message_ph='Two lines on the processes that cost you the most time.',
    consent_html='I have read the <a href="privacy.html" target="_blank" rel="noopener">privacy policy</a> and consent to the processing of my data to answer my request (EU Reg. 2016/679).',
    submit='Request a free session', helper='The session is free and carries no obligation to buy.',
    success_h3='Request received.', success_p='We will contact you within 2 business hours to schedule the session.',
    logos_caption='Clients and partners',
    stats=[('2 h', 'business hours for a reply'), ('45 min', 'on a video call'), ('2–3', 'potential uses for AI'), ('48 h', 'from the session to your written plan')],
    why_eyebrow='During the session', why_h2='What will we work on together?',
    why=[('clock', 'Time spent', 'We pick a recurring task such as preparing quotes and estimate how many hours it takes each month.'),
         ('flag', 'Steps to automate', 'We check what data is available, which tools you use and where someone needs to approve the work.'),
         ('trend', 'Results to measure', 'We compare expected costs with potential savings and decide how to measure the results.')],
    get_eyebrow='What you get', get_h2='A plan to help you decide where to start.',
    get=['A preliminary review of your workflows', '2–3 potential applications of AI in your industry', 'An ROI estimate based on your data', 'Written priorities, timelines and next steps'],
    roi_note='The estimate is indicative. For projects with a contractual guarantee, we measure ROI using agreed metrics. If ROI falls short of 150% within 12 months, we keep working at no extra cost.',
    roi_link=('Pricing and guarantee terms', 'ai-investment.html'),
    get_note='No contract to sign. If no concrete opportunities emerge, we tell you clearly.',
    how_eyebrow='How it works', how_h2='Three steps.',
    how=[('Send your request', 'We’ll email you within 2 business hours to agree on a time.'), ('Join the session', 'Discuss your project with a senior consultant on a 45-minute video call.'), ('Receive your plan', 'Within 48 hours of the session you’ll receive priorities, an ROI estimate and next steps.')],
    who_eyebrow='Who runs the session', who_h2='A senior consultant from PugliAI.',
    who_p='Gregor Marić, founder and CEO of PugliAI, leads the consulting team.',
    who=['Over fifteen years of experience in automation and artificial intelligence for businesses', 'Author of the book «Oltre il divario digitale»', 'PugliAI selected among the winning startups of ComNext, an initiative by Comtel and WDA', 'Founder of the RPA Champion YouTube channel'],
    faq=[('Is the strategy session really free?', 'Yes, completely free and with no obligation to buy. It lasts 45 minutes and includes a preliminary review, an analysis of the AI opportunities for your sector, an ROI estimate and a mini-roadmap.'),
         ('Is my company too small for AI?', 'We work with SMEs from 10 to 500 employees across all sectors. During the session we assess together the opportunities suited to your size and budget.'),
         ('What should I prepare?', 'An overview of your main processes, operational challenges, growth goals and an indicative innovation budget. No technical data needed.')],
    final_h2='Which process would you like to improve?', final_lead='Describe it in a few words. We’ll email you to arrange a time for your session.',
    sticky='Request a free session', header_cta='Request form', lang_link='IT',
)

LOGOS = [('clients/mycia_logo.svg', 'MyCia'), ('clients/tiledesk-logo.png', 'Tiledesk'), ('clients/comtel.png', 'Comtel'),
         ('partners/assist_digital_logo.png', 'Assist Digital'), ('clients/bcc_studio_logo.png', 'BCC Studio'), ('partners/plug_and_play_logo.png', 'Plug and Play')]


def landing(lang):
    c = L_IT if lang == 'it' else L_EN
    page = Page(lang=lang, path=c['path'], title=c['title'], description=c['description'], alt=c['alt'], form_source='landing-sessione-strategica', own_header=True, body_class='has-sticky-cta')
    a = page.asset
    alt_href = '/en/strategy-session.html' if lang == 'it' else '/sessione-strategica.html'
    header = (f'<a href="#main-content" class="skip-link">{"Vai al contenuto principale" if lang == "it" else "Skip to main content"}</a>'
              f'<header class="lp-header" role="banner"><div class="lp-header__inner"><a href="index.html" class="logo" aria-label="PugliAI">'
              f'<img class="brand-logo-nav" src="/src/assets/img/brand/pugliai-logo-white-horizontal.svg" alt="" width="126" height="41"></a>'
              f'<div class="lp-header__actions"><a class="btn btn--ghost header__contact" href="mailto:sales@pugliai.com">sales@pugliai.com</a>'
              f'<a class="lang" href="{alt_href}" hreflang="{"en" if lang == "it" else "it"}">{icon("globe", 15)}<strong>{c["lang_link"]}</strong></a>'
              f'<a class="btn btn--primary btn--sm" href="#prenota">{esc(c["header_cta"])}</a></div></div></header>')
    when = (f'<div class="field form-group"><label for="timing" class="form-label">{esc(c["when_label"])}</label><select id="timing" name="timing" class="form-input">'
            + ''.join(f'<option value="{v}">{esc(l)}</option>' for v, l in c['when']) + '</select></div>')
    form = card(f'<h2 class="h3" style="margin-bottom:6px;">{esc(c["form_h2"])}</h2><p class="muted body-sm" style="margin-bottom:20px;">{esc(c["form_p"])}</p>' + contact_form(c, 'landing-sessione-strategica', lang, select_html=when), cls='card--pad-lg')
    hero_text = (f'<div class="hero__text"><div>{tag(c["tag"])}</div><h1 class="h1">{esc(c["h1"])}</h1><p class="lead">{esc(c["lead"])}</p>{checks(c["bullets"])}</div>')
    hero = f'<section class="hero"><div class="container"><div class="hero__grid" style="align-items:start;">{hero_text}<div id="prenota">{form}</div></div></div></section>'
    logos = (f'<section class="logo-strip" aria-label="{esc(c["logos_caption"])}"><div class="container"><p class="logo-strip__caption">{esc(c["logos_caption"])}</p><div class="logo-strip__grid">'
             + ''.join(f'<div class="logo-strip__cell"><img src="{a("src/assets/img/" + f)}" alt="{esc(n)}" loading="lazy"></div>' for f, n in LOGOS) + '</div></div></section>')
    st = section(stats(c['stats']), cls='section--tight')
    why = section(section_head(c['why_eyebrow'], c['why_h2']) + grid([feature_card(*w) for w in c['why']], 3))
    get = section(f'<div class="grid grid--2" style="align-items:center;"><div>{section_head(c["get_eyebrow"], c["get_h2"])}{checks(c["get"])}<p class="muted body-sm mt-6">{esc(c["get_note"])}</p>'
                  f'<p class="muted body-sm">{esc(c["roi_note"])} <a href="{c["roi_link"][1]}">{esc(c["roi_link"][0])}</a></p></div>'
                  f'<img class="photo photo--tall" src="{a("src/assets/img/2026/incontro.jpg")}" alt="" loading="lazy" width="1600" height="900"></div>', cls='section--white')
    how = section(section_head(c['how_eyebrow'], c['how_h2']) + steps(c['how'], cols=3))
    who = section(f'<div class="grid grid--5-7 card card--flush" style="gap:0;"><img src="{a("src/assets/img/2026/founder-stage.jpg")}" alt="Gregor Marić" loading="lazy" style="width:100%;height:100%;min-height:280px;object-fit:cover;">'
                  f'<div class="stack" style="padding:40px;justify-content:center;">{eyebrow(c["who_eyebrow"])}<h2 class="h3">{esc(c["who_h2"])}</h2><p class="muted" style="margin:0;">{esc(c["who_p"])}</p>{checks(c["who"], "checks--sm")}</div></div>', cls='section--flush-top')
    faqs = faq_section(c['faq'], FAQ_TITLE[lang])
    final = cta_band(c['final_h2'], c['final_lead'], c['sticky'], '#prenota')
    page.sticky_cta = f'<div class="lp-sticky-cta"><a class="btn btn--primary btn--block" href="#prenota">{esc(c["sticky"])}</a></div>'
    body = header + hero + logos + st + why + get + how + who + faqs + final
    body = body.replace('<a href="#main-content" class="skip-link">', '<a href="#prenota" class="skip-link">', 1)
    page.jsonld = [ld_webpage(page, c['title']), ld_faq(c['faq'])]
    return page, body


# ---------------------------------------------------------------- success + login

def success(lang):
    if lang == 'it':
        page = Page(lang='it', path='success.html', title='Messaggio inviato | PugliAI', description='Grazie per averci contattato: abbiamo ricevuto il tuo messaggio e ti risponderemo entro 2 ore lavorative.', alt='en/success.html', noindex=True)
        h1, p, btn_l, li = 'Messaggio inviato.', 'Grazie per averci contattato. Abbiamo ricevuto il tuo messaggio e ti risponderemo entro 2 ore lavorative.', 'Torna alla home', 'Nel frattempo, seguici su LinkedIn.'
    else:
        page = Page(lang='en', path='en/success.html', title='Message sent | PugliAI', description='Thank you for contacting us: we have received your message and will reply within 2 business hours.', alt='success.html', noindex=True)
        h1, p, btn_l, li = 'Message sent.', 'Thank you for contacting us. We have received your message and will reply within 2 business hours.', 'Back to the homepage', 'In the meantime, follow us on LinkedIn.'
    body = section(f'<div class="center-block success-hero"><div class="stack" style="align-items:center;">{icon_badge("check", "lg")}<h1 class="h1">{esc(h1)}</h1><p class="lead">{esc(p)}</p>'
                   f'<div class="cluster cluster--center">{btn(btn_l, "index.html")}<a class="btn btn--ghost" href="{ORG["linkedin"]}" rel="noopener" target="_blank">{esc(li)}</a></div></div></div>')
    page.jsonld = [ld_webpage(page, page.title)]
    return page, body


def login():
    page = Page(lang='it', path='login.html', title='Area riservata | PugliAI', description='Area riservata PugliAI: accesso per i clienti ai materiali di progetto.', noindex=True)
    body = section(f'<div class="center-block" style="min-height:60vh;justify-content:center;"><div class="card card--pad-lg" style="width:100%;max-width:560px;text-align:left;">'
                   f'<h1 class="h3" style="margin-bottom:16px;">Area riservata</h1>'
                   f'<p class="lead">Per richiedere l’accesso ai materiali del tuo progetto, contatta il team PugliAI.</p>'
                   f'<p class="muted body-sm">Scrivi a <a href="mailto:{ORG["email"]}">{ORG["email"]}</a>, indicando il nome dell’azienda e del progetto.</p>'
                   f'<div class="stack mt-6">{btn("Contatta il team", "mailto:" + ORG["email"])}{ghost_link("Torna alla home", "index.html")}</div></div></div>')
    page.jsonld = [ld_webpage(page, page.title)]
    return page, body


def build_all():
    for lang in ('it', 'en'):
        yield contatti(lang)
        yield landing(lang)
        yield success(lang)
    yield login()
