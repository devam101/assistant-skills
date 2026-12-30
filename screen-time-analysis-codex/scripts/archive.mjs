import fs from 'node:fs';
import path from 'node:path';
import { validate } from './core.mjs';
import { openWorkspace } from './workspace.mjs';

const [workspacePath, inputPath, ...extra] = process.argv.slice(2);
if (!workspacePath || !inputPath || extra.length) {
  throw new Error('Usage: node scripts/archive.mjs WORKSPACE CAPTURE.json');
}
const workspace = openWorkspace(workspacePath);
const capture = validate(JSON.parse(fs.readFileSync(inputPath, 'utf8')));
const destination = path.join(workspace.history, capture.isoWeek + '.json');
const bytes = JSON.stringify(capture, null, 2) + '\n';
fs.mkdirSync(workspace.history, { recursive: true });
const temporary = fs.mkdtempSync(path.join(workspace.history, '.capture-'));
const file = path.join(temporary, 'capture.json');
try {
  fs.writeFileSync(file, bytes, { mode: 0o600 });
  try {
    fs.linkSync(file, destination);
    console.log('created');
  } catch (error) {
    if (error.code !== 'EEXIST') throw error;
    if (fs.readFileSync(destination, 'utf8') !== bytes &&
        JSON.stringify(JSON.parse(fs.readFileSync(destination, 'utf8'))) !== JSON.stringify(capture)) {
      throw new Error('A different capture already exists for this week. Review the correction explicitly.');
    }
    console.log('unchanged');
  }
} finally {
  fs.rmSync(temporary, { recursive: true });
}
