// The hosted widget owns the conversation. Answer common questions from the
// published site even when the model is unavailable, without sending them out.
(function () {
  'use strict';

  function quickReply(question, lang) {
    const q = question.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .replace(/[^a-z0-9]+/g, ' ').trim();
    const it = /^(ciao|salve|buongiorno|buonasera|chi|come|quale|con chi|cosa|che|posso|quanto|quali|dove|sei)\b/.test(q)
      || (lang === 'it' && !/^(hi|hello|hey|who|what|which|how|can|are|where|tell|do)\b/.test(q));
    const reply = (text, label, path) => ({ text, label, href: 'https://pugliai.com/' + path });
    if (/\b(chi sei|chi siete|chi e pugliai|come ti chiami|il tuo nome|con chi (parlo|sto parlando)|quale azienda rappresenti|presentati|who (are you|is pugliai)|who am i (talking|speaking|chatting) (to|with)|your name|company do you represent|introduce yourself)\b/.test(q)
        || /^(ciao|salve|buongiorno|buonasera|hello|hi|hey)( pugliai)?$/.test(q)
        || /\b(sei|are you) (pugliai|chataziendale|un bot|a bot)\b/.test(q)) {
      return it
        ? reply('Sono l’assistente virtuale di PugliAI. Posso aiutarti a conoscere i nostri servizi, collegare l’AI al tuo gestionale o contattare il team.', 'Scopri PugliAI', 'chi-siamo.html')
        : reply('I’m PugliAI’s virtual assistant. I can help you explore our services, connect AI to your business software or reach our team.', 'About PugliAI', 'en/about-us.html');
    }
    if (/\b(contatto pugliai|contattare|contattarvi|scrivervi|telefono|contact (you|pugliai|the team)|get in touch|reach you|your e ?mail|vostra e ?mail|phone number)\b/.test(q)
        || /^(contatti|contatto|contact|e ?mail)( pugliai)?$/.test(q)) {
      return it
        ? reply('Puoi scrivere al team di PugliAI a sales@pugliai.com o inviare una richiesta dal sito.', 'Contatta PugliAI', 'contatti.html#richiesta')
        : reply('Email the PugliAI team at sales@pugliai.com or send us a request through the website.', 'Contact PugliAI', 'en/contact.html#richiesta');
    }
    if (/\b(cosa (fa pugliai|fai|fate)|di cosa (ti occupi|vi occupate|si occupa pugliai)|servizi offrite|cos e pugliai|what (does pugliai do|do you do|can you do|is pugliai|services do you offer)|tell me about pugliai)\b/.test(q)
        || /^(servizi|services)$/.test(q)) {
      return it
        ? reply('PugliAI aiuta le PMI a usare l’AI nel lavoro quotidiano. Colleghiamo ChatGPT e Claude a gestionali, CRM e documenti, sviluppiamo agenti AI e formiamo i team.', 'Esplora i servizi', 'servizi.html')
        : reply('PugliAI helps small and medium-sized businesses use AI at work. We connect ChatGPT and Claude to business software, CRMs and documents, build AI agents and train teams.', 'Explore our services', 'en/services.html');
    }
    if (/\b(collegare|connettere|integrare|connect|integrate)\b/.test(q) && /\b(gestionale|erp|crm)\b/.test(q)) {
      return it
        ? reply('PugliAI verifica la versione del gestionale, i permessi e le operazioni richieste. Se manca un connettore adatto, possiamo sviluppare un server MCP su misura.', 'Confronta i connettori', 'plugin-ai.html#scelta')
        : reply('PugliAI checks your software version, permissions and the tasks you need. If an existing connector cannot handle them, we can build a custom MCP server.', 'Compare connectors', 'en/ai-plugins.html#options');
    }
    if (/^(prezzi|costi|quanto costa|pricing|prices|how much does it cost)$/.test(q)) {
      return it
        ? reply('I prezzi di PugliAI dipendono dal servizio e dalla durata del progetto. Puoi confrontare i programmi e i costi pubblicati.', 'Vedi i prezzi', 'investimenti-ai.html')
        : reply('PugliAI pricing depends on the service and project duration. You can compare the published programmes and costs.', 'See pricing', 'en/ai-investment.html');
    }
    return null;
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = quickReply;
    return;
  }
  const root = document.getElementById('chataziendale-widget-container')?.shadowRoot;
  const body = root?.getElementById('body');
  const input = root?.getElementById('input');
  const send = root?.getElementById('send');
  if (!body || !input || !send) return;

  const lang = document.documentElement.lang;
  const it = lang === 'it';
  const launcher = root.getElementById('launcher');
  function localize() {
    root.getElementById('header-lang').textContent = lang.toUpperCase();
    launcher.setAttribute('aria-label', it ? 'Apri la chat di PugliAI' : 'Open PugliAI chat');
    input.placeholder = it ? 'Chiedi a PugliAI…' : 'Ask PugliAI…';
    input.setAttribute('aria-label', input.placeholder);
    if (it) {
      send.setAttribute('aria-label', 'Invia');
      root.getElementById('btn-new').title = 'Nuova conversazione';
      root.getElementById('btn-close').title = 'Chiudi';
      root.querySelector('.composer-hint').textContent = 'Invio per inviare · ⇧ Invio per andare a capo';
    }
  }
  if (launcher.classList.contains('ready')) localize();
  else {
    const ready = new MutationObserver(() => {
      if (!launcher.classList.contains('ready')) return;
      ready.disconnect();
      localize();
    });
    ready.observe(launcher, { attributes: true, attributeFilter: ['class'] });
  }

  function writeReply(message, answer) {
    const bubble = message.querySelector('.bot-bubble');
    const link = document.createElement('a');
    link.className = 'md-link';
    link.href = answer.href;
    link.textContent = answer.label;
    bubble.replaceChildren(answer.text, document.createElement('br'), link);
    // Retain the same format the widget uses when saving a conversation.
    message.dataset.text = answer.text + '\n\n[' + answer.label + '](' + answer.href + ')';
    body.scrollTop = body.scrollHeight;
  }

  // Leave other messages, voice, feedback and new conversations to the provider.
  function answerLocally(event, text) {
    if (!text || input.disabled || event.defaultPrevented) return;
    const answer = quickReply(text, lang);
    if (!answer) return;
    event.preventDefault();
    event.stopImmediatePropagation();
    if (body.classList.contains('empty')) {
      body.classList.remove('empty');
      body.replaceChildren();
    }
    body.querySelector('.followups')?.remove();
    const user = document.createElement('div');
    user.className = 'msg user';
    user.innerHTML = '<div class="bubble"></div>';
    user.firstChild.textContent = text;
    const bot = document.createElement('div');
    bot.className = 'msg bot';
    bot.innerHTML = '<div class="bot-col"><div class="bot-bubble"></div></div>';
    body.append(user, bot);
    writeReply(bot, answer);
    if (event.currentTarget !== body) {
      input.value = '';
      input.dispatchEvent(new Event('input'));
    }
    input.focus();
  }
  input.addEventListener('keydown', event => {
    if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) answerLocally(event, input.value.trim());
  }, true);
  send.addEventListener('click', event => answerLocally(event, input.value.trim()), true);
  body.addEventListener('click', event => {
    const label = event.target.closest('.prompt-card, .followup')?.querySelector('.label');
    if (label) answerLocally(event, label.textContent);
  }, true);

  function updateBody() {
    const label = body.querySelector('.section-label');
    if (it && label) label.textContent = 'Prova a chiedere';
    const message = body.lastElementChild;
    if (!message?.matches('.msg.bot') || message.dataset.text !== 'Sorry, something went wrong. Please try again.') return;
    const contact = quickReply(it ? 'contatti' : 'contact', lang);
    contact.text = (it ? 'Al momento posso rispondere solo alle domande più comuni. ' : 'I can only answer common questions right now. ') + contact.text;
    writeReply(message, contact);
  }
  body.setAttribute('role', 'log');
  new MutationObserver(updateBody).observe(body, { childList: true });
  updateBody();
})();
