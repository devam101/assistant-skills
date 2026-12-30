#!/usr/bin/env python3
"""Smoke tests for offline HTML audits and bundling (uses local temporary files)."""
import base64
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def call(name, *args, expect=0):
    p = subprocess.run([sys.executable, str(HERE / name), *map(str, args)], capture_output=True, text=True)
    if p.returncode != expect:
        raise AssertionError(f'{name} expected exit {expect}, got {p.returncode}:\n{p.stdout}\n{p.stderr}')
    return p.stdout


def run():
    with TemporaryDirectory() as d:
        root = Path(d)
        (root / 'site').mkdir()
        site = root / 'site'
        (site / 'style.css').write_text('body { color: #123456; }', encoding='utf-8')
        (site / 'app.js').write_text('document.documentElement.dataset.testLoaded="yes";', encoding='utf-8')
        small_png = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jQoAAAAAASUVORK5CYII=')
        (site / 'pixel.png').write_bytes(small_png)
        (site / 'index.html').write_text('''<!doctype html><html lang="gu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ગુજરાતી પરીક્ષણ</title><link rel="stylesheet" href="style.css"><link rel="canonical" href="https://example.org/page"></head><body><main id="start"><h1>નમૂનો</h1><a href="#start">Go</a><img src="pixel.png" alt="Pixel"><button aria-label="Next" type="button">›</button></main><script defer src="app.js"></script></body></html>''', encoding='utf-8')
        # Local site loads offline when its assets are present.
        first = json.loads(call('html_audit.py', site / 'index.html', '--offline', '--require-viewport', '--json'))
        assert first['passed'] and first['lang'] == 'gu', first
        # Standalone bundling should remove all local media/script/style refs.
        output = root / 'standalone.html'
        call('bundle_site.py', site / 'index.html', '-o', output)
        audited = json.loads(call('html_audit.py', output, '--offline', '--single-file', '--require-viewport', '--json'))
        assert audited['passed'] and audited['lang'] == 'gu', audited
        standalone = output.read_text('utf-8')
        assert 'data:image/png;base64' in standalone and '<style' in standalone
        assert 'dataset.testLoaded' in standalone
        assert 'https://example.org/page' in standalone  # canonical metadata is not runtime loading
        # External JS is not offline.
        external = root / 'external.html'
        external.write_text('<!doctype html><html lang="en"><head><title>Remote</title></head><body><main><h1>A</h1></main><script src="https://cdn.example.com/x.js"></script></body></html>', encoding='utf-8')
        error = json.loads(call('html_audit.py', external, '--offline', '--json', expect=1))
        assert not error['passed'] and any('External runtime' in msg for msg in error['errors'])
        # Broken local resources fail rather than being silently ignored.
        missing = root / 'missing.html'
        missing.write_text('<!doctype html><html lang="en"><head><title>Missing</title></head><body><main><h1>A</h1><img src="not-here.png" alt="missing"></main></body></html>', encoding='utf-8')
        err = json.loads(call('html_audit.py', missing, '--json', expect=1))
        assert any('Missing local resource' in msg for msg in err['errors'])
    print('PASS: audit and bundling smoke tests (Gujarati, local assets, offline, canonical, remote script, missing asset)')


if __name__ == '__main__':
    run()
