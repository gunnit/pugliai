"""Sectors hub + sector pages (IT/EN)."""
from .html import *
from .site import ld_service, modified_date_text, url_of
from .templates import detail_page
from .offer_links import enquiry_url

IMG_WORK = 'src/assets/img/2026/officina.jpg'
IMG_DESK = 'src/assets/img/2026/scrivania.jpg'
IMG_MEET = 'src/assets/img/2026/incontro.jpg'


class _P:
    def __init__(self, lang, path):
        self.lang = lang
        self.url = url_of(path)


def settori(lang):
    if lang == 'it':
        spec = dict(
            path='settori.html', alt='en/sectors.html', chat=True,
            title='Settori: AI per manifatturiero, moda, finanza | PugliAI',
            description='Soluzioni di intelligenza artificiale per le PMI italiane: manifatturiero, moda e lusso, servizi finanziari, sanità, turismo, agroalimentare e retail.',
            eyebrow='Settori', h1='Ogni settore ha i suoi processi. L’AI si adatta a loro.',
            lead='Scopri come verificare un allarme in fabbrica, cercare una scheda di collezione o controllare una pratica finanziaria. Per altri settori, parti dal processo da migliorare.',
            cta=('Descrivi il tuo processo', 'contatti.html#valuta-processo'), ghost=('Scenari per settore', 'casi-studio.html'),
            image=(IMG_WORK, 'Tecnica che controlla un tablet accanto a una macchina utensile in officina'), glass=('Manifatturiero · esempio', ['Manutenzione predittiva su 12 macchine', 'Controllo qualità con visione artificiale', 'Dati dal MES, elaborati in azienda']),
            sections=[
                ('answer', '<strong>PugliAI lavora con PMI di tutti i settori</strong>, con esperienza diretta in manifatturiero, moda e lusso e servizi finanziari. Le soluzioni trasversali (automazione dei processi, previsioni, assistenti conversazionali, ricerca sui documenti) si adattano a sanità, turismo, agroalimentare, retail e studi professionali.',
                 [('Settori principali', 'Manifatturiero, moda e lusso, servizi finanziari.'),
                  ('Altri settori serviti', 'Sanità privata, turismo e ospitalità, agroalimentare, retail ed e-commerce, logistica, studi professionali.'),
                  ('Metodo', 'Sessione strategica gratuita, progetto pilota su un singolo processo, poi estensione. KPI concordati per iscritto.'),
                  ('Garanzia', 'Se il ROI del 150% non viene raggiunto in 12 mesi, continuiamo a lavorare senza costi aggiuntivi secondo le condizioni del contratto sottoscritto.')],
                 f'A cura del team PugliAI · Aggiornato il {modified_date_text("settori.html", lang)}'),
                ('features', 'Settori principali', 'Dove abbiamo la maggiore esperienza.', None, [
                    ('factory', 'Manifatturiero', 'Manutenzione predittiva, controllo qualità con visione artificiale, ottimizzazione di scorte e filiera, integrazione con MES ed ERP.', 'manifatturiero.html', 'Segui un allarme in fabbrica'),
                    ('scissors', 'Moda e lusso', 'Previsione delle tendenze, personalizzazione dell’esperienza cliente, gestione delle scorte e tracciabilità della filiera.', 'moda-lusso.html', 'Cerca una scheda di collezione'),
                    ('bank', 'Servizi finanziari', 'Rilevamento delle frodi, analisi del rischio, conformità (KYC, antiriciclaggio) e consulenza assistita dall’AI.', 'servizi-finanziari.html', 'Verifica una pratica')], 3),
                ('features_white', 'Soluzioni trasversali', 'Funzionano in ogni comparto.', 'Configurate sui processi e sui sistemi specifici di ogni azienda.', [
                    ('bolt', 'Automazione dei processi', 'Preventivi, ordini, fatture e pratiche ripetitive gestiti da agenti AI collegati ai tuoi sistemi.'),
                    ('trend', 'Previsioni', 'Domanda, scorte, manutenzione e rischio: modelli che anticipano i problemi.'),
                    ('chat', 'Assistenti conversazionali', 'Servizio clienti e supporto interno in linguaggio naturale, in più lingue.'),
                    ('book', 'Ricerca sui documenti', 'Risposte con fonte citata da manuali, contratti e procedure.'),
                    ('search', 'Anomalie e frodi', 'Segnalazione in tempo reale di transazioni e comportamenti anomali.'),
                    ('truck', 'Filiera e logistica', 'Ottimizzazione di scorte, percorsi e fornitori.')], 3),
                ('features', 'Altri settori', 'Esperienza applicata anche in:', None, [
                    ('heart', 'Sanità privata', 'Prenotazioni, triage delle richieste e documentazione.', 'guida-ai/ai-sanita-healthcare.html', 'Leggi la guida'),
                    ('plane', 'Turismo e ospitalità', 'Prenotazioni, risposte agli ospiti e gestione delle recensioni.', 'guida-ai/ai-turismo-hospitality.html', 'Leggi la guida'),
                    ('leaf', 'Agroalimentare', 'Qualità, tracciabilità e previsione della domanda.', 'guida-ai/ai-agroalimentare-made-italy.html', 'Leggi la guida'),
                    ('bag', 'Retail ed e-commerce', 'Raccomandazioni, scorte e servizio clienti.', 'guida-ai/ai-retail-ecommerce.html', 'Leggi la guida'),
                    ('building', 'Studi professionali', 'Ricerca su pratiche, bozze e scadenze.', 'guida-ai/ai-studi-professionali.html', 'Leggi la guida'),
                    ('users', 'Risorse umane', 'Selezione, inserimento e formazione.', 'guida-ai/ai-hr-recruiting.html', 'Leggi la guida')], 3),
                ('faq', [
                    ('Quali settori beneficiano di più dell’intelligenza artificiale?', 'Quelli con processi ripetitivi e molti dati: manifatturiero (manutenzione predittiva, controllo qualità), servizi finanziari (frodi, rischio), moda e retail (previsioni, personalizzazione), sanità (prenotazioni, documentazione) e logistica (percorsi, scorte).'),
                    ('L’AI può funzionare anche nel mio settore?', 'Sì: le soluzioni trasversali si configurano sui processi di ogni azienda. Partiamo sempre da una sessione strategica gratuita per individuare i casi d’uso con il maggiore impatto per la tua realtà.'),
                    ('Quanto tempo serve per un progetto nel mio settore?', 'Le automazioni pronte all’uso sono attive in 2–4 settimane; un progetto pilota completo richiede 8 settimane; l’estensione a più processi da 3 a 12 mesi.'),
                    ('Quali garanzie offrite sui risultati?', 'La garanzia contrattuale di ROI del 150% entro 12 mesi, misurata su KPI concordati prima dell’avvio: se l’obiettivo non viene raggiunto, proseguiamo senza costi aggiuntivi.')]),
                ('cta_default',),
            ])
    else:
        spec = dict(
            path='en/sectors.html', alt='settori.html', chat=True,
            title='Sectors: AI for manufacturing, fashion, finance | PugliAI',
            description='Artificial-intelligence solutions for Italian SMEs: manufacturing, fashion and luxury, financial services, healthcare, tourism, agrifood and retail.',
            eyebrow='Sectors', h1='Every sector has its own processes. AI adapts to them.',
            lead='Explore how a factory checks a machine alert, a fashion team searches an archive or a finance team reviews a file. For other sectors, start with the process you want to improve.',
            cta=('Describe your process', 'contact.html#valuta-processo'), ghost=('Sector examples', 'case-studies.html'),
            image=(IMG_WORK, 'Technician checking a tablet next to a machine tool in a workshop'), glass=('Manufacturing · sample', ['Predictive maintenance on 12 machines', 'Quality control with computer vision', 'MES data, processed on site']),
            sections=[
                ('answer', '<strong>PugliAI works with SMEs across all sectors</strong>, with direct experience in manufacturing, fashion and luxury and financial services. Cross-sector solutions (process automation, forecasting, conversational assistants, document search) adapt to healthcare, tourism, agrifood, retail and professional firms.',
                 [('Main sectors', 'Manufacturing, fashion and luxury, financial services.'),
                  ('Other sectors served', 'Private healthcare, tourism and hospitality, agrifood, retail and e-commerce, logistics, professional firms.'),
                  ('Method', 'Free strategy session, pilot on a single process, then roll-out. KPIs agreed in writing.'),
                  ('Guarantee', 'If 150% ROI is not reached within 12 months, we keep working at no extra cost under the terms of the signed agreement.')],
                 f'By the PugliAI team · Updated on {modified_date_text("en/sectors.html", lang)}'),
                ('features', 'Main sectors', 'Where we have the deepest experience.', None, [
                    ('factory', 'Manufacturing', 'Predictive maintenance, quality control with computer vision, stock and supply-chain optimisation, MES and ERP integration.', 'manufacturing.html', 'Follow a machine alert'),
                    ('scissors', 'Fashion and luxury', 'Trend forecasting, personalised customer experience, stock management and supply-chain traceability.', 'fashion-luxury.html', 'Find a collection record'),
                    ('bank', 'Financial services', 'Fraud detection, risk analysis, compliance (KYC, anti-money laundering) and AI-assisted advice.', 'financial-services.html', 'Review a file')], 3),
                ('features_white', 'Cross-sector solutions', 'They work in every industry.', 'Configured on each company’s specific processes and systems.', [
                    ('bolt', 'Process automation', 'Quotes, orders, invoices and repetitive files handled by AI agents connected to your systems.'),
                    ('trend', 'Forecasting', 'Demand, stock, maintenance and risk: models that anticipate problems.'),
                    ('chat', 'Conversational assistants', 'Customer service and internal support in natural language, in several languages.'),
                    ('book', 'Document search', 'Answers with cited sources from manuals, contracts and procedures.'),
                    ('search', 'Anomalies and fraud', 'Real-time flagging of anomalous transactions and behaviour.'),
                    ('truck', 'Supply chain and logistics', 'Optimisation of stock, routes and suppliers.')], 3),
                ('features', 'Other sectors', 'Experience applied also in:', None, [
                    ('heart', 'Private healthcare', 'Bookings, request triage and documentation.', 'case-studies.html', 'Sector examples'),
                    ('plane', 'Tourism and hospitality', 'Bookings, guest replies and review management.', 'case-studies.html', 'Sector examples'),
                    ('leaf', 'Agrifood', 'Quality, traceability and demand forecasting.', 'case-studies.html', 'Sector examples'),
                    ('bag', 'Retail and e-commerce', 'Recommendations, stock and customer service.', 'case-studies.html', 'Sector examples'),
                    ('building', 'Professional firms', 'Research on files, drafts and deadlines.', 'case-studies.html', 'Sector examples'),
                    ('users', 'Human resources', 'Recruiting, onboarding and training.', 'case-studies.html', 'Sector examples')], 3),
                ('faq', [
                    ('Which sectors benefit most from artificial intelligence?', 'Those with repetitive processes and plenty of data: manufacturing (predictive maintenance, quality control), financial services (fraud, risk), fashion and retail (forecasting, personalisation), healthcare (bookings, documentation) and logistics (routes, stock).'),
                    ('Can AI work in my sector too?', 'Yes: cross-sector solutions are configured on each company’s processes. We always start with a free strategy session to identify the use cases with the highest impact for your business.'),
                    ('How long does a project in my sector take?', 'Ready-made automations are live in 2–4 weeks; a complete pilot takes 8 weeks; extension to more processes from 3 to 12 months.'),
                    ('What guarantees do you offer on results?', 'The contractual 150% ROI guarantee within 12 months, measured on KPIs agreed before the start: if the target is not reached, we keep working at no extra cost.')]),
                ('cta_default',),
            ])
    return detail_page(lang, spec)


def manifatturiero(lang):
    if lang == 'it':
        spec = dict(
            path='manifatturiero.html', alt='en/manufacturing.html', chat=True,
            title='AI per il manifatturiero: manutenzione e qualità | PugliAI',
            description='Soluzioni AI per le PMI manifatturiere: manutenzione predittiva, controllo qualità con visione artificiale, scorte e filiera, integrazione con MES ed ERP.',
            eyebrow='Settori · Manifatturiero', h1='Intelligenza artificiale per la fabbrica, con elaborazione on-premise.',
            lead='Manutenzione predittiva, controllo qualità con visione artificiale e ottimizzazione della filiera, integrati con MES, SCADA ed ERP ed elaborati on-premise.',
            cta=('Valuta un pilota su una linea', enquiry_url(lang, 'poc', request='assessment')), ghost=('Calcola il ROI', 'roi-calculator.html'),
            image=(IMG_WORK, 'Tecnica che controlla un tablet accanto a una macchina utensile in officina'), glass=('Linea 2 · esempio', ['Vibrazioni anomale sul mandrino 4', 'Storico manutenzione da verificare', 'Decisione al responsabile di linea']),
            breadcrumb=[('Home', 'index.html'), ('Settori', 'settori.html'), ('Manifatturiero', '')], crumb_urls=['index.html', 'settori.html', 'manifatturiero.html'],
            sections=[
                ('answer', '<strong>Esempio con dati inventati.</strong> Sulla linea 2 aumenta la vibrazione del mandrino 4. Come si verifica la segnalazione?',
                 [('Segnale', 'Confronta le letture del sensore con i cicli precedenti alla stessa velocità e con lo storico degli interventi.'),
                  ('Verifica', 'Il responsabile di linea esamina il contesto e registra se il controllo ha confermato l’anomalia.'),
                  ('Criterio del pilota', 'Concorda una soglia per i falsi allarmi sul totale delle segnalazioni verificate. Conta anche le anomalie sfuggite al sistema.')],
                 link('Come si organizza un progetto pilota', 'poc-framework.html')),
                ('features', 'Soluzioni', 'Tre applicazioni con impatto misurabile.', None, [
                    ('cog', 'Manutenzione predittiva', 'Analizza i dati dei sensori per anticipare i guasti, ridurre i fermi non pianificati e ottimizzare i cicli di manutenzione.'),
                    ('eye', 'Controllo qualità con visione artificiale', 'Supporta l’ispezione dei difetti in linea. Precisione, falsi allarmi e difetti non rilevati vanno misurati su campioni rappresentativi e nelle condizioni dell’impianto.'),
                    ('truck', 'Ottimizzazione della filiera', 'Previsione della domanda, scorte ottimizzate e logistica automatizzata per una filiera più resiliente.')], 3),
                ('steps', 'Il metodo', 'Un approccio ingegneristico in quattro fasi.', None, [
                    ('Analisi dell’impianto e dei dati', 'Impianti, flussi produttivi e dati disponibili (MES, ERP, SCADA) per individuare i casi d’uso a maggiore potenziale.'),
                    ('Simulazione', 'Un gemello digitale dei processi per testare le soluzioni in un ambiente virtuale prima dell’implementazione reale.'),
                    ('Integrazione on-premise', 'Modelli AI installati sui tuoi sistemi, con prestazioni in tempo reale e integrazione tra OT e IT.'),
                    ('Monitoraggio continuo', 'KPI di fabbrica (OEE, MTBF) sotto controllo e modelli addestrati di continuo sulle nuove condizioni.')]),
                ('features_white', 'Perché PugliAI', 'Parliamo la lingua della produzione.', None, [
                    ('factory', 'Competenza di processo', 'OEE, produzione snella e vincoli degli ambienti industriali: partiamo dal processo, non dalla tecnologia.'),
                    ('plug', 'Integrazione OT/IT', 'Colleghiamo l’AI a MES, SCADA e PLC senza interrompere la produzione.'),
                    ('chart', 'Obiettivi misurabili', 'Ogni progetto è guidato da KPI concordati: costi, produttività, qualità.'),
                    ('shield', 'Soluzioni robuste', 'Progettate per operare 24 ore su 24 in contesti industriali esigenti, con i dati che restano in fabbrica.')], 4),
                ('links', 'Approfondimenti', 'Letture per chi produce.', [
                    ('AI nel manifatturiero e Industria 4.0', 'Casi d’uso, tecnologie e incentivi per la fabbrica intelligente.', 'guida-ai/ai-manifatturiero-industria-40.html'),
                    ('AI predittiva e analisi dei dati', 'Dai dati dei sensori alle decisioni di manutenzione.', 'guida-ai/ai-predittiva-data-analytics.html'),
                    ('Incentivi e finanziamenti', 'Strumenti pubblici per i progetti di innovazione.', 'guida-ai/ai-incentivi-finanziamenti-italia.html')]),
                ('faq', [
                    ('Come può l’AI aiutare un’azienda manifatturiera?', 'Anticipando i guasti con la manutenzione predittiva, rilevando i difetti in linea con la visione artificiale, ottimizzando scorte e filiera e collegando i dati di fabbrica alle decisioni. I risultati si misurano sui KPI concordati prima dell’avvio.'),
                    ('Cos’è la manutenzione predittiva?', 'L’uso di sensori e modelli di apprendimento automatico per analizzare in tempo reale il funzionamento dei macchinari e prevedere i guasti prima che si verifichino, sostituendo gli interventi a intervalli fissi con interventi mirati.'),
                    ('Quanto costa implementare l’AI nel manifatturiero?', 'Dipende dalla complessità. Consigliamo di partire con un progetto pilota su un singolo caso d’uso ad alto impatto, con investimento contenuto e risultati misurabili in 8 settimane; i progetti tipici per PMI partono da €25.000, IVA esclusa.'),
                    ('L’AI si integra con MES e SCADA esistenti?', 'Sì. Le soluzioni sono progettate per integrarsi con MES, SCADA, PLC ed ERP in modo non invasivo, con modelli installati on-premise o sul bordo della rete per prestazioni in tempo reale e sicurezza dei dati.')]),
                ('cta_default',),
            ])
        ld = [ld_service(_P(lang, 'manifatturiero.html'), 'AI per il manifatturiero', spec['description'], 'AI for manufacturing')]
    else:
        spec = dict(
            path='en/manufacturing.html', alt='manifatturiero.html', chat=True,
            title='AI for manufacturing SMEs: maintenance, quality | PugliAI',
            description='AI for manufacturing SMEs: predictive maintenance, quality control with computer vision, stock and supply-chain optimisation, MES and ERP integration.',
            eyebrow='Sectors · Manufacturing', h1='Artificial intelligence for the factory, with on-premise processing.',
            lead='Predictive maintenance, quality control with computer vision and supply-chain optimisation, integrated with MES, SCADA and ERP and processed on-premise.',
            cta=('Discuss a pilot on one line', enquiry_url(lang, 'poc', request='assessment')), ghost=('Calculate the ROI', 'roi-calculator.html'),
            image=(IMG_WORK, 'Technician checking a tablet next to a machine tool in a workshop'), glass=('Line 2 · sample', ['Abnormal vibration on spindle 4', 'Check the maintenance history', 'Line supervisor decides what to do']),
            breadcrumb=[('Home', 'index.html'), ('Sectors', 'sectors.html'), ('Manufacturing', '')], crumb_urls=['en/index.html', 'en/sectors.html', 'en/manufacturing.html'],
            sections=[
                ('answer', '<strong>Fictional example.</strong> Vibration rises on spindle 4 of line 2. How does the team check the alert?',
                 [('Signal', 'Compare sensor readings with previous cycles at the same speed and with maintenance records.'),
                  ('Review', 'The line supervisor checks the context and records whether inspection confirmed the anomaly.'),
                  ('Pilot criterion', 'Agree a threshold for false alarms as a share of reviewed alerts. Also count the faults the system missed.')],
                 link('How to plan a pilot', 'poc-framework.html')),
                ('features', 'Solutions', 'Three applications with measurable impact.', None, [
                    ('cog', 'Predictive maintenance', 'Analyses sensor data to anticipate failures, reduce unplanned downtime and optimise maintenance cycles.'),
                    ('eye', 'Quality control with computer vision', 'Supports in-line defect inspection. Measure precision, false alarms and missed defects using representative samples under actual plant conditions.'),
                    ('truck', 'Supply-chain optimisation', 'Demand forecasting, optimised stock and automated logistics for a more resilient supply chain.')], 3),
                ('steps', 'The method', 'An engineering approach in four phases.', None, [
                    ('Plant and data analysis', 'Plants, production flows and available data (MES, ERP, SCADA) to identify the highest-potential use cases.'),
                    ('Simulation', 'A digital twin of the processes to test solutions in a virtual environment before real implementation.'),
                    ('On-premise integration', 'AI models installed on your systems, with real-time performance and OT/IT integration.'),
                    ('Continuous monitoring', 'Factory KPIs (OEE, MTBF) under control and models continuously trained on new conditions.')]),
                ('features_white', 'Why PugliAI', 'We speak the language of production.', None, [
                    ('factory', 'Process expertise', 'OEE, lean manufacturing and the constraints of industrial environments: we start from the process, not the technology.'),
                    ('plug', 'OT/IT integration', 'We connect AI to MES, SCADA and PLCs without interrupting production.'),
                    ('chart', 'Measurable goals', 'Every project is driven by agreed KPIs: costs, productivity, quality.'),
                    ('shield', 'Robust solutions', 'Designed to run around the clock in demanding industrial settings, with data staying in the factory.')], 4),
                ('links', 'Further reading', 'Reading for manufacturers.', [
                    ('Sector examples', 'Six representative AI scenarios by sector.', 'case-studies.html'),
                    ('AI infrastructure', 'On-premise, private-cloud and hybrid architectures.', 'ai-infrastructure.html'),
                    ('ROI calculator', 'Estimate the potential return of AI for your company.', 'roi-calculator.html')]),
                ('faq', [
                    ('How can AI help a manufacturing company?', 'By anticipating failures with predictive maintenance, detecting defects in line with computer vision, optimising stock and supply chain and connecting factory data to decisions. Results are measured on KPIs agreed before the start.'),
                    ('What is predictive maintenance?', 'The use of sensors and machine-learning models to analyse machine operation in real time and predict failures before they occur, replacing fixed-interval interventions with targeted ones.'),
                    ('How much does implementing AI in manufacturing cost?', 'It depends on complexity. We recommend starting with a pilot on a single high-impact use case, with a contained investment and measurable results in 8 weeks; typical projects for SMEs start at €25,000, VAT excluded.'),
                    ('Does AI integrate with existing MES and SCADA?', 'Yes. Solutions are designed to integrate with MES, SCADA, PLCs and ERP non-invasively, with models installed on-premise or at the network edge for real-time performance and data security.')]),
                ('cta_default',),
            ])
        ld = [ld_service(_P(lang, 'en/manufacturing.html'), 'AI for manufacturing', spec['description'], 'AI for manufacturing')]
    return detail_page(lang, spec, ld)


def moda(lang):
    if lang == 'it':
        spec = dict(
            path='moda-lusso.html', alt='en/fashion-luxury.html', chat=True,
            title='AI per moda e lusso: tendenze e personalizzazione | PugliAI',
            description='Soluzioni AI per i marchi di moda e lusso: previsione delle tendenze, esperienza cliente personalizzata, gestione delle scorte e tracciabilità della filiera.',
            eyebrow='Settori · Moda e lusso', h1='L’AI su misura per il tuo marchio, con la riservatezza che il lusso richiede.',
            lead='Previsione delle tendenze, esperienza cliente personalizzata e una filiera più efficiente e tracciabile. Integrata con PLM, ERP e sistemi di negozio.',
            cta=('Richiedi una demo sull’archivio', enquiry_url(lang, 'knowledgeai', request='demo')), ghost=('Calcola il ROI', 'roi-calculator.html'),
            image=(IMG_MEET, 'Due persone a colloquio di lavoro a un tavolo davanti a una finestra'), glass=('Collezione AI 2027 · esempio', ['Domanda prevista per 240 referenze', 'Riassortimento suggerito: 18 negozi', 'Verifica del responsabile acquisti']),
            breadcrumb=[('Home', 'index.html'), ('Settori', 'settori.html'), ('Moda e lusso', '')], crumb_urls=['index.html', 'settori.html', 'moda-lusso.html'],
            sections=[
                ('answer', '<strong>Archivio di esempio con dati inventati.</strong> Quale fodera usa la giacca M14 della prossima collezione?',
                 [('Scheda M14', 'La versione 3 indica una fodera in viscosa. Solo l’ufficio stile può consultarla prima del lancio.'),
                  ('Ufficio stile', 'La risposta indica il materiale e rimanda alla versione 3 della scheda tecnica.'),
                  ('Punto vendita', 'La scheda riservata resta esclusa dalla ricerca. Se manca una fonte accessibile, l’assistente si ferma e invita a chiedere all’ufficio stile.')],
                 link('Come KnowledgeAI usa le fonti e i permessi', 'knowledgeai-enterprise.html')),
                ('features', 'Applicazioni', 'Dal disegno alla vendita.', None, [
                    ('trend', 'Previsione delle tendenze', 'Analisi di social, sfilate e vendite storiche per anticipare le tendenze e assistere i designer nelle collezioni.'),
                    ('star', 'Esperienza cliente personalizzata', 'Raccomandazioni su misura, assistenza alla vendita e servizio clienti di livello, in negozio e online.'),
                    ('truck', 'Filiera intelligente', 'Scorte ottimizzate, meno invenduto grazie a previsioni accurate e tracciabilità per una filiera più sostenibile.')], 3),
                ('steps', 'L’approccio', 'Un percorso in quattro fasi.', None, [
                    ('Immersione e analisi', 'Patrimonio del marchio, collezioni passate, dati di vendita e sentiment dei clienti per scoprire le opportunità.'),
                    ('Strategia', 'Roadmap con KPI specifici (tempo di arrivo sul mercato, scontrino medio, invenduto) e prototipi rapidi.'),
                    ('Integrazione', 'Soluzioni integrate con PLM, ERP e sistemi di negozio, unendo fisico e digitale.'),
                    ('Ottimizzazione', 'Modelli che si affinano con le nuove stagioni per mantenere il vantaggio nel tempo.')]),
                ('features_white', 'Perché PugliAI', 'Comprendiamo il vostro mondo.', None, [
                    ('scissors', 'Competenza verticale', 'Dal patrimonio dei marchi storici alla velocità del pronto moda: conosciamo le sfide del settore.'),
                    ('hand', 'Approccio sartoriale', 'Nessuna soluzione «taglia unica»: ogni progetto rispetta l’identità del marchio e i suoi obiettivi.'),
                    ('lock', 'Riservatezza', 'Dati, collezioni e strategie creative trattati con la massima riservatezza, anche on-premise.'),
                    ('users', 'Trasferimento di competenze', 'Lavoriamo con il vostro team e lasciamo in azienda il know-how.')], 4),
                ('links', 'Approfondimenti', 'Letture per il settore.', [
                    ('AI per moda e lusso Made in Italy', 'Casi d’uso e tecnologie per i marchi italiani.', 'guida-ai/ai-moda-lusso-made-italy.html'),
                    ('AI per retail ed e-commerce', 'Raccomandazioni, scorte e servizio clienti.', 'guida-ai/ai-retail-ecommerce.html'),
                    ('AI per marketing e vendite', 'Contenuti, campagne e previsioni.', 'guida-ai/ai-marketing-vendite.html')]),
                ('faq', [
                    ('Come può l’AI aiutare un marchio di moda?', 'Prevedendo le tendenze e la domanda, personalizzando l’esperienza del cliente in negozio e online, riducendo l’invenduto e rendendo la filiera più tracciabile. Ogni progetto parte dai dati e dai sistemi che il marchio già usa.'),
                    ('I nostri dati creativi restano riservati?', 'Sì. Collezioni, bozzetti e strategie sono trattati con accordi di riservatezza e possono essere elaborati on-premise, senza inviare nulla a servizi esterni.'),
                    ('Da dove si comincia?', 'Da una sessione strategica gratuita e da un progetto pilota su un singolo processo, per esempio la previsione della domanda su una categoria di prodotto, con KPI concordati per iscritto.')]),
                ('cta_default',),
            ])
        ld = [ld_service(_P(lang, 'moda-lusso.html'), 'AI per moda e lusso', spec['description'], 'AI for fashion and luxury')]
    else:
        spec = dict(
            path='en/fashion-luxury.html', alt='moda-lusso.html', chat=True,
            title='AI for fashion and luxury: trends, personalisation | PugliAI',
            description='AI for fashion and luxury brands: trend forecasting, personalised customer experience, stock management and supply-chain traceability, in confidence.',
            eyebrow='Sectors · Fashion and luxury', h1='AI tailored to your brand, with the confidentiality luxury demands.',
            lead='Trend forecasting, personalised customer experience and a more efficient, traceable supply chain. Integrated with PLM, ERP and store systems.',
            cta=('Request an archive demo', enquiry_url(lang, 'knowledgeai', request='demo')), ghost=('Calculate the ROI', 'roi-calculator.html'),
            image=(IMG_MEET, 'Two people in a business conversation at a table by a window'), glass=('AI collection 2027 · sample', ['Demand forecast for 240 references', 'Restock suggested: 18 stores', 'Buyer review required']),
            breadcrumb=[('Home', 'index.html'), ('Sectors', 'sectors.html'), ('Fashion and luxury', '')], crumb_urls=['en/index.html', 'en/sectors.html', 'en/fashion-luxury.html'],
            sections=[
                ('answer', '<strong>Fictional archive example.</strong> What lining does jacket M14 use in the upcoming collection?',
                 [('Record M14', 'Version 3 lists a viscose lining. Only the design team can read this record before launch.'),
                  ('Design team', 'The answer names the material and links to version 3 of the technical sheet.'),
                  ('Store team', 'Search excludes the restricted record. If there is no accessible source, the assistant stops and refers the question to the design team.')],
                 link('How KnowledgeAI uses sources and permissions', 'knowledgeai-enterprise.html')),
                ('features', 'Applications', 'From design to sale.', None, [
                    ('trend', 'Trend forecasting', 'Analysis of social media, runways and sales history to anticipate trends and assist designers with collections.'),
                    ('star', 'Personalised customer experience', 'Tailored recommendations, sales assistance and high-level customer service, in store and online.'),
                    ('truck', 'Intelligent supply chain', 'Optimised stock, less unsold product through accurate forecasts and traceability for a more sustainable chain.')], 3),
                ('steps', 'The approach', 'A four-phase programme.', None, [
                    ('Immersion and analysis', 'Brand heritage, past collections, sales data and customer sentiment to uncover opportunities.'),
                    ('Strategy', 'Roadmap with specific KPIs (time to market, average basket, unsold stock) and rapid prototypes.'),
                    ('Integration', 'Solutions integrated with PLM, ERP and store systems, uniting physical and digital.'),
                    ('Optimisation', 'Models refined with each new season to keep the advantage over time.')]),
                ('features_white', 'Why PugliAI', 'We understand your world.', None, [
                    ('scissors', 'Vertical expertise', 'From the heritage of historic houses to the pace of fast fashion: we know the sector’s challenges.'),
                    ('hand', 'Tailored approach', 'No one-size-fits-all: every project respects the brand’s identity and goals.'),
                    ('lock', 'Confidentiality', 'Data, collections and creative strategies handled with maximum confidentiality, on-premise if needed.'),
                    ('users', 'Skills transfer', 'We work with your team and leave the know-how in the company.')], 4),
                ('links', 'Further reading', 'Reading for the sector.', [
                    ('Sector examples', 'Six representative AI scenarios by sector.', 'case-studies.html'),
                    ('AI agents', 'Assistants and agents for customer service and operations.', 'ai-agents.html'),
                    ('CEO AI guide', 'What business leaders need to know before adopting AI.', 'ceo-ai-guide-2025.html')]),
                ('faq', [
                    ('How can AI help a fashion brand?', 'By forecasting trends and demand, personalising the customer experience in store and online, reducing unsold stock and making the supply chain more traceable. Every project starts from the data and systems the brand already uses.'),
                    ('Does our creative data stay confidential?', 'Yes. Collections, sketches and strategies are handled under confidentiality agreements and can be processed on-premise, without sending anything to external services.'),
                    ('Where do we start?', 'With a free strategy session and a pilot on a single process, for example demand forecasting for one product category, with KPIs agreed in writing.')]),
                ('cta_default',),
            ])
        ld = [ld_service(_P(lang, 'en/fashion-luxury.html'), 'AI for fashion and luxury', spec['description'], 'AI for fashion and luxury')]
    return detail_page(lang, spec, ld)


def finanza(lang):
    if lang == 'it':
        spec = dict(
            path='servizi-finanziari.html', alt='en/financial-services.html', chat=True,
            title='AI per servizi finanziari: frodi e rischio | PugliAI',
            description='Soluzioni AI per banche, assicurazioni e fintech: rilevamento delle frodi, analisi del rischio, conformità (KYC, antiriciclaggio) e consulenza assistita.',
            eyebrow='Settori · Servizi finanziari', h1='AI per la finanza: analisi e controlli a supporto delle decisioni.',
            lead='Rilevamento delle frodi, analisi del rischio, conformità e consulenza assistita. Modelli spiegabili, integrati con i sistemi principali in sicurezza.',
            cta=('Verifica i controlli di accesso', enquiry_url(lang, 'technical', request='assessment')), ghost=('Calcola il ROI', 'roi-calculator.html'),
            image=(IMG_DESK, 'Scrivania con computer portatile e quaderno di appunti'), glass=('Controllo transazioni · esempio', ['3 operazioni segnalate su 12.400', 'Motivazione disponibile per ogni segnalazione', 'Elaborazione in azienda']),
            breadcrumb=[('Home', 'index.html'), ('Settori', 'settori.html'), ('Servizi finanziari', '')], crumb_urls=['index.html', 'settori.html', 'servizi-finanziari.html'],
            sections=[
                ('answer', '<strong>Pratica F17, esempio con dati inventati.</strong> Un allegato riporta una data diversa da quella indicata nel modulo.',
                 [('Accesso', 'Il sistema confronta solo i campi autorizzati. Un collega non assegnato alla pratica non può aprire l’allegato.'),
                  ('Decisione', 'L’assistente segnala le due date. Il responsabile verifica i documenti e decide se chiedere una correzione.'),
                  ('Registro', 'Si annotano il riferimento della pratica, il responsabile della verifica e la motivazione della decisione. L’assistente non approva né respinge la pratica.')],
                 link('Esamina il percorso dei dati', 'architettura-tecnica.html')),
                ('features', 'Soluzioni', 'Per banche, assicurazioni e fintech.', None, [
                    ('search', 'Rilevamento delle frodi', 'Modelli che analizzano le transazioni in tempo reale e segnalano schemi anomali, con una motivazione per ogni segnalazione.'),
                    ('chart', 'Analisi del rischio e conformità', 'Rischio di credito, di mercato e operativo; procedure KYC e antiriciclaggio più rapide e documentate.'),
                    ('users', 'Consulenza assistita', 'Strumenti che aiutano i consulenti a proporre strategie personalizzate a una clientela più ampia.')], 3),
                ('steps', 'Il metodo', 'Rigore in quattro fasi.', None, [
                    ('Dati e conformità', 'Qualità dei dati e contesto normativo per definire un perimetro sicuro ed efficace.'),
                    ('Modelli e verifica', 'Sviluppo dei modelli e test rigorosi su dati storici per validarne accuratezza e robustezza.'),
                    ('Integrazione sicura', 'Integrazione con i sistemi principali con attenzione a sicurezza, riservatezza e continuità operativa.'),
                    ('Monitoraggio e spiegabilità', 'Prestazioni sotto controllo e decisioni degli algoritmi trasparenti e interpretabili.')]),
                ('features_white', 'Perché PugliAI', 'La lingua dei dati e della conformità.', None, [
                    ('bank', 'Competenza di dominio', 'Normative, dati e sicurezza del settore, dalle banche tradizionali alle fintech.'),
                    ('eye', 'AI spiegabile', 'Spiegazioni e tracciabilità da validare per il caso d’uso. La spiegabilità da sola non dimostra la conformità.'),
                    ('lock', 'Sicurezza fin dalla progettazione', 'GDPR, PSD2 e MiFID II alla base di ogni soluzione.'),
                    ('server', 'Prestazioni', 'Infrastrutture per grandi volumi di dati e transazioni in tempo reale.')], 4),
                ('links', 'Approfondimenti', 'Letture per il settore.', [
                    ('AI per i servizi finanziari', 'Casi d’uso, normativa e tecnologie.', 'guida-ai/ai-servizi-finanziari.html'),
                    ('GDPR e intelligenza artificiale', 'Come garantire la conformità dei progetti AI.', 'guida-ai/gdpr-intelligenza-artificiale.html'),
                    ('AI Act: conformità per le PMI', 'Cosa cambia e come prepararsi.', 'guida-ai/ai-act-conformita-pmi-2026.html')]),
                ('faq', [
                    ('Come funziona il rilevamento delle frodi con l’AI?', 'Modelli di apprendimento automatico analizzano le transazioni in tempo reale e riconoscono schemi anomali, aggiornandosi sulle nuove tipologie di frode. Ogni segnalazione è accompagnata da una motivazione leggibile dall’operatore.'),
                    ('L’AI è conforme alle normative finanziarie?', 'Le soluzioni sono progettate con la conformità fin dalla progettazione: GDPR, PSD2, MiFID II, antiriciclaggio e KYC. Usiamo tecniche di AI spiegabile per rendere le decisioni trasparenti, come richiesto dai regolatori.'),
                    ('Quanto tempo serve per un progetto?', 'Un progetto pilota su frodi o rischio di credito può essere operativo in 8–12 settimane; l’integrazione completa con i sistemi principali richiede tipicamente 4–6 mesi, con verifica su dati storici prima della messa in produzione.'),
                    ('Cos’è l’AI spiegabile e perché conta?', 'Sono tecniche che rendono comprensibili le decisioni degli algoritmi. Nella finanza sono indispensabili perché le decisioni automatizzate, come il rifiuto di un finanziamento, devono essere motivate e verificabili.')]),
                ('cta_default',),
            ])
        ld = [ld_service(_P(lang, 'servizi-finanziari.html'), 'AI per i servizi finanziari', spec['description'], 'AI for financial services')]
    else:
        spec = dict(
            path='en/financial-services.html', alt='servizi-finanziari.html', chat=True,
            title='AI for financial services: fraud, risk, compliance | PugliAI',
            description='AI for banks, insurers and fintechs: real-time fraud detection, risk analysis, compliance (KYC, anti-money laundering) and assisted advice.',
            eyebrow='Sectors · Financial services', h1='AI for finance: analysis and controls to support decisions.',
            lead='Fraud detection, risk analysis, compliance and assisted advice. Explainable models, securely integrated with core systems.',
            cta=('Review access controls', enquiry_url(lang, 'technical', request='assessment')), ghost=('Calculate the ROI', 'roi-calculator.html'),
            image=(IMG_DESK, 'Desk with a laptop and a notebook'), glass=('Transaction screening · sample', ['3 operations flagged out of 12,400', 'Explanation available for every flag', 'Processed on site']),
            breadcrumb=[('Home', 'index.html'), ('Sectors', 'sectors.html'), ('Financial services', '')], crumb_urls=['en/index.html', 'en/sectors.html', 'en/financial-services.html'],
            sections=[
                ('answer', '<strong>Fictional file F17.</strong> The date on an attachment differs from the date on the form.',
                 [('Access', 'The system compares authorised fields only. A colleague who is not assigned to the file cannot open the attachment.'),
                  ('Decision', 'The assistant flags the two dates. The reviewer checks both documents and decides whether to request a correction.'),
                  ('Record', 'The log records the file reference, reviewer and reason for the decision. The assistant cannot approve or reject the file.')],
                 link('Review the data flow', 'technical-architecture.html')),
                ('features', 'Solutions', 'For banks, insurers and fintechs.', None, [
                    ('search', 'Fraud detection', 'Models that analyse transactions in real time and flag anomalous patterns, with an explanation for every flag.'),
                    ('chart', 'Risk analysis and compliance', 'Credit, market and operational risk; faster, documented KYC and anti-money-laundering procedures.'),
                    ('users', 'Assisted advice', 'Tools that help advisers propose personalised strategies to a wider client base.')], 3),
                ('steps', 'The method', 'Rigour in four phases.', None, [
                    ('Data and compliance', 'Data quality and regulatory context to define a safe, effective scope.'),
                    ('Models and validation', 'Model development and rigorous back-testing on historical data to validate accuracy and robustness.'),
                    ('Secure integration', 'Integration with core systems with attention to security, confidentiality and business continuity.'),
                    ('Monitoring and explainability', 'Performance under control and algorithmic decisions that are transparent and interpretable.')]),
                ('features_white', 'Why PugliAI', 'The language of data and compliance.', None, [
                    ('bank', 'Domain expertise', 'Regulation, data and security of the sector, from traditional banks to fintechs.'),
                    ('eye', 'Explainable AI', 'Explanations and traceability to validate for each use case. Explainability alone does not establish compliance.'),
                    ('lock', 'Security by design', 'GDPR, PSD2 and MiFID II at the foundation of every solution.'),
                    ('server', 'Performance', 'Infrastructure for large data volumes and real-time transactions.')], 4),
                ('links', 'Further reading', 'Reading for the sector.', [
                    ('Sector examples', 'Six representative AI scenarios by sector.', 'case-studies.html'),
                    ('Technical architecture', 'How our solutions are built.', 'technical-architecture.html'),
                    ('CEO AI guide', 'What business leaders need to know before adopting AI.', 'ceo-ai-guide-2025.html')]),
                ('faq', [
                    ('How does AI fraud detection work?', 'Machine-learning models analyse transactions in real time and recognise anomalous patterns, updating on new fraud types. Every flag comes with an explanation the operator can read.'),
                    ('Is AI compliant with financial regulation?', 'Solutions are designed with compliance by design: GDPR, PSD2, MiFID II, anti-money laundering and KYC. We use explainable-AI techniques to make decisions transparent, as regulators require.'),
                    ('How long does a project take?', 'A pilot on fraud or credit risk can be operational in 8–12 weeks; full integration with core systems typically takes 4–6 months, with back-testing on historical data before going live.'),
                    ('What is explainable AI and why does it matter?', 'Techniques that make algorithmic decisions understandable. In finance they are essential because automated decisions, such as declining a loan, must be justified and verifiable.')]),
                ('cta_default',),
            ])
        ld = [ld_service(_P(lang, 'en/financial-services.html'), 'AI for financial services', spec['description'], 'AI for financial services')]
    return detail_page(lang, spec, ld)


def build_all():
    for lang in ('it', 'en'):
        yield settori(lang)
        yield manifatturiero(lang)
        yield moda(lang)
        yield finanza(lang)
