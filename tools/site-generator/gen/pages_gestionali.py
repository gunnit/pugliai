"""Bilingual, read-only business software examples for small companies."""
from urllib.parse import quote, urlencode

from .html import answer_block, btn, esc, faq, section, section_head
from .offer_links import enquiry_url
from .site import modified_date_text
from .templates import detail_page


ROUTES = {
    'stock': ('collegare-chatgpt-al-gestionale.html', 'en/connect-chatgpt-to-business-software.html'),
    'invoice': ('collegare-chatgpt-a-teamsystem.html', 'en/connect-chatgpt-to-teamsystem.html'),
    'quote': ('collegare-chatgpt-a-zucchetti.html', 'en/connect-chatgpt-to-zucchetti.html'),
}

APPS = 'https://help.openai.com/{}/articles/11487775-connected-apps-in-chatgpt'
CUSTOM = 'https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt'
INTEGRATIONS = 'https://www.fattureincloud.it/software-fatturazione/integrazioni/'
DUE_DATES = 'https://www.fattureincloud.it/software-fatturazione/scadenziario/'
MODULES = ('https://www.zucchetti.it/it/cms/soluzioni/software-gestionali/tecnologia/'
           'gestionali-in-cloud/ad-hoc-revolution-web/software-gestionale-cloud-funzionalita.html')


def example(lang, path, guide):
    """Show the expected answer even if the visitor never expands the cross-checks."""
    it = lang == 'it'
    date = modified_date_text(path, lang)
    note = f'Guida di PugliAI · {date}' if it else f'PugliAI guide · {date}'
    area = section_head('Esempio con dati inventati' if it else 'Example with fictional data',
                        guide['question'])
    area += answer_block(f'<strong>{esc(guide["result"])}</strong>', guide['facts'], note)
    area += faq(guide['checks'])
    return ('html', section(area, container='container--narrow', id_='esempio' if it else 'example'))


def supplier_message(lang, guide):
    """No recipient, form or network request. The visible text works without a mail client."""
    it = lang == 'it'
    subject = ('Verifica del collegamento · ' if it else 'Connection enquiry · ') + guide['label']
    draft = 'mailto:?' + urlencode({'subject': subject, 'body': guide['message']}, quote_via=quote)
    area = section_head('Messaggio da copiare' if it else 'Message to copy',
                        'Cosa chiedere al fornitore' if it else 'What to ask your software provider',
                        'Puoi copiare il testo o aprire una bozza e aggiungere il destinatario.'
                        if it else 'Copy the text or open a draft and add the recipient.')
    area += f'<p class="lead">{esc(guide["message"])}</p>'
    area += '<div class="cluster mt-6">' + btn('Apri la bozza email' if it else 'Open email draft', draft) + '</div>'
    return ('html', section(area, container='container--narrow', id_='messaggio' if it else 'message'))


def related(lang, key):
    if lang == 'it':
        labels = {
            'stock': ('ChatGPT e il gestionale', 'Quanti pezzi posso promettere oggi a un cliente?'),
            'invoice': ('ChatGPT e TeamSystem', 'Quanto resta da incassare su una fattura pagata in parte?'),
            'quote': ('ChatGPT e Zucchetti', 'Il preventivo accettato è già diventato un ordine?'),
        }
        service = ('Server MCP su misura', 'Come PugliAI realizza e verifica il collegamento con il tuo software.', 'sviluppo-mcp.html')
        title = ('Altri casi', 'Dal programma alla domanda')
    else:
        labels = {
            'stock': ('ChatGPT and your business software', 'How many units can I promise a customer today?'),
            'invoice': ('ChatGPT and TeamSystem', 'How much is still due on a partially paid invoice?'),
            'quote': ('ChatGPT and Zucchetti', 'Did the accepted quote turn into a sales order?'),
        }
        service = ('Custom MCP servers', 'How PugliAI builds and tests a connection to your software.', 'mcp-development.html')
        title = ('More examples', 'Other questions to try')
    cards = [(*pair, ROUTES[k][0 if lang == 'it' else 1].split('/')[-1])
             for k, pair in labels.items() if k != key]
    return ('links', *title, cards + [service])


def render(lang, key, guide):
    it = lang == 'it'
    path, alt = ROUTES[key] if it else reversed(ROUTES[key])
    root = '' if it else 'en/'
    parent = ('Risorse', 'risorse.html') if it else ('Resources', 'resources.html')
    contact = enquiry_url(lang, 'mcp', request='assessment')
    if it:
        checks = ('text', 'In ChatGPT', 'Dove si attiva il collegamento?', [
            guide['source'],
            f'Apri <strong>Impostazioni → Plugin</strong> in ChatGPT e cerca il nome del programma. Se trovi un’app approvata dalla tua azienda, selezionala. Se richiesto, scegli <strong>Installa plugin</strong> e poi <strong>Connetti</strong>. Accedi con il tuo account di lavoro e controlla i permessi prima di accettare. Puoi seguire la <a href="{APPS.format("it-it")}">guida di OpenAI</a>.',
            f'<strong>Se manca la funzione</strong>, chiedi al fornitore se il gestionale può condividere i dati che ti servono. In quel caso PugliAI può valutare un <a href="cos-e-mcp.html">server MCP</a>, un programma che fa da tramite tra ChatGPT e il gestionale. Chi gestisce ChatGPT in azienda deve verificare <a href="{CUSTOM}">il piano e i permessi necessari</a> prima di attivarlo.',
            '<strong>Fai una prova.</strong> In una nuova chat richiama l’app, ripeti la domanda dell’esempio con i tuoi dati di prova e confronta la risposta con la schermata del gestionale.'])
        action = ('cta', 'Possiamo verificare il tuo caso?', guide['offer'] + ' Bastano dati inventati. Evita password e documenti reali.',
                  'Chiedi una valutazione gratuita', contact, 'Scrivi a PugliAI', 'mailto:sales@pugliai.com')
    else:
        checks = ('text', 'In ChatGPT', 'Where do I connect the app?', [
            guide['source'],
            f'Open <strong>Settings → Plugins</strong> in ChatGPT and search for the software by name. Select a company-approved app if one is available. If prompted, choose <strong>Install plugin</strong> and then <strong>Connect</strong>. Sign in with your work account and review permissions before approving. See <a href="{APPS.format("en")}">OpenAI’s connection instructions</a>.',
            f'<strong>If the feature is missing</strong>, ask the provider whether your software can share the required data. If so, PugliAI can assess a custom <a href="what-is-mcp.html">MCP server</a>, a program that lets ChatGPT talk to your business software. Ask your administrator to check <a href="{CUSTOM}">OpenAI’s plan and permission requirements</a> before enabling it.',
            '<strong>Run a test.</strong> Use the app in a new chat. Try the example question with your test data and compare the answer with the original record on screen.'])
        action = ('cta', 'Can we check your setup?', guide['offer'] + ' A fictional example is enough. Leave out passwords and real documents.',
                  'Request a free assessment', contact, 'Email PugliAI', 'mailto:sales@pugliai.com')
    return detail_page(lang, dict(
        path=path, alt=alt, title=guide['title'] + ' | PugliAI', description=guide['description'],
        breadcrumb=[('Home', 'index.html'), parent, (guide['label'], '')],
        crumb_urls=[root + 'index.html', root + parent[1], path],
        eyebrow='Guida pratica per le imprese' if it else 'Practical guide for businesses',
        h1=guide['h1'], lead=guide['lead'], image=('src/assets/img/2026/' + guide['photo'], guide['alt']),
        cta=('Vedi l’esempio', '#esempio') if it else ('See the example', '#example'),
        ghost=('Chiedi una valutazione', contact) if it else ('Request an assessment', contact),
        sections=[
            example(lang, path, guide),
            ('steps', 'Prima di iniziare' if it else 'Before you start', guide['heading'], None, guide['steps']),
            checks, supplier_message(lang, guide), ('faq', guide['faq']), related(lang, key), action]))


def stock(lang):
    if lang == 'it':
        return dict(
            label='ChatGPT e il gestionale', title='Come collegare ChatGPT al gestionale aziendale',
            h1='Come collegare ChatGPT al gestionale aziendale',
            description='Vuoi chiedere a ChatGPT quanti pezzi puoi vendere? Verifica le app disponibili, i permessi e le scorte con un esempio e un messaggio per il fornitore.',
            photo='officina.jpg', alt='Officina in un’azienda manifatturiera',
            lead='Il cliente è al telefono e vuole 12 pezzi per oggi. Quanti ne restano dopo le prenotazioni? Ecco come verificare se ChatGPT può consultare il tuo programma di magazzino.',
            question='«Posso promettere 12 pezzi del codice A12 dal magazzino di Bari?»',
            result='«A Bari puoi offrirne 9. Per arrivare a 12 ne mancano 3.»',
            facts=[('In magazzino', 'Ci sono 20 pezzi del codice A12 a Bari.'),
                   ('Già prenotati', '11 sono impegnati per altri clienti.'),
                   ('Disponibili', '20 meno 11 fa 9. In questo esempio non ci sono altri vincoli.')],
            checks=[
                ('Come controllo che il calcolo sia giusto?', 'Apri la scheda A12 a Bari e confronta la disponibilità allo stesso orario. Se il programma mostra già 9 pezzi disponibili, sottrarre di nuovo gli 11 prenotati sarebbe un errore.'),
                ('E se mancano le prenotazioni?', 'La risposta corretta è «Vedo 20 pezzi in magazzino, ma non so quanti sono liberi». Prima di confermare la consegna chiedi al magazziniere.')],
            heading='Quando conviene collegare i due programmi?',
            steps=[
                ('Scegli una domanda', 'Se controlli le scorte una volta al mese, può bastare il riepilogo del gestionale. Se le vendite chiamano il magazzino dieci volte al giorno, prova con una domanda ricorrente.'),
                ('Cerca una funzione pronta', 'Annota nome e versione del programma. Chiedi al fornitore se ha già una funzione per ChatGPT che distingue i pezzi presenti da quelli liberi per sede.'),
                ('Prova in sola lettura', 'Chiedi una prova con dati inventati. Chi vende deve poter leggere la disponibilità senza modificare le scorte. Verifica che chi non ha accesso a Bari non riceva i suoi dati.')],
            source='Un <a href="plugin-ai.html">plugin</a> aggiunge una funzione a ChatGPT. Se ne trovi uno per il tuo gestionale, chiedi prima se consulta le quantità aggiornate o una copia salvata ieri.',
            message='Buongiorno, vorrei chiedere a ChatGPT quanti pezzi posso vendere in ogni sede. La nostra versione del gestionale permette di consultare le quantità disponibili al netto delle prenotazioni? Possiamo fare una prova in sola lettura, limitata a una sede? Quali costi sono previsti?',
            faq=[
                ('Devo cambiare gestionale?', 'Dipende da quali informazioni il programma permette di consultare. Se non offre un collegamento, valuta prima un riepilogo interno o un file di prova con dati inventati.'),
                ('Posso partire da Excel?', 'Sì, per provare la domanda basta un foglio con codici e quantità di fantasia. Il risultato vale per il contenuto del file. Una vendita successiva non aggiorna quella copia.'),
                ('Quanto costa collegare ChatGPT?', '<p>Chiedi di distinguere il prezzo dell’app, gli eventuali costi del gestionale e il lavoro di configurazione. Se serve uno sviluppo su misura, fatti indicare anche chi tiene attivo il collegamento e quanto costa al mese. Trovi alcuni esempi nei <a href="hosting-mcp.html#prezzi">piani di hosting MCP</a>.</p>')],
            offer='Indicaci il gestionale che usi e la domanda che il tuo team ripete ogni giorno.')
    return dict(
        label='ChatGPT and your software', title='How to connect ChatGPT to your business software',
        h1='How to connect ChatGPT to your business software',
        description='Can ChatGPT tell you how many units are available to sell? Check the app, permissions and stock figures with an example and a message for your supplier.',
        photo='officina.jpg', alt='Workshop at a manufacturing company',
        lead='A customer on the phone wants 12 units today. You need to know how many are left after reservations. Here’s how to check if ChatGPT can look that up in your inventory system.',
        question='“Can I promise 12 units of A12 from the Bari warehouse?”',
        result='“You can offer 9 units from Bari. You’re 3 short of the 12 requested.”',
        facts=[('In stock', 'There are 20 units of A12 in Bari.'),
               ('Reserved', 'Other customers have already booked 11 units.'),
               ('Available', '20 minus 11 leaves 9. This example assumes no other restrictions.')],
        checks=[
            ('How do I check the calculation?', 'Open A12 in the Bari inventory at the same time and check the available quantity. If the software already shows 9 available, subtracting the 11 reserved units again would be a mistake.'),
            ('What if the reservation data is missing?', 'The answer should be “I can see 20 units in stock, but I don’t know how many are free.” Check with the warehouse before confirming delivery.')],
        heading='When is a connection worthwhile?',
        steps=[
            ('Choose one question', 'A monthly check may only need a stock report. If sales calls the warehouse ten times a day, try the question they ask most often.'),
            ('Look for an existing feature', 'Write down the software name and version. Ask the supplier if a ChatGPT integration can tell stock on hand from stock available to sell at each site.'),
            ('Run a read-only test', 'Use fictional data. Sales staff should be able to look up availability without changing stock. Check that someone without access to Bari cannot see its figures.')],
        source='A <a href="ai-plugins.html">plugin</a> adds a feature to ChatGPT. If you find one for your software, ask whether it checks current quantities or a copy saved yesterday.',
        message='Hello, I’d like to ask ChatGPT how many units we can sell at each location. Can our version of the software share available quantities after reservations? Can we run a read-only test limited to one warehouse? What would it cost?',
        faq=[
            ('Do I need to switch software?', 'It depends on what your system can share. If a connection is unavailable, first try a built-in report or a test file with fictional data.'),
            ('Can I start with Excel?', 'Yes. You can try the question using fictional item codes and quantities in a spreadsheet. That copy will not reflect later sales.'),
            ('How much does it cost to connect ChatGPT?', '<p>Ask for separate figures for the app, any fees from your software supplier and setup. If you need a custom connection, check who will maintain it and what the monthly cost will be. See our <a href="mcp-hosting.html#pricing">MCP hosting plans</a> for examples.</p>')],
        offer='Tell us what software you use and which question comes up every day.')


def invoice(lang):
    if lang == 'it':
        return dict(
            label='ChatGPT e TeamSystem', title='Come collegare ChatGPT a TeamSystem',
            h1='Come collegare ChatGPT a TeamSystem',
            description='Usi Fatture in Cloud di TeamSystem? Scopri come verificare gli incassi con ChatGPT, controllare lo scadenzario e chiedere una prova in sola lettura.',
            photo='scrivania.jpg', alt='Computer e quaderno su una scrivania',
            lead='Prima di chiamare un cliente per un pagamento, vuoi sapere quanto resta da incassare. Prendiamo Fatture in Cloud di TeamSystem e vediamo cosa serve per fare questa domanda a ChatGPT.',
            question='«La fattura 24 risulta pagata?»',
            result='«Solo in parte. Restano da incassare 600 € con scadenza il 12 marzo.»',
            facts=[('Totale', 'La fattura 24 è di 1.200 €, divisi in due rate.'),
                   ('Prima rata', 'L’amministrazione ha registrato un incasso di 600 €.'),
                   ('Seconda rata', 'Per i restanti 600 € il programma non mostra ancora un incasso.')],
            checks=[
                ('Dove verifico i 600 €?', 'Apri lo scadenzario di Fatture in Cloud. Controlla la scadenza del 12 marzo e apri la fattura emessa numero 24. Seleziona l’anno e l’azienda corretti. Confronta le singole rate con gli incassi registrati.'),
                ('Posso già sollecitare il cliente?', 'Il cliente potrebbe aver pagato con un bonifico ancora da registrare. Prima di contattarlo verifica la data di scadenza e chiedi all’amministrazione di controllare gli ultimi movimenti.')],
            heading='Quale programma TeamSystem usi?',
            steps=[
                ('Leggi il nome completo', 'Controlla il nome del prodotto nella schermata di accesso o nel contratto. Se usi un altro programma TeamSystem, verifica con l’assistenza dove registra le rate.'),
                ('Verifica cosa legge l’app', 'Chiedi se il collegamento a ChatGPT può leggere le rate e i relativi incassi. Se vede solo il totale della fattura, non può dirti quanto manca.'),
                ('Controlla i permessi', 'In una prova con dati inventati, consenti solo la lettura delle fatture emesse. Chiedi di segnare la seconda rata come pagata. L’operazione deve essere bloccata e la rata deve restare aperta.')],
            source=f'Parti dalle <a href="{INTEGRATIONS}">integrazioni di Fatture in Cloud</a>. Verifica se un’app disponibile copre il tuo caso. Se ti basta controllare le scadenze, potresti già avere la risposta nello <a href="{DUE_DATES}">scadenzario</a>.',
            message='Buongiorno, usiamo Fatture in Cloud. Vorremmo chiedere a ChatGPT quanto resta da incassare su una fattura pagata in parte. Esiste un collegamento che legge le singole rate e gli incassi registrati? Possiamo provarlo senza modificare le fatture o inviare solleciti? Quali costi sono previsti?',
            faq=[
                ('Il collegamento funziona con tutti i prodotti TeamSystem?', 'Ogni prodotto può offrire funzioni diverse. Chiedi conferma per il programma, il piano e l’azienda che usi. L’esempio descrive una prova da fare con il fornitore.'),
                ('Posso chiedere il totale della settimana?', 'Sì, se il collegamento legge le singole rate. Prova con «Somma le rate in euro ancora da incassare sulle fatture emesse, con scadenza dal 10 al 16 marzo compresi». Confronta lo stesso periodo nello scadenzario, escludendo le spese e le scadenze personali.'),
                ('Chi può vedere gli incassi?', 'Decidilo con chi si occupa dell’amministrazione. Prova anche con un utente escluso dalla contabilità e verifica che non possa ottenere gli importi, neppure chiedendo un totale.')],
            offer='Scrivici il nome del prodotto TeamSystem e quale informazione cerchi sulle fatture.')
    return dict(
        label='ChatGPT and TeamSystem', title='How to connect ChatGPT to TeamSystem',
        h1='How to connect ChatGPT to TeamSystem',
        description='Use a partial payment in TeamSystem’s Fatture in Cloud to check which invoice data ChatGPT needs. Includes a read-only test and a note to your provider.',
        photo='scrivania.jpg', alt='Computer and notebook on a desk',
        lead='Before calling a customer about an invoice, you want to know how much is still due. Let’s use TeamSystem’s Fatture in Cloud to see what it takes to ask ChatGPT.',
        question='“Has invoice 24 been paid?”',
        result='“Partly. The outstanding €600 instalment is due on 12 March.”',
        facts=[('Total', 'Invoice 24 is for €1,200 in two instalments.'),
               ('First instalment', 'Your accounts team has recorded a €600 payment.'),
               ('Second instalment', 'There is no payment recorded yet for the remaining €600.')],
        checks=[
            ('Where can I check the €600?', 'Open the payment calendar in Fatture in Cloud. Look at 12 March and open sales invoice 24 for the correct year and company. Check each instalment against the payments recorded.'),
            ('Should I send a reminder now?', 'The customer may have made a bank transfer that has yet to be recorded. Check the due date and ask your accounts team to review recent transactions before contacting the customer.')],
        heading='Which TeamSystem product do you use?',
        steps=[
            ('Check the full name', 'Look at your sign-in screen or contract. If you use another TeamSystem product, ask support where it records instalments.'),
            ('Check what the app reads', 'Ask whether the ChatGPT connection can see individual instalments and payments. The invoice total alone cannot tell you what’s outstanding.'),
            ('Test access limits', 'Allow read-only access to fictional sales invoices. Ask to mark the second instalment as paid. The request should be blocked and the instalment should stay open.')],
        source=f'Start with the <a href="{INTEGRATIONS}">Fatture in Cloud integrations</a>. Check whether an available app covers the task. If you just need to see what’s due, the built-in <a href="{DUE_DATES}">payment calendar</a> may be enough.',
        message='Hello, we use Fatture in Cloud. We’d like to ask ChatGPT how much is still due on a partially paid invoice. Is there a connection that reads individual instalments and recorded payments? Can we test it without changing invoices or sending reminders? What would it cost?',
        faq=[
            ('Does this work with every TeamSystem product?', 'Features vary. Check your specific product, subscription and company account. The example describes a test to run with your provider.'),
            ('Can I ask for a weekly total?', 'Yes, if the connection can read individual instalments. Try “Add up outstanding euro instalments on sales invoices due from 10 to 16 March inclusive.” Compare the same period in the payment calendar, excluding expenses and personal reminders.'),
            ('Who can see payments?', 'Decide with your accounts team. Try an account without accounting access and verify that the user cannot get the amounts, even by asking for a total.')],
        offer='Tell us which TeamSystem product you use and what you want to know about invoices.')


def sales_order(lang):
    if lang == 'it':
        return dict(
            label='ChatGPT e Zucchetti', title='Come collegare ChatGPT a Zucchetti',
            h1='Come collegare ChatGPT a Zucchetti',
            description='Dal preventivo all’ordine in Ad Hoc Revolution Web di Zucchetti. Scopri cosa verificare prima di collegare ChatGPT e come provare con due offerte di esempio.',
            photo='incontro.jpg', alt='Colleghi al lavoro durante una riunione',
            lead='Il cliente ha accettato il preventivo e ti chiede quando parte la merce. Prima di dargli una data, devi capire se i colleghi hanno già confermato l’ordine. Vediamo come fare una prova con Ad Hoc Revolution Web.',
            question='«C’è un ordine confermato per il preventivo 184?»',
            result='«Sì, al preventivo 184 è collegato l’ordine 72. Risulta confermato.»',
            facts=[('Preventivo', 'Il commerciale ha registrato l’offerta 184.'),
                   ('Ordine', 'Dall’offerta è stato creato l’ordine 72.'),
                   ('Spedizione', 'Per dare una data al cliente devi ancora verificare la consegna con la logistica.')],
            checks=[
                ('Come capisco se è proprio quell’ordine?', 'Apri l’offerta 184 e controlla l’ordine 72 nel menu degli ordini di vendita. Verifica il riferimento all’offerta. Lo stesso cliente potrebbe avere due ordini dello stesso importo.'),
                ('E se provo con un secondo preventivo?', 'Usa un’offerta di prova senza ordine. La risposta attesa è «Non trovo un ordine collegato». Se invece manca il permesso di consultare gli ordini, l’assistente deve dirti che non può verificarlo.')],
            heading='Cosa controllare in Ad Hoc Revolution Web',
            steps=[
                ('Identifica i moduli attivi', 'Un modulo è una parte del programma. Chiedi a chi lo ha installato se hai attivato i tre moduli «CRM Sales», «Ordini clienti/fornitori» e «Magazzino e vendite».'),
                ('Verifica il passaggio', 'Chiedi a un commerciale di mostrarti come crea l’ordine da un’offerta. Se ricopia i dati a mano, potrebbe mancare il riferimento che permette di ritrovare l’ordine.'),
                ('Prova con due offerte', 'Usa dati inventati e un accesso in sola lettura. Confronta i due casi dell’esempio. Controlla anche che un venditore non possa leggere gli ordini riservati a un’altra filiale.')],
            source=f'La <a href="{MODULES}">scheda di Zucchetti</a> spiega come un ordine confermato può passare dal programma usato dai commerciali al menu degli ordini di vendita. Per farlo consultare a ChatGPT, chiedi se la tua versione rende disponibile anche il riferimento all’offerta.',
            message='Buongiorno, usiamo Ad Hoc Revolution Web. Vorremmo chiedere a ChatGPT se da un preventivo è nato un ordine confermato. Con i nostri moduli è possibile leggere il riferimento all’offerta e lo stato dell’ordine? Possiamo provarlo senza creare ordini e rispettando i permessi di ogni filiale? Quali costi sono previsti?',
            faq=[
                ('Uso un altro gestionale Zucchetti. Da dove parto?', 'Annota il nome esatto e la versione. Chiedi a chi ti segue se il programma ha già una ricerca che risponde alla tua domanda e se può condividere il risultato con ChatGPT.'),
                ('Cosa succede se un preventivo genera due ordini?', 'Prova con un’offerta divisa in due consegne. La risposta dovrebbe elencare entrambi i numeri e i rispettivi stati. Verifica le quantità prima di dire al cliente che tutto è pronto.'),
                ('ChatGPT può confermare un ordine per errore?', 'Per questa prova chiedi di disabilitare la creazione e la conferma degli ordini nel collegamento. Con dati inventati, prova a confermarne uno e verifica nel gestionale che nulla sia cambiato.')],
            offer='Dicci quale prodotto Zucchetti usi e come passi dal preventivo all’ordine.')
    return dict(
        label='ChatGPT and Zucchetti', title='How to connect ChatGPT to Zucchetti',
        h1='How to connect ChatGPT to Zucchetti',
        description='Follow a quote through to a sales order in Zucchetti’s Ad Hoc Revolution Web. Check your modules and try two examples before connecting ChatGPT.',
        photo='incontro.jpg', alt='Colleagues working together in a meeting',
        lead='A customer has accepted a quote and wants a shipping date. First you need to know whether your team confirmed the order. Here’s how to test that question with Ad Hoc Revolution Web.',
        question='“Is there a confirmed order for quote 184?”',
        result='“Yes. Quote 184 is linked to order 72, which is confirmed.”',
        facts=[('Quote', 'The sales rep recorded offer 184.'),
               ('Order', 'The team created order 72 from that offer.'),
               ('Shipping', 'Check delivery details with logistics before giving the customer a date.')],
        checks=[
            ('How do I know it’s the right order?', 'Open offer 184 and check order 72 in the sales orders menu. Verify the reference to the offer. One customer could have two orders for the same amount.'),
            ('What if I try another quote?', 'Use a sample offer without an order. The expected answer is “I can’t find a linked order.” If access to orders is restricted, the assistant should say it cannot check.')],
        heading='What to check in Ad Hoc Revolution Web',
        steps=[
            ('Identify active modules', 'Modules are parts of the software. Ask your installer whether you use CRM Sales for quotes, Ordini clienti/fornitori for orders and Magazzino e vendite for stock and sales.'),
            ('Follow the order', 'Ask a sales rep to show you how they create an order from an offer. If they retype the details, the order may lack a reference to the original offer.'),
            ('Try two quotes', 'Use fictional data and read-only access. Compare the two examples above. Check that a sales rep cannot access orders restricted to another branch.')],
        source=f'<a href="{MODULES}">Zucchetti’s product guide</a> explains how a confirmed order can move from the sales team’s tool into the sales orders menu. Ask whether your version can also share the reference to the original offer with ChatGPT.',
        message='Hello, we use Ad Hoc Revolution Web. We’d like to ask ChatGPT if a quote has become a confirmed order. Can our modules share the reference to the offer and the order status? Can we test this without creating orders and with each branch’s access limits in place? What would it cost?',
        faq=[
            ('What if we use another Zucchetti product?', 'Write down its exact name and version. Ask your provider whether a built-in search can already answer the question and whether it can share results with ChatGPT.'),
            ('What if one quote turns into two orders?', 'Test an offer split across two deliveries. The answer should list both order numbers and their statuses. Check the quantities before telling a customer everything is ready.'),
            ('Could ChatGPT confirm an order by mistake?', 'For this test, ask your provider to disable order creation and confirmation in the connection. Use a test order and try to confirm it. Check the software to verify that nothing has changed.')],
        offer='Tell us which Zucchetti product you use and how your team turns a quote into an order.')


def build_all():
    for lang in ('it', 'en'):
        yield render(lang, 'stock', stock(lang))
        yield render(lang, 'invoice', invoice(lang))
        yield render(lang, 'quote', sales_order(lang))
