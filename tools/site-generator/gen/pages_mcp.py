"""MCP services and introductory guide, including their English mirrors."""
from .html import btn, esc, faq, link, section, section_head
from .site import ld_service, modified_date_text, versioned_asset
from .templates import detail_page
from .offer_links import enquiry_url
from .connector_tasks import connector_comparison


ROUTES = {
    'guide': ('cos-e-mcp.html', 'en/what-is-mcp.html'),
    'development': ('sviluppo-mcp.html', 'en/mcp-development.html'),
    'plugins': ('plugin-ai.html', 'en/ai-plugins.html'),
}
CONTACT = {lang: enquiry_url(lang, 'mcp', request='assessment') for lang in ('it', 'en')}


def render(lang, kind, label, spec, service=None):
    """Use the visible breadcrumb and page description for structured data too."""
    it = lang == 'it'
    path, alt = ROUTES[kind] if it else reversed(ROUTES[kind])
    if kind == 'guide':
        parent = ('Risorse', 'risorse.html') if it else ('Resources', 'resources.html')
    else:
        parent = ('Servizi', 'servizi.html') if it else ('Services', 'services.html')
    root = '' if it else 'en/'
    spec.update(path=path, alt=alt, breadcrumb=[('Home', 'index.html'), parent, (label, '')],
                crumb_urls=[root + 'index.html', root + parent[1], path])
    feature = {'development': 'mcp-demo', 'plugins': 'connector-comparison'}.get(kind)
    if feature:
        css = versioned_asset(f'/src/assets/css/{feature}.css')
        js = versioned_asset(f'/src/assets/js/{feature}.js')
        spec.update(extra_head=f'\n    <link rel="stylesheet" href="{css}">',
                    extra_scripts=f'<script src="{js}" defer></script>')
    page, body = detail_page(lang, spec)
    if service:
        page.jsonld.append(ld_service(page, label, page.description, service))
    return page, body


def enquiry(lang):
    if lang == 'it':
        return ('cta', 'Quale programma usi in azienda?',
                'Scrivici il nome del software e una domanda che vorresti fare all’AI. Per iniziare basta un esempio inventato.',
                'Chiedi una valutazione gratuita', CONTACT[lang], 'Scrivi a PugliAI', 'mailto:sales@pugliai.com')
    return ('cta', 'What software does your team use?',
            'Tell us its name and one question you would like to ask AI. A fictional example is enough to get started.',
            'Request a free assessment', CONTACT[lang], 'Email PugliAI', 'mailto:sales@pugliai.com')


def order_example(lang):
    """Native disclosures keep all three outcomes available without scripts."""
    if lang == 'it':
        heading = ('Prova con un ordine', 'Cosa può fare l’assistente?',
                   'Scegli una domanda. In questo esempio con dati inventati, il reparto vendite può consultare le spedizioni. I costi di produzione restano riservati e solo la logistica può modificare un ordine.')
        items = [
            ('«È partito l’ordine 482?»', '<p><strong>«È ancora in magazzino. Il ritiro è previsto oggi alle 16.»</strong></p><p>Il server MCP verifica i permessi e chiede al gestionale lo stato e l’ora del ritiro. L’assistente usa quei due dati per risponderti. Prima di avvisare il cliente puoi verificare la scheda dell’ordine.</p>'),
            ('«Quanto ci è costato produrlo?»', '<p><strong>«Non ho accesso ai costi di produzione.»</strong></p><p>In questa configurazione il gestionale riserva i costi alla direzione. Il collegamento esclude quel campo anche quando il commerciale lo chiede esplicitamente.</p>'),
            ('«Sposta il ritiro a domani.»', '<p><strong>«Posso consultare la spedizione. Per cambiare la data, contatta la logistica.»</strong></p><p>Il collegamento consente solo la lettura. Per abilitare una modifica bisogna prevedere un’operazione separata e decidere chi può autorizzarla.</p>')]
    else:
        heading = ('Try an order lookup', 'What can the assistant do?',
                   'Choose a question. In this fictional example, sales staff can view shipments. They cannot see production costs or edit an order.')
        items = [
            ('“Has order 482 shipped?”', '<p><strong>“It’s still in the warehouse. Pickup is scheduled for 4 pm today.”</strong></p><p>The MCP server checks permissions and requests the status and pickup time from the order system. The assistant uses those two fields to answer. You can check the order record before contacting the customer.</p>'),
            ('“How much did it cost us to make?”', '<p><strong>“I don’t have access to production costs.”</strong></p><p>Here the order system restricts costs to management. The connection excludes that field even when the sales rep explicitly requests it.</p>'),
            ('“Move pickup to tomorrow.”', '<p><strong>“I can check shipping details. Contact logistics to reschedule.”</strong></p><p>This connection only allows lookups. Updating a date would require a separate operation and a decision about who can approve it.</p>')]
    paths = ([('Verifica se puoi collegare ChatGPT', 'collegare-chatgpt-al-gestionale.html'),
              ('Crea un collegamento', 'sviluppo-mcp.html'),
              ('Confronta i connettori', 'plugin-ai.html#scelta'),
              ('Gestisci un server esistente', 'hosting-mcp.html#prezzi')] if lang == 'it' else
             [('Check if you can connect ChatGPT', 'connect-chatgpt-to-business-software.html'),
              ('Build a connection', 'mcp-development.html'),
              ('Compare connectors', 'ai-plugins.html#options'),
              ('Manage an existing server', 'mcp-hosting.html#pricing')])
    actions = '<div class="cluster mt-6">' + ''.join(link(*path) for path in paths) + '</div>'
    return ('html', section(section_head(*heading) + faq(items) + actions, container='container--narrow',
                            id_='esempio' if lang == 'it' else 'example'))


def guide(lang):
    date = modified_date_text(ROUTES['guide'][0 if lang == 'it' else 1], lang)
    if lang == 'it':
        return render(lang, 'guide', 'Cos’è MCP?', dict(
            title='Cos’è MCP e come funziona? Esempi per le PMI | PugliAI',
            description='MCP spiegato in italiano con un esempio di magazzino. Scopri come ChatGPT o Claude possono consultare il gestionale e quali limiti puoi impostare.',
            eyebrow='Guida per le imprese', h1='Cos’è MCP, in parole semplici?',
            lead='MCP è un insieme di regole che permette a un assistente di intelligenza artificiale di comunicare con altri programmi. Così puoi chiedere in chat se un ordine è partito e ottenere la risposta dal gestionale.',
            cta=('Prova un esempio', '#esempio'), ghost=('Come si crea il collegamento', 'sviluppo-mcp.html'),
            sections=[
                order_example(lang),
                ('steps', 'Come funziona', 'Dalla chat al gestionale e ritorno.',
                 'MCP significa Model Context Protocol. È uno standard aperto, cioè un insieme di regole pubbliche che programmi diversi possono usare per capirsi.', [
                     ('Tu fai la domanda', 'Scrivi in italiano nell’assistente che usi, per esempio ChatGPT o Claude. Con il collegamento attivo, l’assistente può chiedere di cercare l’ordine 482.'),
                     ('Il server MCP consulta i dati', 'Il server MCP è il programma che riceve la richiesta. Nel nostro esempio controlla cosa puoi vedere e interroga il software che gestisce gli ordini.'),
                     ('L’assistente ti risponde', 'Riceve lo stato della spedizione e lo riassume. Se i dati mancano o la ricerca fallisce, la risposta deve segnalarlo. Una data prevista non conferma la partenza.')]),
                ('features', 'Altri esempi', 'Che cosa potresti chiedere in azienda?', None, [
                     ('bag', 'Vendite', '«Quali preventivi scadono venerdì?» L’assistente consulta il programma in cui il reparto commerciale registra clienti e trattative, chiamato anche CRM.'),
                     ('factory', 'Produzione', '«Quanti pezzi del codice A12 sono disponibili a Bari?» Il gestionale distingue le scorte già prenotate da quelle che puoi ancora vendere.'),
                     ('doc', 'Assistenza', '«Dove trovo le istruzioni per il reso?» Un collegamento all’archivio può restituire la procedura e il documento da verificare.')], 3),
                ('links', 'I termini da conoscere', 'Cosa serve per iniziare?', [
                     ('Plugin, app e connettori', 'Sono le opzioni che puoi trovare nell’assistente per aggiungere una funzione. Verifica se esiste già quella che ti serve.', 'plugin-ai.html'),
                     ('Sviluppo di un server MCP', 'Se manca una funzione, possiamo costruire il collegamento su misura per il tuo software.', 'sviluppo-mcp.html'),
                     ('Hosting MCP', 'Una volta creato il collegamento, serve un posto dove tenerlo in funzione e qualcuno che lo aggiorni.', 'hosting-mcp.html')]),
                ('faq', [
                     ('MCP è un’intelligenza artificiale?', 'MCP è lo standard di comunicazione. L’assistente interpreta la domanda, il gestionale conserva i dati e il server MCP permette ai due di scambiarsi richieste e risultati.'),
                     ('Devo comprare un altro computer?', 'Un server MCP è un programma. Può funzionare su un computer adatto che hai già oppure in cloud. La scelta dipende dal software aziendale e da come si collega l’assistente.'),
                     ('Chi vede le informazioni?', 'Dipende dai permessi e dai servizi scelti. Con un assistente in cloud, i risultati possono raggiungere il fornitore anche se il server MCP è in azienda. Prima di attivarlo, verifica quali campi vengono condivisi e con chi.'),
                     ('Mi serve MCP per riassumere un documento?', 'Per un singolo documento che puoi condividere può bastare aprirlo nell’assistente. Un collegamento diventa utile quando devi cercare spesso la versione aggiornata in un archivio o consultare dati che cambiano.')]),
                ('text', 'Per approfondire', 'Lo standard ufficiale', [
                    f'Il team PugliAI ha aggiornato la guida il {date}. Puoi consultare anche l’<a href="https://modelcontextprotocol.io/docs/getting-started/intro">introduzione ufficiale a MCP</a> in inglese.']),
                enquiry(lang)]))
    return render(lang, 'guide', 'What is MCP?', dict(
        title='What is MCP? A practical guide for small businesses | PugliAI',
        description='Follow an order lookup to see how ChatGPT or Claude can query your business software through MCP and what access limits you can set.',
        eyebrow='A guide for businesses', h1='What is MCP in simple terms?',
        lead='MCP is a set of rules that lets an AI assistant communicate with other software. Ask in chat whether an order has shipped and the answer can come from your order system.',
        cta=('Try an example', '#example'), ghost=('How to build a connection', 'mcp-development.html'),
        sections=[
            order_example(lang),
            ('steps', 'How it works', 'From chat to your order system and back.',
             'MCP stands for Model Context Protocol. It is an open standard, a public set of rules that different applications can use to understand one another.', [
                 ('You ask a question', 'Type in everyday language in an assistant such as ChatGPT or Claude. With the connection active, it can request a lookup for order 482.'),
                 ('The MCP server checks the data', 'An MCP server is the program that receives the request. In our example, it checks what you can see and queries your order system.'),
                 ('The assistant replies', 'It summarises the shipment status. The answer should flag missing data or a failed lookup. A scheduled pickup does not prove the order shipped.')]),
            ('features', 'More examples', 'What else could your team ask?', None, [
                 ('bag', 'Sales', '“Which quotes expire on Friday?” The assistant checks the system your sales team uses to track customers and deals, also called a CRM.'),
                 ('factory', 'Production', '“How many A12 parts are available in Bari?” The inventory system distinguishes reserved stock from units still available to sell.'),
                 ('doc', 'Support', '“Where can I find return instructions?” A connection to your document library can return the procedure and the source for you to check.')], 3),
            ('links', 'Useful terms', 'What do you need to get started?', [
                 ('Plugins, apps and connectors', 'These are options your assistant may offer to add a capability. Check whether one already meets your needs.', 'ai-plugins.html'),
                 ('MCP server development', 'If a capability is missing, we can build a custom connection for your software.', 'mcp-development.html'),
                 ('MCP hosting', 'Once built, the connection needs a place to run and someone to keep it up to date.', 'mcp-hosting.html')]),
            ('faq', [
                 ('Is MCP an AI model?', 'MCP is the communication standard. The assistant interprets the question, your software holds the records and the MCP server lets them exchange requests and results.'),
                 ('Do I need to buy another computer?', 'An MCP server is software. It can run on an existing suitable machine or in the cloud. The choice depends on the business software and how the assistant connects.'),
                 ('Who sees the information?', 'This depends on permissions and services. With a cloud assistant, results may reach the provider even when the MCP server runs on your premises. Check which fields go to whom before enabling it.'),
                 ('Do I need MCP to summarise a document?', 'For a single document you are allowed to share, opening it in your assistant may be enough. A connection helps when you regularly need the latest version from a library or have to query changing data.')]),
            ('text', 'Further reading', 'The official standard', [
                f'The PugliAI team updated this guide on {date}. See the <a href="https://modelcontextprotocol.io/docs/getting-started/intro">official introduction to MCP</a> for more detail.']),
            enquiry(lang)]))



def stock_example(lang):
    """The three questions and answers are readable even without JavaScript."""
    if lang == 'it':
        heading = ('Esempio di magazzino', '«Posso promettere 50 pezzi al cliente?»',
                   'Immagina di lavorare nell’ufficio vendite. Hai 80 pezzi in magazzino, ma 45 sono già prenotati. Quanti ne puoi offrire oggi?')
        label, role = 'Simulazione con dati inventati', 'Ufficio vendite'
        record = 'Scheda articolo A12'
        fields = ('In magazzino', 'Già prenotati', 'Disponibili')
        quantity, ask = 'Pezzi richiesti dal cliente', 'Cosa vuoi chiedere all’assistente?'
        questions = [
            ('stock', 'Bastano i pezzi?', 'No, mancano 15 pezzi.',
             'Puoi offrirne 35. Prima di prometterne 50, verifica quando arriverà la prossima fornitura.'),
            ('cost', 'Quanto li abbiamo pagati?', 'Il costo di acquisto è riservato.',
             'In questo esempio solo la direzione può vedere i costi. Il gestionale comunica all’assistente le quantità e tiene nascosti i prezzi di acquisto.'),
            ('reserve', 'Prenotali per me.', 'Nessuna prenotazione effettuata.',
             'Puoi controllare le scorte. Per mettere da parte i pezzi devi chiedere al responsabile del magazzino.')]
        check = 'Per controllare la risposta, apri la scheda dello stesso articolo nel tuo gestionale e confronta la disponibilità nello stesso deposito.'
        instructions = 'Cambia la quantità e prova a chiedere il prezzo di acquisto o a prenotare i pezzi.'
        watch = 'Guarda la simulazione in 20 secondi'
        transcript = 'Nel video senza audio, su 80 pezzi ne restano 35 disponibili. Per un ordine da 50 ne mancano 15, per uno da 30 bastano. Il prezzo di acquisto resta nascosto e il magazzino non cambia.'
        next_step = 'Ora passa all’ordine 482.'
        prompt = 'Quale gestionale usi? Indica il nome, la versione se la conosci e una domanda sulle scorte. Bastano dati inventati.'
        action = 'Verifica il mio gestionale'
        guide, link_text = 'cos-e-mcp.html#esempio', 'Prova cosa può chiedere l’ufficio vendite'
    else:
        heading = ('Warehouse example', '“Can I promise the customer 50 units?”',
                   'Imagine you work in sales. You have 80 units in stock, but 45 are already reserved. How many can you offer today?')
        label, role = 'Simulation with sample data', 'Sales team'
        record = 'Inventory record A12'
        fields = ('In stock', 'Reserved', 'Available')
        quantity, ask = 'Units requested by the customer', 'What would you like to ask the assistant?'
        questions = [
            ('stock', 'Do we have enough?', 'No, you’re 15 units short.',
             'You can offer 35. Check when the next delivery is due before promising 50.'),
            ('cost', 'What did we pay?', 'The purchase price is private.',
             'Only management can see costs in this example. The inventory system shares quantities with the assistant and keeps purchase prices private.'),
            ('reserve', 'Reserve them for me.', 'No units have been reserved.',
             'You can check stock levels. Ask the warehouse manager to set units aside.')]
        check = 'To check the answer, look up the same item in your software and compare the available quantity at the same warehouse.'
        instructions = 'Change the quantity, then try asking for the purchase price or reserving stock.'
        watch = 'Watch the 20-second simulation'
        transcript = 'In this silent video, 35 of 80 units are available. An order for 50 falls 15 short. There is enough for 30. The purchase price stays hidden and stock levels do not change.'
        next_step = 'Now try order 482.'
        prompt = 'Which system do you use? Tell us the software name, version if known and a stock question. Fictional data is enough.'
        action = 'Check my software'
        guide, link_text = 'what-is-mcp.html#example', 'See what the sales team can ask'

    facts = ''.join(f'<div><dt>{esc(field)}</dt><dd data-stock-{key}>{n}</dd></div>'
                    for field, key, n in zip(fields, ('total', 'reserved', 'available'), (80, 45, 35)))
    buttons = ''.join(f'<button type="button" data-stock-action="{key}">{esc(question)}</button>'
                      for key, question, _, _ in questions)
    answers = ''.join(f'<div data-stock-reply="{key}"><p class="stock-demo__question">{esc(question)}</p>'
                      f'<strong>{esc(title)}</strong><p>{esc(explanation)}</p></div>'
                      for key, question, title, explanation in questions)
    video = versioned_asset(f'/src/assets/video/mcp-demo-{lang}.mp4')
    panel = f"""
        <p class="stock-instructions" hidden>{instructions}</p>
        <div class="stock-demo" lang="{lang}">
          <div class="stock-demo__bar"><span>{label}</span><span>{role}</span></div>
          <div class="stock-demo__body">
            <div class="stock-demo__record">
              <h3>{record}</h3>
              <dl>{facts}</dl>
              <div class="stock-demo__quantity" hidden>
                <label for="stock-units">{quantity} <strong data-stock-quantity>50</strong></label>
                <input id="stock-units" type="range" min="1" max="80" value="50">
              </div>
            </div>
            <div class="stock-demo__dialog">
              <h3>{ask}</h3>
              <div class="stock-demo__actions" role="group" aria-label="{esc(ask)}" hidden>{buttons}</div>
              <div class="stock-demo__answers" aria-live="polite" aria-atomic="true">{answers}</div>
            </div>
          </div>
        </div>
        <div class="cluster mt-6">
          <p class="body-sm">{esc(prompt)}</p>
          {btn(action, CONTACT[lang])}
        </div>
        <details class="stock-video">
          <summary>{watch}</summary>
          <video controls muted playsinline preload="none" width="1584" height="606"
                 aria-label="{watch}" aria-describedby="stock-transcript" src="{video}"></video>
          <p id="stock-transcript">{transcript}</p>
        </details>
        <div class="stock-notes prose">
          <p>{check}</p>
          <p>{next_step} <a href="{guide}">{link_text}</a>.</p>
        </div>"""
    return ('html', section(section_head(*heading) + panel, container='container--narrow',
                            id_='magazzino' if lang == 'it' else 'warehouse'))


def business_software_guides(lang):
    if lang == 'it':
        return ('features_white', 'Guide pratiche', 'Come collegare ChatGPT al gestionale', None, [
            ('book', 'Da dove comincio?', 'Scegli una domanda che fai spesso in ufficio e scopri cosa chiedere al fornitore del programma.', 'collegare-chatgpt-al-gestionale.html', 'Vedi le prime verifiche'),
            ('wallet', 'ChatGPT e TeamSystem', '«La fattura 24 risulta pagata?» Scopri quali dati servono per controllare il pagamento.', 'collegare-chatgpt-a-teamsystem.html', 'Leggi la guida per TeamSystem'),
            ('bag', 'ChatGPT e Zucchetti', '«Il cliente ha accettato il preventivo. Abbiamo già creato l’ordine?» Scopri come verificare la risposta.', 'collegare-chatgpt-a-zucchetti.html', 'Leggi la guida per Zucchetti')], 3)
    return ('features_white', 'Practical guides', 'How to connect ChatGPT to your business software', None, [
        ('book', 'Where do I start?', 'Pick a question you often ask at work and find out what to check with your software provider.', 'connect-chatgpt-to-business-software.html', 'See what to check first'),
        ('wallet', 'ChatGPT and TeamSystem', '“Has invoice 24 been paid?” Find out which records you need to check the payment.', 'connect-chatgpt-to-teamsystem.html', 'Read the TeamSystem guide'),
        ('bag', 'ChatGPT and Zucchetti', '“The customer accepted the quote. Have we created the order yet?” See how to check the answer.', 'connect-chatgpt-to-zucchetti.html', 'Read the Zucchetti guide')], 3)


def development(lang):
    if lang == 'it':
        return render(lang, 'development', 'Sviluppo server MCP', dict(
            title='Sviluppo server MCP su misura per aziende in Italia | PugliAI',
            description='Collega ChatGPT o Claude al gestionale, al CRM e ai documenti. PugliAI sviluppa server MCP per aziende italiane e verifica con te funzioni e permessi.',
            eyebrow='Integrazioni per le PMI italiane', h1='Sviluppiamo server MCP su misura.',
            lead='Vuoi chiedere a ChatGPT o Claude quanto materiale puoi consegnare venerdì? Colleghiamo l’assistente al gestionale perché possa controllare le scorte e gli ordini già confermati.',
            image=('src/assets/img/2026/scrivania.jpg', 'Computer e quaderno su una scrivania'),
            cta=('Valutiamo il tuo gestionale', CONTACT[lang]), ghost=('Cos’è MCP?', 'cos-e-mcp.html'),
            sections=[
                ('answer', '<strong>Un server MCP è un programma che collega l’assistente AI al software che usi in azienda.</strong> MCP è la sigla di Model Context Protocol, l’insieme di regole che permette ai due programmi di capirsi. Tu fai la domanda in italiano. Noi impostiamo il collegamento perché l’assistente riceva solo i dati che puoi vedere.',
                 [('Tu ci racconti', 'Quale programma usi, chi farà la domanda e quale risposta si aspetta.'),
                  ('Noi verifichiamo', 'La versione del gestionale, le funzioni che mette a disposizione e i permessi necessari.'),
                  ('Insieme proviamo', 'Confrontiamo la risposta con i dati del gestionale e controlliamo che un utente senza permessi non possa ottenerla.')],
                 'Per le imprese di tutta Italia · PugliAI, Latiano (BR) e Bergamo'),
                stock_example(lang),
                ('text', 'La scelta', 'Quando serve un server MCP su misura?', [
                     'Per sapere se un ordine è partito, potrebbe bastare un <a href="plugin-ai.html#scelta">connettore già disponibile</a>. È un’app che permette all’assistente di consultare il tuo programma.',
                     'Se l’app mostra solo gli 80 pezzi in magazzino, rischi di promettere merce già venduta. <strong>Serve un collegamento su misura</strong> se manca un modo per contare anche le prenotazioni o per rispettare i permessi di chi chiede.',
                     'Hai già un server MCP? Con l’<a href="hosting-mcp.html#prezzi">hosting gestito</a> ci occupiamo di tenerlo in funzione e aggiornarlo.']),
                ('text', 'Il preventivo', 'Cosa serve per stimare tempi e costi?', [
                     'Indicaci <strong>nome e versione del gestionale</strong>, chi userà l’assistente e una domanda tipica. Usa dati inventati, senza inviare password o documenti aziendali.',
                     'Una prova per leggere le scorte richiede meno lavoro di un progetto che collega più programmi o permette di modificare gli ordini. I tempi dipendono anche da quando il fornitore ci dà accesso a un ambiente di prova.',
                     '<strong>Lo sviluppo è su preventivo.</strong> Dopo le verifiche ti indichiamo tempi e costi. Se vuoi affidarci anche la gestione del server, i <a href="hosting-mcp.html#prezzi">piani di hosting partono da 290 € al mese, IVA esclusa</a>.']),
                ('steps', 'Il primo progetto', 'Dalla tua domanda alla prima prova', None, [
                     ('Verifichiamo gli accessi', 'Chiediamo al fornitore come leggere le scorte e le prenotazioni, se la tua licenza lo consente e come fare una prova con un accesso limitato.'),
                     ('Ti mostriamo il collegamento', 'Partiamo da una sola domanda. Il collegamento legge le quantità. Insieme controlliamo che nasconda i costi e che lasci gli ordini invariati.'),
                     ('Decidi se attivarlo', 'Confronti le risposte con il gestionale. Ti mostriamo come togliere l’accesso. Per aggiungere modifiche agli ordini, decidiamo prima chi può approvarle.')]),
                ('table', 'Il tuo gestionale', 'Quale domanda vorresti fare?',
                 'Sono esempi da verificare con il tuo fornitore. Controlliamo la versione, la licenza, le funzioni attive e i dati che il programma permette di leggere.',
                 ['Programma', 'Domanda di esempio'], [
                     ('TeamSystem Contabilità in Cloud', 'È arrivata tutta la merce ordinata al fornitore?'),
                     ('Zucchetti Ad Hoc Revolution Web', 'Il preventivo accettato è già diventato un ordine?'),
                     ('SAP S/4HANA Cloud', 'A che punto è la consegna dell’ordine 482?')], 'gestionali'),
                business_software_guides(lang),
                ('faq', [
                     ('Posso collegare ChatGPT a TeamSystem, Zucchetti o SAP?', 'Dipende dal prodotto, dalla versione e dalla licenza. Verifichiamo con chi gestisce il software se la funzione richiesta è disponibile, poi controlliamo il piano dell’assistente e le regole dell’azienda.'),
                     ('Quanto costa sviluppare un server MCP?', 'Prepariamo un preventivo in base ai programmi da collegare, alle operazioni e ai profili di accesso. Il canone di hosting parte da €290 al mese, IVA esclusa. È il prezzo della gestione del server. Lo sviluppo su misura si valuta a parte.'),
                     ('Posso chiedere una referenza?', 'Sì. Scrivi a sales@pugliai.com e descrivi il tuo caso. Se abbiamo una referenza pertinente e il cliente ha dato il consenso, la condividiamo in privato. La prova di magazzino usa dati inventati.'),
                     ('Dovrò cambiare gestionale?', 'Partiamo dal programma che usi. Se il fornitore non consente un accesso adatto, ti spieghiamo il limite prima di avviare lo sviluppo.'),
                     ('Lo stesso server funziona con ChatGPT e Claude?', 'Entrambi supportano MCP. Prima di usare lo stesso server verifichiamo per ciascun assistente le modalità di collegamento, il piano, le autorizzazioni e le singole funzioni.')]),
                enquiry(lang)]), 'Sviluppo di server MCP e integrazioni con gestionali e CRM')
    return render(lang, 'development', 'MCP server development', dict(
        title='Custom MCP server development for companies in Italy | PugliAI',
        description='Connect ChatGPT or Claude to your ERP, CRM and documents. PugliAI builds custom MCP servers for Italian businesses and tests permissions with your team.',
        eyebrow='Integrations for Italian SMEs', h1='Custom MCP server development.',
        lead='Want to ask ChatGPT or Claude how many units you can deliver on Friday? We connect the assistant to your inventory system so it can check stock and confirmed orders.',
        image=('src/assets/img/2026/scrivania.jpg', 'Computer and notebook on a desk'),
        cta=('Discuss your software', CONTACT[lang]), ghost=('What is MCP?', 'what-is-mcp.html'),
        sections=[
            ('answer', '<strong>An MCP server is a program that connects an AI assistant to your business software.</strong> MCP stands for Model Context Protocol. It gives the two programs a common set of rules. You ask a question in plain language. We set up the connection so the assistant receives only the data you have permission to see.',
             [('You tell us', 'Which software you use, who will ask the question and what they expect back.'),
              ('We check', 'Your software version, the functions it offers and the permissions needed.'),
              ('Together we test', 'We compare answers against the source and verify that users without permission cannot see them.')],
             'Serving companies across Italy · PugliAI, Latiano (BR) and Bergamo'),
            stock_example(lang),
            ('text', 'Your options', 'When do you need a custom MCP server?', [
                 'To check if an order has shipped, an <a href="ai-plugins.html#options">existing connector</a> may be enough. This is an app that lets the assistant look up information in your software.',
                 'If the app only shows the 80 units in stock, you could promise items already sold. <strong>A custom connection makes sense</strong> if there is no way to include reservations or respect each person’s access rights.',
                 'Already have an MCP server? Our <a href="mcp-hosting.html#pricing">managed hosting</a> service keeps it running and up to date.']),
            ('text', 'Your quote', 'What do we need to estimate time and cost?', [
                 'Tell us the <strong>name and version of your software</strong>, who will use it and one question they need answered. Use sample data. Keep passwords and company documents private.',
                 'A stock lookup takes less work than connecting several systems or allowing staff to change orders. Timing also depends on when your supplier can provide access to a test environment.',
                 '<strong>We quote for development separately.</strong> After the checks, we give you a timeline and a price. If you also want us to manage your server, <a href="mcp-hosting.html#pricing">hosting plans start at €290 a month excluding VAT</a>.']),
            ('steps', 'Your first project', 'From your question to a working example', None, [
                 ('Check access', 'We ask your supplier how to read stock and reservations, whether your licence covers this and how to test it with limited access.'),
                 ('Try the connection', 'We start with one question. The connection reads quantities. Together we check that it hides costs and leaves orders unchanged.'),
                 ('Decide whether to go live', 'Compare answers with your software. We show you how to revoke access. Before enabling changes to orders, we agree who can approve them.')]),
            ('table', 'Your software', 'What would you like to ask?',
             'We check these examples with your supplier. What’s possible depends on the version, licence, features enabled and data your software allows us to read.',
             ['Software', 'Sample question'], [
                 ('TeamSystem Contabilità in Cloud', 'Has everything we ordered from our supplier arrived?'),
                 ('Zucchetti Ad Hoc Revolution Web', 'Has the accepted quote been turned into an order yet?'),
                 ('SAP S/4HANA Cloud', 'What is the delivery status of order 482?')], 'software'),
            business_software_guides(lang),
            ('faq', [
                 ('Can I connect ChatGPT to TeamSystem, Zucchetti or SAP?', 'It depends on the product, version and licence. We check the required function with your software administrator, then review the assistant plan and company policies.'),
                 ('How much does MCP development cost?', 'We quote based on systems, operations and access roles. Hosting starts at €290 per month excluding VAT for server management. Custom development is assessed separately.'),
                 ('Can I ask for a reference?', 'Yes. Tell us about your project at sales@pugliai.com. If we have a relevant reference and the client has agreed, we share it privately. The warehouse simulation uses sample data.'),
                 ('Do we need to replace our ERP?', 'We start with the software you have. If the vendor does not offer suitable access, we explain the limitation before development begins.'),
                 ('Can ChatGPT and Claude use the same server?', 'Both support MCP. Before sharing a server we check connection methods, plans, permissions and individual functions for each assistant.')]),
            enquiry(lang)]), 'Custom MCP servers and ERP and CRM integrations')



def plugins(lang):
    if lang == 'it':
        return render(lang, 'plugins', 'Plugin AI e connettori', dict(
            title='Plugin AI e connettori per ChatGPT e Claude | PugliAI',
            description='Confronta plugin e connettori AI per ChatGPT e Claude. Prova quattro esempi con CRM, documenti e gestionale per capire quando serve un server MCP su misura.',
            eyebrow='ChatGPT e Claude in azienda', h1='Connettori AI per il tuo gestionale',
            lead='Vuoi trovare un listino o controllare le scorte dalla chat? Quattro esempi ti aiutano a capire quando basta un’app pronta e quando serve un collegamento su misura.',
            image=('src/assets/img/2026/incontro.jpg', 'Colleghi al lavoro durante una riunione'),
            cta=('Confronta le opzioni', '#scelta'), ghost=('Chiedi una valutazione gratuita', CONTACT[lang]),
            sections=[
                ('answer', '<strong>Un plugin AI aggiunge una funzione all’assistente.</strong> Se vuoi usare i dati della tua azienda, cerca anche le voci «app» e «connettori». I nomi cambiano a seconda del programma.',
                 [('In ChatGPT', 'Puoi trovare app pronte o collegamenti personalizzati che la tua azienda ha abilitato.'),
                  ('In Claude', 'Un connettore permette all’assistente di consultare un altro programma o di eseguire un’operazione autorizzata.'),
                  ('Dove entra MCP', 'MCP è uno standard che l’app o il connettore può usare per comunicare con il software aziendale. Il server MCP è il programma che riceve le richieste.')],
                 'Vuoi <a href="collegare-chatgpt-al-gestionale.html">collegare ChatGPT al gestionale</a>? Parti da una domanda che fai spesso in ufficio. '
                 'Consulta le guide ufficiali di <a href="https://help.openai.com/it-it/articles/12584461-connecting-custom-mcp-servers-in-chatgpt">ChatGPT</a> e <a href="https://support.claude.com/it/articles/11175166-iniziare-con-i-connettori-personalizzati-utilizzando-mcp-remoto">Claude</a> per piani e autorizzazioni.'),
                connector_comparison(lang),
                ('steps', 'Un esempio commerciale', 'Prima di inviare un sollecito', None, [
                     ('Trova i preventivi', 'L’assistente cerca nel CRM, il programma che raccoglie clienti e trattative. Restituisce i riferimenti dei preventivi aperti in scadenza questa settimana.'),
                     ('Verifica la disponibilità', 'Se hai collegato anche il magazzino, puoi chiedere quali articoli sono ancora disponibili e controllare le quantità.'),
                     ('Prepara una bozza', 'L’assistente può scrivere il testo in chat. Per inviare il messaggio serve un’azione distinta. Puoi lasciare l’invio al commerciale.')]),
                ('links', 'Servizi PugliAI', 'Il prossimo passo', [
                     ('Capire MCP', 'Scopri con un esempio quali richieste possono essere accettate o rifiutate.', 'cos-e-mcp.html'),
                     ('Creare un connettore', 'Valutiamo la compatibilità del software e sviluppiamo le operazioni che mancano.', 'sviluppo-mcp.html'),
                     ('Gestire il server MCP', 'Confronta i piani per installazione, monitoraggio e aggiornamenti.', 'hosting-mcp.html')]),
                ('faq', [
                     ('Posso installare un plugin AI da solo?', 'Dipende dal piano e dalle regole aziendali. Controlla chi fornisce l’app e quali dati richiede. Per un collegamento personalizzato può servire l’amministratore.'),
                     ('Un plugin AI usa sempre MCP?', 'Un plugin può aggiungere istruzioni o altre funzioni senza collegarsi a programmi esterni. MCP è uno dei modi per creare un collegamento quando serve.'),
                     ('Devo pubblicare il connettore in un catalogo?', 'Per un uso interno possiamo valutare un collegamento riservato alla tua azienda. La disponibilità dipende dalla piattaforma e dalle autorizzazioni del tuo account.'),
                     ('Quali dati arrivano al fornitore dell’AI?', 'Con un assistente in cloud, il fornitore può ricevere la richiesta e i risultati restituiti dal gestionale. Prima della prova definiamo quali informazioni servono ed escludiamo i campi superflui.')]),
                enquiry(lang)]), 'Integrazione di app e connettori AI per ChatGPT e Claude')
    return render(lang, 'plugins', 'AI plugins and connectors', dict(
        title='AI plugins and connectors for ChatGPT and Claude | PugliAI',
        description='Compare AI plugins and connectors for ChatGPT and Claude. Try four tasks with your CRM, files and ERP to see when a custom MCP server makes sense.',
        eyebrow='ChatGPT and Claude at work', h1='AI connectors for your business software',
        lead='Want to find a price list or check stock from chat? Choose a task to see how to test an existing app and when to consider a custom connection.',
        image=('src/assets/img/2026/incontro.jpg', 'Colleagues working together in a meeting'),
        cta=('Compare options', '#options'), ghost=('Request a free assessment', CONTACT[lang]),
        sections=[
            ('answer', '<strong>An AI plugin adds a capability to your assistant.</strong> To use your company data, look for apps and connectors too. Different products use different terms.',
             [('In ChatGPT', 'You may find existing apps or custom connections your organisation has enabled.'),
              ('In Claude', 'A connector allows the assistant to query another program or perform an authorised action.'),
              ('Where MCP fits', 'MCP is a standard that an app or connector can use to communicate with company software. The MCP server is the program that receives requests.')],
             'Want to <a href="connect-chatgpt-to-business-software.html">connect ChatGPT to your business software</a>? Start with a question you often ask at work. '
             'See the official <a href="https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt">ChatGPT</a> and <a href="https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp">Claude</a> guides for plans and permissions.'),
            connector_comparison(lang),
            ('steps', 'A sales example', 'Before sending a reminder', None, [
                 ('Find the quotes', 'The assistant checks the CRM, the system that holds customer and sales records. It returns the references for open quotes expiring this week.'),
                 ('Check availability', 'With a warehouse connection you can also ask which items are still available and verify quantities.'),
                 ('Draft the message', 'The assistant can write the text in chat. Sending it requires a separate action. You can leave that to the sales rep.')]),
            ('links', 'PugliAI services', 'Next steps', [
                 ('Understand MCP', 'Try an example of how requests can be approved or denied.', 'what-is-mcp.html'),
                 ('Build a connector', 'We assess your software and build the missing operations.', 'mcp-development.html'),
                 ('Manage an MCP server', 'Compare plans for installation, monitoring and updates.', 'mcp-hosting.html')]),
            ('faq', [
                 ('Can I install an AI plugin myself?', 'That depends on your plan and company policies. Check who supplies the app and what data it requests. A custom connection may require an administrator.'),
                 ('Does every AI plugin use MCP?', 'A plugin can add instructions or other features without connecting to external software. MCP is one way to make a connection when needed.'),
                 ('Do I have to list the connector publicly?', 'For internal use we can assess a connection restricted to your organisation. Availability depends on your platform and account permissions.'),
                 ('What does the AI provider see?', 'With a cloud assistant, the provider may receive the request and the results from your software. Before testing we define what information is needed and exclude unnecessary fields.')]),
            enquiry(lang)]), 'AI app and connector integration for ChatGPT and Claude')


def build_all():
    for build in (guide, development, plugins):
        for lang in ('it', 'en'):
            yield build(lang)
