import fs from 'node:fs';
import crypto from 'node:crypto';

const path = new URL('./index-0.7.html', import.meta.url);
const html = fs.readFileSync(path, 'utf8');
const failures = [];
const pass = (name, ok, detail = '') => {
  console.log(`${ok ? 'PASS' : 'FAIL'}\t${name}${detail ? `\t${detail}` : ''}`);
  if (!ok) failures.push(name);
};

const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
pass('unique_ids', new Set(ids).size === ids.length, `${ids.length} ids`);

const blanks = [...html.matchAll(/<a\b[^>]*target="_blank"[^>]*>/g)].map(m => m[0]);
pass('blank_links_noopener', blanks.every(a => /rel="[^"]*noopener/.test(a)), `${blanks.length} links`);

pass('responsive_viewport', /<meta name="viewport" content="width=device-width,initial-scale=1">/.test(html));
pass('visible_keyboard_focus', /:focus-visible\{outline:3px solid/.test(html));
pass('minimum_control_height', /select,button\{min-height:44px/.test(html) && /#reason\{width:100%;height:44px/.test(html));
pass('mobile_rules_present', /@media\(max-width:360px\)/.test(html) && /@media\(max-width:600px\)/.test(html));
pass('release_hold_visible', /Human review pending/.test(html) && /No independent human sign-off/.test(html));
pass('edition_consistent', (html.match(/0\.7/g) || []).length >= 3, `${(html.match(/0\.7/g) || []).length} labels/exports`);

const script = html.match(/<script>([\s\S]*?)<\/script>/)?.[1];
try {
  new Function(script);
  pass('main_script_compiles', true);
} catch (error) {
  pass('main_script_compiles', false, error.message);
}

const start = html.indexOf('const data=');
const end = html.indexOf('function model', start);
const protectedBlock = html.slice(start, end);
pass('protected_scientific_block_found', start > 0 && end > start, `${Buffer.byteLength(protectedBlock)} bytes`);
console.log(`INFO\tprotected_scientific_block_sha256\t${crypto.createHash('sha256').update(protectedBlock).digest('hex')}`);
console.log(`INFO\tpage_bytes\t${Buffer.byteLength(html)}`);

if (failures.length) process.exit(1);
