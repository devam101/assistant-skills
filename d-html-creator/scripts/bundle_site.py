#!/usr/bin/env python3
"""Inline standard local HTML resources to build a portable single-file page.

Requires bs4. Deliberately conservative: complex imports, CSS url() and
remote assets are NOT silently bundled. Run html_audit after bundling.
"""
from __future__ import annotations

import argparse
import base64
import mimetypes
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    from bs4 import BeautifulSoup
except ImportError as exc:
    raise SystemExit('Requires bs4 (BeautifulSoup). Install it or use a site ZIP instead.') from exc

ALLOWED_MEDIA = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.avif', '.svg', '.ico', '.bmp'}


def is_local(ref):
    low = (ref or '').strip().lower()
    return bool(low) and not low.startswith(('http:', 'https:', '//', '#', 'data:', 'blob:', 'mailto:', 'tel:', 'javascript:'))


def read_local(base, raw, root):
    p = urlsplit(raw).path
    if p.startswith('/'):
        raise ValueError(f'Root-absolute resource not supported in portable bundle: {raw}')
    found = (base / unquote(p)).resolve()
    try:
        found.relative_to(root)
    except ValueError:
        raise ValueError(f'Resource escapes bundle root: {raw}') from None
    if not found.is_file():
        raise FileNotFoundError(f'Local resource missing: {found}')
    return found


def replace_media(tag, attr, base, root, warnings, max_media):
    raw = tag.get(attr)
    if not raw or not is_local(raw):
        return 0
    path = read_local(base, raw, root)
    if path.suffix.lower() not in ALLOWED_MEDIA:
        warnings.append(f'Skipped {attr}={raw}: not a supported inline image (video/audio remain separate)')
        return 0
    data = path.read_bytes()
    if len(data) > max_media:
        warnings.append(f'Skipped {attr}={raw}: image exceeds per-asset limit')
        return 0
    mime = mimetypes.guess_type(str(path))[0] or 'application/octet-stream'
    tag[attr] = f'data:{mime};base64,' + base64.b64encode(data).decode('ascii')
    return len(data)


def bundle(source: Path, target: Path, max_media: int, max_total: int):
    base = source.parent.resolve()
    root = base
    soup = BeautifulSoup(source.read_text('utf-8'), 'html.parser')
    warnings = []
    embedded = []
    total_media = 0

    for link in list(soup.find_all('link', href=True)):
        rel = [r.lower() for r in (link.get('rel') or [])]
        href = link['href']
        if 'stylesheet' not in rel or not is_local(href):
            continue
        path = read_local(base, href, root)
        css = path.read_text('utf-8')
        if re.search(r'url\(\s*[\"\']?(?!data:)', css, re.I):
            warnings.append(f'CSS {href} contains url(...); external/media assets inside CSS are not inlined')
        if re.search(r'@import\b', css, re.I):
            warnings.append(f'CSS {href} contains @import; verify runtime dependencies')
        new = soup.new_tag('style')
        new['data-bundled-from'] = href
        new.string = css
        link.replace_with(new)
        embedded.append(str(path))

    for script in list(soup.find_all('script', src=True)):
        ref = script['src']
        if not is_local(ref):
            continue
        if script.get('type', '').lower() == 'module' or script.has_attr('async'):
            warnings.append(f'Skipped script {ref}: module or async semantics require a build tool')
            continue
        path = read_local(base, ref, root)
        js = path.read_text('utf-8')
        if re.search(r'(?:^|\n)\s*(?:import|export)\b|\bimport\s*\(', js):
            warnings.append(f'Skipped script {ref}: JavaScript imports/exports detected')
            continue
        deferred = script.has_attr('defer')
        replacement = soup.new_tag('script')
        replacement['data-bundled-from'] = ref
        replacement.string = js.replace('</script', '<\\/script')
        if deferred and soup.body:
            script.decompose()
            soup.body.append(replacement)
        else:
            script.replace_with(replacement)
        embedded.append(str(path))

    for tag in soup.find_all(['img', 'video', 'source', 'link', 'image']):
        if tag.name == 'link' and 'icon' not in (tag.get('rel') or []):
            continue
        for attr in ('src', 'poster', 'href' if tag.name == 'link' else '_unused'):
            if attr == '_unused':
                continue
            data_size = replace_media(tag, attr, base, root, warnings, max_media)
            if data_size:
                total_media += data_size
                embedded.append(f'{tag.name}[{attr}]')
        if tag.has_attr('srcset') and is_local(tag.get('srcset')):
            warnings.append(f'Skipped srcset on {tag.name}; review it manually')

    if total_media > max_total:
        raise ValueError(f'Inlined media exceeds aggregate limit ({total_media} > {max_total} bytes); use ZIP with local assets')
    target.parent.mkdir(parents=True, exist_ok=True)
    text = str(soup)
    if not text.lstrip().lower().startswith('<!doctype html'):
        text = '<!doctype html>\n' + text
    target.write_text(text, 'utf-8')
    return embedded, warnings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('-o', '--output', required=True, type=Path)
    p.add_argument('--max-image-mb', type=float, default=6.0)
    p.add_argument('--max-total-mb', type=float, default=22.0)
    args = p.parse_args()
    if args.output.resolve() == args.source.resolve():
        p.error('Output must differ from source')
    try:
        embedded, warnings = bundle(args.source, args.output,
                                    int(args.max_image_mb * 1024**2),
                                    int(args.max_total_mb * 1024**2))
    except Exception as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1
    print(f'Created {args.output} | embedded resources: {len(embedded)}')
    for w in warnings:
        print('WARN:', w)
    print('Run html_audit.py --offline --single-file and browser tests before claiming offline readiness.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
