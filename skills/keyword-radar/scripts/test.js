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
const own = [KW.pageFromHtml('https://x.test/rugs', '<title>Hallway rug ideas</title><meta name="description" content="Runner rugs for narrow spaces">')];
assert(KW.outline('hallway rug ideas', ['hallway rug ideas', 'how to pick a rug'], [], own).includes('Hallway rug ideas (https://x.test/rugs)'));
// Real lines from a Google page: Reddit results show a comment count, not an address.
assert.strictEqual(KW.resultDomain('Need help with my bedroom\nReddit · r/HomeDecorating\n120+ comments', '120+ comments  ·  2 years ago'), 'reddit.com');
assert.strictEqual(KW.resultDomain('Decor\nHome decor', 'https://www.adairs.com.au › homewares'), 'adairs.com.au');
assert.strictEqual(KW.resultDomain('Some page', '20+ comments'), '');
// Real link texts from Google: the site name can stand alone on its line.
assert.strictEqual(KW.resultDomain('What are the best home decor items?\nQuora\n40+ answers · 4 years ago', '40+ answers  ·  4 years ago'), 'quora.com');
assert.strictEqual(KW.resultDomain('Home Decor Ideas Hub - Quora\nQuora · Home Decor Ideas Hub\n3 followers', '3 followers'), 'quora.com');
assert.strictEqual(KW.resultDomain('Is Reddit good for decor?\nSome blog', 'https://blog.test'), 'blog.test');
// Google uses non-breaking spaces (code 160) around the dot.
assert.strictEqual(KW.resultDomain('Rug question\n\nReddit\u00a0\u00b7\u00a0r/Decor\n30+ comments', '30+ comments'), 'reddit.com');
assert.strictEqual(KW.topic('Small bedroom ideas reddit'), 'small bedroom ideas');
const seenTalk = { site: 'Reddit', title: 'Any ideas for my small bedroom?', url: 'https://x.test' };
assert.strictEqual(KW.discussions(['a', 'b', 'c'], { a: { seen: [seenTalk] }, b: { seen: [seenTalk] } }).length, 1);
assert(KW.outline('rug ideas', ['rug ideas'], [], [], [seenTalk]).includes('- Any ideas for my small bedroom?'));
// A scan that read much less never replaces a saved one.
const scan = n => ({ pages: Array(n).fill(0) });
assert(!KW.better(scan(300), scan(1)) && !KW.better(scan(0), scan(0)) && KW.better(scan(1), scan(280)) && KW.better(scan(300), scan(290)));
assert.strictEqual(KW.compare(['runner rug'], own)['runner rug'].status, 'used'); // from the page description
const merged = { 'rug idea': ['Google'] };
KW.merge(merged, 'rug ideas', 'Bing'); KW.merge(merged, 'glass rug', 'Bing');
assert.deepStrictEqual(merged, { 'rug idea': ['Google', 'Bing'], 'glass rug': ['Bing'] });
const serp = d => `<li class="b_algo" x><h2 class=""><a target="_blank" href="https://www.bing.com/ck/a?!&amp;u=a1${Buffer.from(`https://${d}/x`).toString('base64url')}&amp;n=1">Rug cleaning guide</a></h2></li>`;
assert.deepStrictEqual(KW.parseResults(serp('www.ikea.com'))[0], { domain: 'ikea.com', title: 'Rug cleaning guide' });
const hard = KW.difficulty('rug cleaning', KW.parseResults(['ikea.com', 'amazon.com', 'bhg.com', 'hgtv.com'].map(serp).join('')));
const easy = KW.difficulty('rug stain on stairs', KW.parseResults(['reddit.com', 'quora.com', 'smallblog.net', 'x.wordpress.com'].map(serp).join('')));
assert(hard.level === 'Hard' && easy.level === 'Easier', `${hard.score} ${easy.score}`);
console.log('Logic checks passed.');

