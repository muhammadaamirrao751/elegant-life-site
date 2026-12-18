// node scripts/test.js  logic checks
// node scripts/test.js  logic checks
const assert = require('assert'), fs = require('fs');
require('../assets/extension/core.js');

const chat = { current_node: 'c', mapping: {
  a: { message: { author: { role: 'user' }, content: { parts: ['old question'] } } },
  old: { parent: 'a', message: { author: { role: 'assistant' }, metadata: { search_queries: [{ q: 'old search' }] } } },
  b: { parent: 'old', message: { author: { role: 'user' }, content: { parts: ['Search the web for: small bedroom ideas'] } } },
  c: { parent: 'b', message: { author: { role: 'assistant' }, metadata: {
    search_model_queries: { queries: ['Small Bedroom Storage'] },
    search_result_groups: [{ entries: [{ url: 'https://x.test/1', title: 'Storage hacks' }] }] } } },
} };
const read = KW.readChat(chat);
assert.deepStrictEqual(read.queries, ['small bedroom storage']);
assert.deepStrictEqual(read.results, [['https://x.test/1', 'Storage hacks']]);
assert.strictEqual(KW.pickKeyword(read.question, read.queries), 'small bedroom ideas');

const page = KW.pageFromHtml('u', '<title>Small Bedroom Guide</title><h2>Paint colours</h2><p>Use baskets for storage.</p>');
const found = KW.compare(['small bedroom ideas', 'bedroom storage', 'bedroom mirrors'], [page]);
assert.deepStrictEqual(Object.values(found).map(f => f.status), ['used', 'mentioned', 'missing']);
const pictures = { current_node: 'b', mapping: {
  a: { message: { author: { role: 'user' }, content: { parts: ['car ideas'] } } },
  b: { parent: 'a', message: { author: { role: 'assistant' }, recipient: 'all', metadata: { x_search: 1 },
    content: { content_type: 'text', parts: ['\ue200image_group\ue202{"query":["Suzuki Hustler","Honda N-Box"]}\ue201'] } } },
} };
assert.deepStrictEqual(KW.readChat(pictures).queries, ['suzuki hustler', 'honda n-box']);
assert(KW.shape(pictures).includes('x_search') && !KW.shape(pictures).includes('Hustler'));
assert.strictEqual(KW.seedOf(' K  car ideas '), 'car ideas');
assert.strictEqual(KW.seedOf('k-drama outfits'), 'k-drama outfits');
const answer = { current_node: 'b', mapping: {
  a: { message: { author: { role: 'user' }, content: { parts: ['car ideas'] } } },
  b: { parent: 'a', message: { author: { role: 'assistant' }, recipient: 'all', content: { parts: ['## 1. Compact city cars\nTry the **Suzuki Hustler** or **Honda N-Box**. **Note**'] },
    metadata: { content_references: [{ items: [{ url: 'https://x.test/c', title: 'Best small cars for 2027 | AutoSite' }] }] } } } },
};
assert.deepStrictEqual(KW.readChat(answer).topics, ['compact city cars', 'suzuki hustler', 'honda n-box', 'best small cars for 2027']);
assert.deepStrictEqual(['how to style a room', 'cheap rugs', 'best rugs', 'rug ideas'].map(KW.intent), ['Question', 'Buy', 'Compare', 'Ideas']);
assert(KW.score('how to clean a rug', ['Google', 'Bing'], 'missing') > KW.score('how to clean a rug', ['Google'], 'used'));
assert.deepStrictEqual(KW.parseNumbers('Keyword Stats\n\nKeyword\tCurrency\tAvg. monthly searches\ncar ideas\tAUD\t1K \u2013 10K\nrug ideas\tAUD\t880'), { 'car ideas': 1000, 'rug ideas': 880 });
assert.deepStrictEqual(KW.parseNumbers('Top queries,Clicks,Impressions,CTR,Position\n"rugs, small",1,"1,200",0%,9'), { 'rugs, small': 1200 });
assert(KW.outline('rug ideas', ['rug ideas', 'how to pick a rug']).includes('- how to pick a rug'));
const serp = d => `<li class="b_algo" x><h2 class=""><a target="_blank" href="https://www.bing.com/ck/a?!&amp;u=a1${Buffer.from(`https://${d}/x`).toString('base64url')}&amp;n=1">Rug cleaning guide</a></h2></li>`;
assert.deepStrictEqual(KW.parseResults(serp('www.ikea.com'))[0], { domain: 'ikea.com', title: 'Rug cleaning guide' });
const hard = KW.difficulty('rug cleaning', KW.parseResults(['ikea.com', 'amazon.com', 'bhg.com', 'hgtv.com'].map(serp).join('')));
const easy = KW.difficulty('rug stain on stairs', KW.parseResults(['reddit.com', 'quora.com', 'smallblog.net', 'x.wordpress.com'].map(serp).join('')));
assert(hard.level === 'Hard' && easy.level === 'Easier', `${hard.score} ${easy.score}`);
console.log('Logic checks passed.');

