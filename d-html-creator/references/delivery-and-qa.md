# Packaging, verification, and delivery

## Delivery decision

**Standalone HTML preferred** when one file is readable, performant, maintainable and self-contained. Inline local CSS/JS and appropriately compressed images. Keep media sizes reasonable; huge videos, large image galleries and multiple complex dependencies often merit an assets folder.

**ZIP site bundle** when warranted: `index.html`, assets, local CSS/JS, any local data files, and a short `README.md`. Use portable relative paths. No server-dependent routes if `file://` opening is promised. Avoid using `fetch('data.json')` from a local file context unless tested, as local CORS/file restrictions vary; embed small data or supply a server launch instruction for multi-file web apps.

**Live deployment** only on explicit request and with an available supported deployment workflow. Do not assume an uploaded HTML file becomes a published URL.

## Local helper tools

From the skill directory:

```bash
# Audit an HTML file or site's index, including external dependencies.
python scripts/html_audit.py /path/to/index.html --offline --require-viewport

# Optional checks when both theme and reduced-motion support are required.
python scripts/html_audit.py /path/to/index.html --offline --require-viewport --require-themes --require-reduced-motion

# Convert local relative stylesheets, JS and image references into one file.
python scripts/bundle_site.py /path/to/site/index.html -o /path/to/standalone.html

# Audit bundled result.
python scripts/html_audit.py /path/to/standalone.html --offline --require-viewport
```

The bundler uses Python's BeautifulSoup package (`bs4`) and the standard library. It handles local stylesheet and JavaScript links, and standard `src`, `poster` and basic `srcset` media. It intentionally does not rewrite CSS `url(...)` assets, JavaScript imports, runtime HTTP calls, `<iframe>`, service workers or complex build tool paths. Verify these separately. When bundling unsupported dependencies, choose the local asset-folder ZIP instead. Never claim "100% offline" solely because the static audit passes.

## QA gate

1. **Content:** Required sections present; excluded sections absent; content language correct; approved Gujarati originals used; translated Gujarati follows SMVS style when requested; all quantities and statuses traceable.
2. **Technical:** HTML loads without errors; scripts work; external runtime dependencies absent if offline; no lost media; no dead buttons; links and anchor navigation valid; no sensitive tokens in delivered code.
3. **Visual:** Inspect at least desktop 1440×900, mobile 390×844, and the intended presentation resolution when relevant. Screenshots of opening, densest data view, chart, hierarchy/workflow, and closing/other sections as appropriate. No unwanted clipping, overlay, text overflow or missing glyphs.
4. **Interaction:** Mouse/touch/keyboard, focus, tabs, tooltips, filters, presentation keys, play/pause, language and light/dark switches if implemented. Test behavior, not just appearance.
5. **Accessibility:** Visible focus ring, image alt, sufficient contrast, correct form labels/ARIA, reduced-motion handling, readable content without JavaScript where feasible, print styles when relevant.
6. **Numerics:** Label units, dates, denominators and source timestamp; statuses never silently inferred; no fictional metrics, misrepresented images or false "live" updates.
7. **Packaging:** Double-check actual exact output paths exist and can open; if ZIP, test extracted directory rather than original work folder. Keep user instructions short.

If browser automation is available, a minimal Playwright smoke test may look like:

```python
from pathlib import Path
from playwright.sync_api import sync_playwright
url = Path('/absolute/path/index.html').resolve().as_uri()
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for width, height in [(1440, 900), (390, 844)]:
        page = browser.new_page(viewport={'width': width, 'height': height})
        errors = []
        page.on('pageerror', lambda exc: errors.append(str(exc)))
        page.goto(url, wait_until='load')
        page.screenshot(path=f'/tmp/html_{width}.png', full_page=True)
        assert not errors, errors
        # Test the actual controls delivered: do not assume a universal selector.
        page.close()
    browser.close()
```

If Playwright/browser binaries are unavailable, run static audit and inspect the HTML's logic, explicitly noting the limitations. Never report a test as passed unless actually executed.

## Handoff

Deliver the generated `.html` or `.zip` link. Explain how to open offline, how to navigate/present, whether both modes/languages were actually implemented, what is source-verified vs illustrative, as-of date if content is a snapshot, and any unresolved data or visual gaps. A screenshot is optional but should be captured from the actual rendered HTML—not a fabricated mockup presented as the finished UI.
