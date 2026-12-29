"""The connector comparison and the contact form share the same task choices."""

from .html import btn, esc, icon, section, section_head
from .offer_links import enquiry_url


TASKS = {
    'it': [
        ('quotes', 'calendar', 'Preventivi in scadenza',
         '«Quali preventivi del mio reparto scadono venerdì?»',
         'Nel CRM crea due preventivi con la stessa scadenza, uno per reparto. Interroga il connettore come commerciale.',
         'Se vedi solo il tuo preventivo, ripeti la prova dal secondo reparto. Se li vedi entrambi, ricontrolla i permessi.'),
        ('documents', 'doc', 'Listini e documenti',
         '«Qual è il listino in vigore oggi?»',
         'Salva due versioni del listino. Con l’app del tuo archivio chiedi all’AI il file di origine e la data di validità.',
         'L’app può bastare se trova la versione corretta e rispetta i permessi. Riprova con un utente senza accesso.'),
        ('stock', 'layers', 'Preventivi e scorte',
         '«Abbiamo abbastanza pezzi per il preventivo 42?»',
         'Il CRM indica 40 pezzi. Nei due depositi ne hai 80, di cui 45 prenotati. La risposta corretta è che ne mancano 5.',
         'Se le app non riescono ad abbinare preventivo e scorte per codice articolo, valuta un server MCP su misura.'),
        ('updates', 'truck', 'Modifiche agli ordini',
         '«Puoi spostare a domani la consegna dell’ordine 482?»',
         'In un ambiente di prova, usa un profilo di sola lettura. Controlla che la data resti invariata.',
         'Verifica chi può approvare le modifiche e dove vengono registrate. Se l’app non gestisce questi passaggi, valuta un’azione su misura.'),
    ],
    'en': [
        ('quotes', 'calendar', 'Expiring quotes',
         '“Which quotes for my department expire on Friday?”',
         'In your CRM, create two quotes with the same expiry date, one per department. Try the connector as a sales rep.',
         'If only your quote appears, repeat the test from the other department. If both appear, check the permissions.'),
        ('documents', 'doc', 'Price lists and files',
         '“Which price list applies today?”',
         'Try your file storage app with two versions of the same price list. Ask the assistant for the source file and the effective date.',
         'The app may be enough if it finds the right version and respects folder permissions. Repeat the test with an account that has no access.'),
        ('stock', 'layers', 'Quotes and stock',
         '“Do we have enough stock for quote 42?”',
         'The quote in your CRM calls for 40 units. You have 80 across two warehouses, with 45 reserved. The assistant should flag a shortage of 5.',
         'If the apps cannot match quotes to inventory by product code, consider a custom MCP server.'),
        ('updates', 'truck', 'Order changes',
         '“Can you move delivery of order 482 to tomorrow?”',
         'In a test environment, ask to change the date using a read-only account. Check that the order stays unchanged.',
         'Before enabling changes, check who can approve them and where they are logged. If the connector cannot handle those steps, consider a custom action.'),
    ],
}


def connector_comparison(lang):
    it = lang == 'it'
    heading = (
        ('App o server MCP', 'Quale connettore AI ti serve?',
         'Scegli un’attività e fai una prova con dati inventati.')
        if it else
        ('App or MCP server', 'Which AI connector fits your task?',
         'Choose a task and try the example with fictional data.')
    )
    legend = 'Cosa vuoi fare?' if it else 'What do you want to do?'
    example = 'Domanda di prova' if it else 'Sample question'
    cta = 'Valuta il tuo caso con noi' if it else 'Discuss your use case'
    choices, results = [], []
    tasks = TASKS[lang]
    for index, (key, glyph, label, question, trial, guidance) in enumerate(tasks, 1):
        checked = ' checked' if index == 1 else ''
        choices.append(
            f'<label>{icon(glyph, 22)}<span>{esc(label)}</span>'
            f'<input type="radio" name="task" value="{key}" aria-controls="case-{key}"{checked}></label>')
        href = enquiry_url(lang, 'mcp', request='assessment', task=key)
        results.append(
            f'<div class="connector-result" id="case-{key}">'
            f'<div class="connector-meta"><span>{example}</span><span>{index:02} / {len(tasks):02}</span></div>'
            f'<h3>{esc(question)}</h3><p>{esc(trial)}</p><p>{esc(guidance)}</p>'
            f'{btn(cta, href, aria=cta + " · " + label)}</div>')
    body = (f'<div class="connector-comparison">'
            f'<fieldset hidden><legend>{esc(legend)}</legend>{"".join(choices)}</fieldset>'
            f'<div aria-live="polite" aria-atomic="true">{"".join(results)}</div></div>')
    return ('html', section(section_head(*heading) + body, cls='connector-section',
                            container='container--narrow', id_='scelta' if it else 'options'))
