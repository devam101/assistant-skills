import fs from 'node:fs';
import crypto from 'node:crypto';
import { loadHistory } from './core.mjs';
import { openWorkspace } from './workspace.mjs';

const [workspacePath, ...extra] = process.argv.slice(2);
if (!workspacePath || extra.length) throw new Error('Usage: node scripts/status.mjs WORKSPACE');
const workspace = openWorkspace(workspacePath);
const records = loadHistory(workspace.history);
const dashboardSha256 = fs.existsSync(workspace.dashboard)
  ? crypto.createHash('sha256').update(fs.readFileSync(workspace.dashboard)).digest('hex')
  : null;
console.log(JSON.stringify({ weeks: records.map(record => record.isoWeek), dashboardSha256 }, null, 2));
