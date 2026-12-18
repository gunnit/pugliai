"""MCP services and introductory guide, including their English mirrors."""
from .html import faq, section, section_head
from .site import ld_service, modified_date_text
from .templates import detail_page


ROUTES = {
    'guide': ('cos-e-mcp.html', 'en/what-is-mcp.html'),
    'development': ('sviluppo-mcp.html', 'en/mcp-development.html'),
    'plugins': ('plugin-ai.html', 'en/ai-plugins.html'),
}
CONTACT = {'it': 'contatti.html?interesse=mcp#richiesta', 'en': 'contact.html?interesse=mcp#richiesta'}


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
    return ('html', section(section_head(*heading) + faq(items), container='container--narrow',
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
                ('answer', '<strong>Un server MCP è un programma che collega l’assistente AI al software che usi in azienda.</strong> MCP, o Model Context Protocol, è lo standard con cui si scambiano le richieste. PugliAI sviluppa il collegamento quando le funzioni già disponibili non coprono il tuo lavoro.',
                 [('Tu ci racconti', 'Quale programma usi, chi farà la domanda e quale risposta si aspetta.'),
                  ('Noi verifichiamo', 'La versione del gestionale, le funzioni che mette a disposizione e i permessi necessari.'),
                  ('Insieme proviamo', 'Confrontiamo la risposta con i dati del gestionale e controlliamo che un utente senza permessi non possa ottenerla.')],
                 'Per le imprese di tutta Italia · PugliAI, Latiano (BR) e Bergamo'),
                ('steps', 'Un esempio di magazzino', '«Posso promettere 50 pezzi al cliente?»',
                 'In questo esempio il magazzino contiene 80 pezzi. Per rispondere serve sapere quanti sono già impegnati.', [
                     ('Il gestionale riporta 80 pezzi', 'Il collegamento cerca il codice articolo nel deposito richiesto. L’ufficio vendite può consultare le quantità. Il prezzo di acquisto resta escluso.'),
                     ('Ne risultano prenotati 45', 'Usiamo il criterio di disponibilità del tuo gestionale. In questo caso sottraiamo i 45 pezzi riservati ad altri ordini.'),
                     ('Ne puoi offrire 35', '«Per arrivare a 50 mancano 15 pezzi.» Il commerciale controlla la data del prossimo arrivo prima di promettere la consegna. La chat non conferma l’ordine.')]),
                ('features', 'Il progetto', 'Che cosa sviluppiamo per te', None, [
                     ('plug', 'Il collegamento', 'Usiamo le funzioni che il fornitore rende disponibili per lo scambio dei dati, chiamate API. Se mancano, verifichiamo insieme se esiste un altro accesso autorizzato.'),
                     ('lock', 'Le regole di accesso', 'Definiamo chi può consultare ogni dato. Per operazioni come creare una bozza di preventivo, concordiamo una regola a parte e chi può approvarla.'),
                     ('check', 'Le prove di utilizzo', 'Proviamo anche codici sconosciuti, dati mancanti e richieste fuori dai permessi. Ti mostriamo come controllare la risposta e come revocare l’accesso.')], 3),
                ('links', 'Le alternative', 'Hai già un collegamento?', [
                     ('Cerco un plugin pronto', 'Controlla se un’app o un connettore disponibile copre il lavoro che devi fare.', 'plugin-ai.html'),
                     ('Ho già un server MCP', 'Scopri cosa comprende la gestione del server e confronta i canoni di hosting.', 'hosting-mcp.html'),
                     ('Voglio capire come funziona', 'Prova a consultare un ordine, chiedere i costi e cambiare la data di ritiro.', 'cos-e-mcp.html#esempio')]),
                ('faq', [
                     ('Posso collegare ChatGPT a TeamSystem, Zucchetti o SAP?', 'Dipende dal prodotto, dalla versione e dalla licenza. Verifichiamo con chi gestisce il software se la funzione richiesta è disponibile, poi controlliamo il piano dell’assistente e le regole dell’azienda.'),
                     ('Quanto costa sviluppare un server MCP?', 'Prepariamo un preventivo in base ai programmi da collegare, alle operazioni e ai profili di accesso. Il canone di hosting parte da €290 al mese, IVA esclusa. È il prezzo della gestione del server. Lo sviluppo su misura si valuta a parte.'),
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
            ('answer', '<strong>An MCP server is a program that connects an AI assistant to your business software.</strong> MCP, or Model Context Protocol, is the standard they use to exchange requests. PugliAI builds the connection when existing features fall short.',
             [('You tell us', 'Which software you use, who will ask the question and what they expect back.'),
              ('We check', 'Your software version, the functions it offers and the permissions needed.'),
              ('Together we test', 'We compare answers against the source and verify that users without permission cannot see them.')],
             'Serving companies across Italy · PugliAI, Latiano (BR) and Bergamo'),
            ('steps', 'An inventory example', '“Can I promise the customer 50 units?”',
             'In this example the warehouse holds 80 units. To answer, you also need to know how many are already reserved.', [
                 ('The system lists 80 units', 'The connection looks up the product code at the selected warehouse. Sales can see quantities. Purchase prices remain hidden.'),
                 ('45 are reserved', 'We follow your inventory system’s availability rules. Here we deduct 45 units reserved for other orders.'),
                 ('You can offer 35', '“You are 15 units short.” Sales checks the next delivery before making a promise. The assistant does not confirm the order.')]),
            ('features', 'The project', 'What we build for you', None, [
                 ('plug', 'The connection', 'We use the interfaces your software vendor provides for exchanging data, known as APIs. Where unavailable, we check for other authorised access.'),
                 ('lock', 'Access rules', 'We define who can view each field. For actions such as drafting a quote, we agree on a separate rule and who can approve it.'),
                 ('check', 'Practical tests', 'We also test unknown codes, missing data and requests outside the user’s permissions. We show you how to verify answers and revoke access.')], 3),
            ('links', 'Options', 'Already have a connection?', [
                 ('Find an existing plugin', 'Check whether an available app or connector already covers your task.', 'ai-plugins.html'),
                 ('Host an existing MCP server', 'See what server management includes and compare monthly hosting prices.', 'mcp-hosting.html'),
                 ('See how it works', 'Try looking up an order, asking about costs and changing a pickup date.', 'what-is-mcp.html#example')]),
            ('faq', [
                 ('Can I connect ChatGPT to TeamSystem, Zucchetti or SAP?', 'It depends on the product, version and licence. We check the required function with your software administrator, then review the assistant plan and company policies.'),
                 ('How much does MCP development cost?', 'We quote based on systems, operations and access roles. Hosting starts at €290 per month excluding VAT for server management. Custom development is assessed separately.'),
                 ('Do we need to replace our ERP?', 'We start with the software you have. If the vendor does not offer suitable access, we explain the limitation before development begins.'),
                 ('Can ChatGPT and Claude use the same server?', 'Both support MCP. Before sharing a server we check connection methods, plans, permissions and individual functions for each assistant.')]),
            enquiry(lang)]), 'Custom MCP servers and ERP and CRM integrations')



def plugins(lang):
    if lang == 'it':
        return render(lang, 'plugins', 'Plugin AI e connettori', dict(
            title='Plugin AI e connettori per ChatGPT e Claude | PugliAI',
            description='Come collegare ChatGPT o Claude al gestionale e al CRM. Scopri quando basta un’app pronta e quando serve un connettore MCP su misura per la tua azienda.',
            eyebrow='ChatGPT e Claude in azienda', h1='Un plugin AI per il tuo gestionale?',
            lead='«Quali preventivi scadono questa settimana?» Per rispondere, l’assistente deve poter consultare il programma che usi per le vendite. Verifichiamo se esiste già un’app adatta o se serve un collegamento su misura.',
            image=('src/assets/img/2026/incontro.jpg', 'Colleghi al lavoro durante una riunione'),
            cta=('Verifica il tuo software con noi', CONTACT[lang]), ghost=('Confronta le opzioni', '#scelta'),
            sections=[
                ('answer', '<strong>Un plugin AI aggiunge una funzione all’assistente.</strong> Se vuoi usare i dati della tua azienda, cerca anche le voci «app» e «connettori». I nomi cambiano a seconda del programma.',
                 [('In ChatGPT', 'Puoi trovare app pronte o collegamenti personalizzati che la tua azienda ha abilitato.'),
                  ('In Claude', 'Un connettore permette all’assistente di consultare un altro programma o di eseguire un’operazione autorizzata.'),
                  ('Dove entra MCP', 'MCP è uno standard che l’app o il connettore può usare per comunicare con il software aziendale. Il server MCP è il programma che riceve le richieste.')],
                 'Consulta le guide ufficiali di <a href="https://help.openai.com/it-it/articles/12584461-connecting-custom-mcp-servers-in-chatgpt">ChatGPT</a> e <a href="https://support.claude.com/it/articles/11175166-iniziare-con-i-connettori-personalizzati-utilizzando-mcp-remoto">Claude</a> per piani e autorizzazioni.'),
                ('table', 'Come scegliere', 'App pronta o connettore su misura?',
                 'Prima di investire nello sviluppo, prova una richiesta tipica con dati di esempio.',
                 ['Cosa vuoi fare', 'Cosa verificare'], [
                     ('Cercare un listino in una cartella condivisa', 'Prova l’app dell’archivio. Controlla che trovi la versione aggiornata e rispetti i permessi di ogni collega.'),
                     ('Elencare i preventivi in scadenza del tuo reparto', 'Verifica se il connettore del CRM può leggere la data di scadenza e limitare i risultati al tuo reparto.'),
                     ('Confrontare i preventivi con le scorte di due depositi', 'Se i sistemi sono separati e mancano le funzioni necessarie, valuta un server MCP su misura che li consulti entrambi.')], 'scelta'),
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
        description='Connect ChatGPT or Claude to your ERP or CRM. Learn when an existing app will do and when your team needs a custom MCP connector.',
        eyebrow='ChatGPT and Claude at work', h1='An AI plugin for your business software?',
        lead='“Which quotes expire this week?” To answer, your assistant needs to check your sales system. We assess whether an existing app fits or a custom connection is needed.',
        image=('src/assets/img/2026/incontro.jpg', 'Colleagues working together in a meeting'),
        cta=('Check software compatibility', CONTACT[lang]), ghost=('Compare options', '#options'),
        sections=[
            ('answer', '<strong>An AI plugin adds a capability to your assistant.</strong> To use your company data, look for apps and connectors too. Different products use different terms.',
             [('In ChatGPT', 'You may find existing apps or custom connections your organisation has enabled.'),
              ('In Claude', 'A connector allows the assistant to query another program or perform an authorised action.'),
              ('Where MCP fits', 'MCP is a standard that an app or connector can use to communicate with company software. The MCP server is the program that receives requests.')],
             'See the official <a href="https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt">ChatGPT</a> and <a href="https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp">Claude</a> guides for plans and permissions.'),
            ('table', 'Choosing a connection', 'An existing app or a custom connector?',
             'Try a typical request with sample data before investing in development.',
             ['Your task', 'What to check'], [
                 ('Find a price list in a shared folder', 'Try the document storage app. Check that it finds the latest version and respects each colleague’s permissions.'),
                 ('List quotes about to expire for your department', 'See if the CRM connector can read expiry dates and limit results to your department.'),
                 ('Match quotes to inventory at two warehouses', 'If these are separate systems and key functions are missing, consider a custom MCP server that queries both.')], 'options'),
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
