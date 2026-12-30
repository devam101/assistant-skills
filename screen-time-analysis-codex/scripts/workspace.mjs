import fs from 'node:fs';
import path from 'node:path';

export function openWorkspace(value) {
  if (!value) throw new Error('Provide an existing, private workspace directory.');
  const directory = fs.realpathSync(value);
  const packageRoot = fs.realpathSync(path.resolve(import.meta.dirname, '..'));
  function inside(candidate) {
    const relative = path.relative(packageRoot, candidate);
    return relative === '' || (!relative.startsWith('..' + path.sep) && relative !== '..' && !path.isAbsolute(relative));
  }
  if (!fs.statSync(directory).isDirectory() || inside(directory)) {
    throw new Error('Choose an existing private directory outside the skill package.');
  }
  const history = path.join(directory, 'history');
  const dashboard = path.join(directory, 'dashboard.html');
  for (const candidate of [history, dashboard]) {
    if (fs.lstatSync(candidate, { throwIfNoEntry: false })?.isSymbolicLink()) {
      throw new Error('Use a workspace with a regular history directory and dashboard file.');
    }
  }
  return { directory, history, dashboard };
}
