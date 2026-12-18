const open = id => chrome.tabs.create({ url: chrome.runtime.getURL(`report.html${id ? `?id=${id}` : ''}`) });

chrome.action.onClicked.addListener(() => open());

chrome.runtime.onMessage.addListener((message, sender) => {
  if (sender.id !== chrome.runtime.id || message.type !== 'chat') return;
  const id = String(Date.now());
  chrome.storage.local.set({ [`job:${id}`]: message.data }).then(() => open(id));
});

// Address bar: type "k", a space, your keyword, then Enter. Everything else happens by itself.
chrome.omnibox.setDefaultSuggestion({ description: 'Press Enter to get the keyword report' });
chrome.omnibox.onInputEntered.addListener(async (text, where) => {
  const keyword = text.trim().replace(/^(k\s+)+/i, '');
  if (!keyword) return open();
  await chrome.storage.local.set({ pending: { keyword, at: Date.now() } });
  const url = `https://chatgpt.com/?hints=search&q=${encodeURIComponent(`Search the web for: ${keyword}`)}`;
  if (where === 'currentTab') chrome.tabs.update({ url });
  else chrome.tabs.create({ url, active: where === 'newForegroundTab' });
});
