import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';

const load = async path => import('data:text/javascript;base64,' +
  Buffer.from(readFileSync(path, 'utf8')).toString('base64'));
const {initializeCopy} = await load(process.argv[2]);
const {initializeYouTube} = await load(process.argv[3]);
const timers = new Map();
globalThis.setTimeout = fn => { const id = {}; timers.set(id, fn); return id; };
globalThis.clearTimeout = id => timers.delete(id);
function element(tag = '') {
  return {tag, dataset: {}, children: [], handlers: {}, attrs: {}, textContent: '',
    disabled: false, hidden: false,
    setAttribute(key, value) { this.attrs[key] = value; },
    addEventListener(key, handler) { this.handlers[key] = handler; },
    append(...children) { this.children.push(...children); },
    focus() { this.focused = true; }};
}
function copyRoot(texts) {
  const controls = [];
  const codes = texts.map(text => ({textContent: text,
    parentElement: {dataset: {}, before(node) { controls.push(node); }}}));
  return {codes, controls, createElement: element,
    querySelectorAll() { return codes; }};
}
const expected = '  한글 <>&\n\n끝  \n';
const root = copyRoot([expected, '둘째\n', '']);
const writes = [];
let resolve, reject;
const clipboard = {writeText(text) {
  writes.push(text);
  return new Promise((yes, no) => { resolve = yes; reject = no; });
}};
initializeCopy(root, clipboard);
initializeCopy(root, clipboard);
assert.equal(root.controls.length, 2);
const [button, status] = root.controls[0].children;
const pending = button.handlers.click();
assert.equal(button.disabled, true);
assert.equal(status.textContent, '');
await button.handlers.click();
assert.deepEqual(writes, [expected]);
resolve(); await pending;
assert.equal(button.disabled, false);
assert.match(status.textContent, /복사했습니다/);
const retry = button.handlers.click();
assert.equal(status.textContent, '');
reject(new Error('permission denied')); await retry;
assert.match(status.textContent, /직접 복사/);
assert.equal(button.disabled, false);
const [second] = root.controls[1].children;
const other = second.handlers.click();
assert.equal(writes.at(-1), '둘째\n');
assert.match(status.textContent, /직접 복사/);
resolve(); await other;
assert.equal(root.codes[0].textContent, expected);
const unsupported = copyRoot(['기존 본문']);
initializeCopy(unsupported, {});
assert.equal(unsupported.controls[0].children.length, 1);
assert.match(unsupported.controls[0].children[0].textContent, /직접 복사/);

const card = element('div');
card.dataset.youtubeSrc = 'https://www.youtube-nocookie.com/embed/abcdefghijk?start=90';
card.dataset.youtubeTitle = '<영상> & 제목';
const play = element('button'); play.hidden = true;
const image = element('img'); image.complete = true; image.naturalWidth = 0;
card.querySelector = selector => selector === 'button' ? play : image;
const doc = {createElement: element, querySelectorAll: () => [card]};
initializeYouTube(doc); initializeYouTube(doc);
assert.equal(play.hidden, false);
assert.equal(image.hidden, true); // Also handle an error before the module loaded.
assert.equal(card.children.length, 0);
play.handlers.click(); play.handlers.click();
assert.equal(card.children.length, 1);
const frame = card.children[0];
assert.equal(frame.src, card.dataset.youtubeSrc + '&autoplay=1');
assert.equal(frame.title, '<영상> & 제목');
assert.equal(frame.focused, true);
assert.equal(play.hidden, true);
assert.match(frame.allow, /autoplay/);
console.log('Actual copy and YouTube modules: behavior assertions passed');
