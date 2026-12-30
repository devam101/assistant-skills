#!/usr/bin/env python3
"""Static checks for interactive HTML deliverables (stdlib only).

This is a practical preflight, NOT a substitute for browser/visual testing.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


NON_LOCAL = ('data:', 'blob:', 'mailto:', 'tel:', 'sms:', 'about:')
FILE_ATTRS = {
    'script': ['src'],
    'img': ['src', 'srcset'],
    'video': ['src', 'poster'],
    'audio': ['src'],
    'source': ['src', 'srcset'],
    'track': ['src'],
    'iframe': ['src'],
    'link': ['href'],
    'object': ['data'],
}


class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.resources = []
        self.images = []
        self.buttons = []
        self.label_for = []
        self.form_controls = []
        self.main_count = 0
        self.h1_count = 0
        self.lang = None
        self.viewport = False
        self.title = ''
        self.css_chunks = []
        self.js_chunks = []
        self._active = None
        self._button_stack = []
        self._title_chunks = []
        self.counts = Counter()

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        d = dict(attrs)
        self.counts[tag] += 1
        if d.get('id'):
            self.ids.append(d['id'])
        if tag == 'html':
            self.lang = d.get('lang')
        if tag == 'meta' and (d.get('name') or '').lower() == 'viewport':
            self.viewport = bool(d.get('content'))
        if tag == 'main':
            self.main_count += 1
        if tag == 'h1':
            self.h1_count += 1
        if tag == 'title':
            self._active = 'title'
        elif tag == 'style':
            self._active = 'style'
        elif tag == 'script' and not d.get('src'):
            self._active = 'script'
        if tag == 'img':
            self.images.append(d)
        if tag == 'a':
            self.links.append(d.get('href', ''))
        if tag == 'label' and d.get('for'):
            self.label_for.append(d['for'])
        if tag in ('input', 'select', 'textarea'):
            self.form_controls.append((tag, d))
        if tag == 'button':
            btn = {'attrs': d, 'text': ''}
            self._button_stack.append(btn)
            self.buttons.append(btn)
        for attr in FILE_ATTRS.get(tag, []):
            if tag == 'link':
                rel = set((d.get('rel') or '').lower().split())
                if not rel.intersection({'stylesheet', 'icon', 'preload', 'modulepreload', 'manifest', 'apple-touch-icon'}):
                    continue  # Canonical/alternate metadata is not a runtime dependency.
            if d.get(attr):
                for val in (d[attr].split(',') if attr == 'srcset' and not d[attr].startswith('data:') else [d[attr]]):
                    val = val.strip().split()[0] if attr == 'srcset' else val.strip()
                    self.resources.append((tag, attr, val))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_data(self, data):
        if self._active == 'title':
            self._title_chunks.append(data)
        elif self._active == 'style':
            self.css_chunks.append(data)
        elif self._active == 'script':
            self.js_chunks.append(data)
        if self._button_stack:
            self._button_stack[-1]['text'] += data

    def handle_endtag(self, tag):
        if tag in ('title', 'style', 'script'):
            self._active = None
        if tag == 'button' and self._button_stack:
            self._button_stack.pop()

    def close(self):
        super().close()
        self.title = ' '.join(self._title_chunks).strip()


def remote_kind(url):
    text = (url or '').strip().lower()
    if text.startswith(('http://', 'https://', '//')):
        return 'network'
    if text.startswith('javascript:'):
        return 'unsafe'
    if text.startswith(NON_LOCAL) or text.startswith('#') or not text:
        return 'other'
    return 'local'


def local_path(root: Path, raw: str):
    parsed = urlsplit(raw)
    if parsed.path.startswith('/'):
        return None, 'root-relative resource may fail when opened as file://'
    target = (root / unquote(parsed.path)).resolve()
    try:
        target.relative_to(root.resolve())
    except ValueError:
        return None, 'resource escapes the deliverable directory'
    return target, None


def audit(path: Path, offline=False, single_file=False, viewport=False,
          themes=False, reduced_motion=False):
    errors, warnings = [], []
    if not path.is_file():
        return {'file': str(path), 'passed': False, 'errors': ['HTML file does not exist'],
                'warnings': [], 'counts': {}}
    text = path.read_text(encoding='utf-8', errors='replace')
    inspector = Inspector()
    try:
        inspector.feed(text)
        inspector.close()
    except Exception as exc:
        errors.append(f'Could not parse HTML: {exc}')

    if '\ufffd' in text:
        warnings.append('Replacement characters found; check UTF-8 decoding and Gujarati glyphs')
    if not re.search(r'<!doctype\s+html', text, re.I):
        warnings.append('Missing HTML5 doctype')
    if not inspector.lang:
        warnings.append('Missing lang attribute on <html>')
    if not inspector.title:
        errors.append('Missing or empty <title>')
    if viewport and not inspector.viewport:
        errors.append('Missing viewport meta tag')
    if not inspector.counts.get('main'):
        warnings.append('Missing <main> landmark')
    if not inspector.h1_count:
        warnings.append('Missing <h1> heading')
    if inspector.h1_count > 1:
        warnings.append('Multiple <h1> headings: verify hierarchy')

    duplicates = [k for k, n in Counter(inspector.ids).items() if n > 1]
    if duplicates:
        errors.append(f'Duplicate element IDs: {", ".join(duplicates[:12])}')
    idset = set(inspector.ids)
    for href in inspector.links:
        if not href or href == '#':
            warnings.append('Empty anchor link')
        elif href.startswith('#') and unquote(href[1:]) not in idset:
            warnings.append(f'Broken in-page anchor: {href}')
        elif href.lower().startswith('javascript:'):
            errors.append('Unsafe javascript: URL used in link')
        elif single_file and remote_kind(href) == 'local':
            warnings.append(f'Linked local page/document will not be embedded by single-file bundling: {href}')

    for img in inspector.images:
        if 'alt' not in img:
            warnings.append(f'Image missing alt attribute: {img.get("src", "<inline>")[:100]}')

    for btn in inspector.buttons:
        d = btn['attrs']
        if not btn['text'].strip() and not d.get('aria-label') and not d.get('title'):
            warnings.append(f'Button without discernible name (id={d.get("id", "none")})')

    for tag, d in inspector.form_controls:
        if d.get('type') == 'hidden':
            continue
        if not (d.get('aria-label') or d.get('aria-labelledby') or (d.get('id') in inspector.label_for)):
            warnings.append(f'Form control may lack accessible label: {tag}#{d.get("id", "")}'.rstrip('#'))

    css = '\n'.join(inspector.css_chunks)
    js = '\n'.join(inspector.js_chunks)
    externals = []
    locals_ = []
    for tag, attr, val in inspector.resources:
        typ = remote_kind(val)
        if typ == 'unsafe':
            errors.append(f'Unsafe resource reference: {tag}[{attr}] {val}')
        elif typ == 'network':
            externals.append(f'{tag}[{attr}]={val}')
            if offline:
                errors.append(f'External runtime resource prevents offline use: {tag}[{attr}]={val}')
        elif typ == 'local':
            locals_.append(f'{tag}[{attr}]={val}')
            resolved, issue = local_path(path.parent, val)
            if issue:
                warnings.append(f'{tag}[{attr}]={val}: {issue}')
            elif not resolved.is_file():
                errors.append(f'Missing local resource: {tag}[{attr}]={val}')
            elif single_file:
                errors.append(f'Not self-contained: local resource {tag}[{attr}]={val}')

    for inline_css in re.findall(r'url\(\s*[\"\']?([^\)\"\']+)', css, re.I):
        src = inline_css.strip()
        if remote_kind(src) == 'network':
            externals.append(f'CSS url()={src}')
            if offline:
                errors.append(f'External CSS asset prevents offline use: {src}')
        elif remote_kind(src) == 'local':
            resolved, issue = local_path(path.parent, src)
            if issue:
                warnings.append(f'CSS url({src}): {issue}')
            elif not resolved.is_file():
                errors.append(f'Missing local CSS resource: {src}')
            elif single_file:
                errors.append(f'Not self-contained: local CSS resource {src}')

    if re.search(r'@import\s+(?:url\()?\s*[\"\']?(?:https?:)?//', css, re.I):
        if offline:
            errors.append('Remote CSS @import breaks offline mode')
        else:
            warnings.append('Remote CSS @import found')
    if re.search(r'\bfetch\s*\(\s*[\"\']https?://|\bWebSocket\s*\(\s*[\"\']wss?://', js, re.I):
        warnings.append('Script appears to access network at runtime; verify offline expectations')
    if themes:
        source = text.lower()
        if not (('data-theme' in source or 'prefers-color-scheme' in source) and
                ('theme' in js.lower() or 'theme' in text.lower())):
            errors.append('Requested light/dark theme implementation not detected')
    if reduced_motion and 'prefers-reduced-motion' not in text and 'prefersreducedmotion' not in text:
        errors.append('No reduced-motion handling detected')
    for keyword in ['Lorem ipsum', 'REPLACE_ME', '[INSERT TITLE]', '{{PAGE_TITLE}}', '{{MAIN_CONTENT}}']:
        if keyword.lower() in text.lower():
            warnings.append(f'Unresolved placeholder/example content: {keyword}')

    if path.stat().st_size > 20 * 1024 * 1024:
        warnings.append('HTML exceeds 20 MB; consider a zipped local asset bundle')

    return {
        'file': str(path),
        'passed': not bool(errors),
        'errors': sorted(set(errors)),
        'warnings': sorted(set(warnings)),
        'counts': dict(inspector.counts),
        'lang': inspector.lang,
        'title': inspector.title,
        'external_resources': externals,
        'local_resources': locals_,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('html', type=Path)
    p.add_argument('--offline', action='store_true', help='Require resources to load without internet')
    p.add_argument('--single-file', action='store_true', help='Check that all referenced resources are embedded')
    p.add_argument('--require-viewport', action='store_true')
    p.add_argument('--require-themes', action='store_true')
    p.add_argument('--require-reduced-motion', action='store_true')
    p.add_argument('--json', action='store_true')
    args = p.parse_args()
    result = audit(args.html, args.offline, args.single_file, args.require_viewport,
                   args.require_themes, args.require_reduced_motion)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f'{"PASS" if result["passed"] else "FAIL"}: {result["file"]}')
        print(f'  Title: {result.get("title", "")} | Language: {result.get("lang", "missing")}')
        print(f'  Tags: {sum(result["counts"].values())} | External resources: {len(result.get("external_resources", []))} | Local resources: {len(result.get("local_resources", []))}')
        for e in result['errors']:
            print(f'  ERROR: {e}')
        for w in result['warnings']:
            print(f'  WARN:  {w}')
    return 0 if result['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
