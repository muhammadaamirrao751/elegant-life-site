// Runs on chatgpt.com. When an answer that used web search finishes, the report opens by itself.
(() => {
  let generating = false;
  // Set when you pressed the button on the Keyword Radar page; this tab then finishes the job alone.
  let pending = '', waited = 0;
  chrome.storage.local.get({ pending: null }).then(({ pending: job }) => {
    if (job && Date.now() - job.at < 60000) pending = job.keyword;
    if (job) chrome.storage.local.remove('pending');
  });
  const chatId = () => (location.pathname.match(/\/c\/([\w-]+)/) || [])[1];

  async function send(byHand) {
    const id = chatId();
    if (!id) return;
    try {
      const { accessToken } = await (await fetch('/api/auth/session')).json();
      if (!accessToken) throw new Error('Please sign in to ChatGPT.');
      const res = await fetch(`/backend-api/conversation/${id}`, { headers: { Authorization: `Bearer ${accessToken}` } });
      if (!res.ok) throw new Error(`ChatGPT did not give the chat (error ${res.status}).`);
      const chat = await res.json();
      const data = KW.readChat(chat);
      // No searches found is not a dead end: the report still runs on your words through the other sources.
      // By itself it only does that for a short, search-like message, so ordinary chatting opens nothing.
      const looksLikeSearch = data.question && data.question.split(' ').length <= 8;
      if (!data.queries.length) {
        if (!byHand && !pending && !looksLikeSearch && !data.results.length) return;
        data.diag = KW.shape(chat);
      }
      const key = `${id}:${data.question}:${data.queries.join('|')}`;
      if (!byHand && sessionStorage.getItem('kw-last') === key) return;
      sessionStorage.setItem('kw-last', key);
      const keyword = pending || KW.pickKeyword(data.question, data.queries);
      pending = '';
      chrome.runtime.sendMessage({ type: 'chat', data: { ...data, keyword } });
    } catch (error) {
      note(`Keyword Radar: ${error.message}`);
    }
  }

  function note(text) {
    const box = document.body.appendChild(document.createElement('div'));
    box.textContent = text;
    box.style.cssText = 'position:fixed;right:16px;bottom:72px;z-index:99999;max-width:300px;padding:12px;border-radius:10px;background:#111827;color:#fff;font:14px sans-serif';
    setTimeout(() => box.remove(), 8000);
  }

  // Backup button, for old chats or if ChatGPT changes its page.
  const button = document.createElement('button');
  button.textContent = 'Keyword report';
  button.style.cssText = 'position:fixed;right:16px;bottom:24px;z-index:99999;padding:10px 16px;border:0;border-radius:999px;background:#4f46e5;color:#fff;font:600 14px sans-serif;cursor:pointer';
  button.onclick = () => send(true);

  setInterval(async () => {
    if (chatId() && !button.isConnected) document.body.appendChild(button);
    if (!chatId()) button.remove();
    const now = !!document.querySelector('[data-testid="stop-button"]');
    const finished = generating && !now;
    generating = now;
    // Safety net in case the end of the answer is not noticed: look again every 10 seconds, for 3 minutes.
    if (pending && !now && chatId()) {
      waited++;
      if (waited % 30 === 0) send(false);
      if (waited === 180) { pending = ''; note('No web search found. Is ChatGPT signed in?'); }
    }
    if (finished && (await chrome.storage.local.get({ auto: true })).auto) setTimeout(() => send(false), 1500);
  }, 1000);
})();
