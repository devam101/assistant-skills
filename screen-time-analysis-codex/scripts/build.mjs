import fs from 'node:fs';
import path from 'node:path';
import { loadHistory } from './core.mjs';
import { openWorkspace } from './workspace.mjs';

const [workspacePath, ...extra] = process.argv.slice(2);
if (!workspacePath || extra.length) throw new Error('Usage: node scripts/build.mjs WORKSPACE');
const workspace = openWorkspace(workspacePath);
const records = loadHistory(workspace.history);
const template = fs.readFileSync(new URL('../assets/dashboard.html', import.meta.url), 'utf8');
const token = '__DATA__';
if (template.split(token).length !== 2) throw new Error('Expected one dashboard data placeholder.');
const data = JSON.stringify({ generatedAt: new Date().toISOString(), records })
  .replace(/</g, '\\u003c').replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029');
const temporary = fs.mkdtempSync(path.join(workspace.directory, '.dashboard-'));
try {
  const file = path.join(temporary, 'dashboard.html');
  fs.writeFileSync(file, template.replace(token, () => data), { mode: 0o600 });
  fs.renameSync(file, workspace.dashboard);
} finally {
  fs.rmSync(temporary, { recursive: true });
}
console.log(JSON.stringify({ weeks: records.length, latest: records.at(-1).isoWeek }));
