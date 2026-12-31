#!/usr/bin/env node
/**
 * Message catalogue checker.
 * Usage: node scripts/check-messages.mjs <messagesDir> [--base messages-enAU.json]
 *
 * Checks: valid JSON; every locale has exactly the base locale's keys;
 * ICU placeholder names match the base message; no empty strings in the base.
 * Exit 1 on any problem.
 */
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

const args = process.argv.slice(2);
const dir = args.find((a) => !a.startsWith('--'));
const baseIdx = args.indexOf('--base');
const baseName = baseIdx >= 0 ? args[baseIdx + 1] : 'messages-enAU.json';
if (!dir) { console.error('usage: check-messages.mjs <dir> [--base file]'); process.exit(2); }

const flatten = (obj, prefix = '', out = {}) => {
  for (const [k, v] of Object.entries(obj)) {
    const key = prefix ? `${prefix}.${k}` : k;
    if (v && typeof v === 'object' && !Array.isArray(v)) flatten(v, key, out);
    else out[key] = String(v);
  }
  return out;
};

// top-level ICU argument names, including those inside plural/select branches
const placeholders = (msg) => {
  const names = new Set();
  for (const m of msg.matchAll(/\{\s*([A-Za-z_][\w]*)\s*(?:,|\})/g)) names.add(m[1]);
  return [...names].sort().join(',');
};

const files = readdirSync(dir).filter((f) => /^messages-.+\.json$/.test(f));
if (!files.includes(baseName)) { console.error(`base file ${baseName} not found in ${dir}`); process.exit(2); }

const load = (f) => {
  try { return flatten(JSON.parse(readFileSync(join(dir, f), 'utf8'))); }
  catch (e) { console.error(`✖ ${f}: invalid JSON (${e.message})`); process.exit(1); }
};

const base = load(baseName);
let problems = 0;
const report = (m) => { problems++; console.error(`✖ ${m}`); };

for (const [k, v] of Object.entries(base)) if (v.trim() === '') report(`${baseName}: empty message for "${k}"`);

for (const f of files.filter((x) => x !== baseName)) {
  const cat = load(f);
  for (const k of Object.keys(base)) {
    if (!(k in cat)) report(`${f}: missing key "${k}"`);
    else if (placeholders(base[k]) !== placeholders(cat[k]))
      report(`${f}: placeholder mismatch for "${k}" (base: ${placeholders(base[k]) || '-'}, locale: ${placeholders(cat[k]) || '-'})`);
  }
  for (const k of Object.keys(cat)) if (!(k in base)) report(`${f}: extra key "${k}" not in ${baseName}`);
}

console.log(`check-messages: ${files.length} catalogue(s), ${Object.keys(base).length} keys, ${problems} problem(s)`);
process.exit(problems ? 1 : 0);
