# Whiteboard Style Reference

Use this as the visual target for document-photo cleanup.

## Desired appearance

The result should resemble Adobe Scan's **Whiteboard** treatment rather than a simple grayscale or black-and-white threshold.

- Paper background: nearly pure white, with uneven lighting and paper shadows strongly suppressed.
- Printed text: dark, crisp, and high contrast without thick halos.
- Table borders: clearly visible and straight.
- Grey/blue table headers and other intentional fills: retained, not blown out to white.
- Blue/black pen handwriting and reviewer corrections: retained with natural colour and strong legibility.
- External desk/table/background: removed by page-boundary crop.
- Camera colour cast: neutralized.
- Overall look: a clean scan of the original physical page, not a digitally reconstructed document.

## Processing priorities

1. Preserve information.
2. Correct geometry.
3. Remove background/shadows.
4. Increase document contrast.
5. Preserve meaningful colour.
6. Sharpen modestly.

If whitening conflicts with preservation, preservation wins.

## Common failure modes to reject

- Handwritten blue ink becomes faint or disappears.
- Light-grey status pills or shaded cells disappear.
- Dark header bands become posterized or unreadable.
- Text gains heavy black outlines from over-sharpening.
- Corners are cut off by auto-crop.
- Curved page edges are over-warped.
- Residual black desk/background remains around the sheet.
- A filename contains `%20` or other URL encoding instead of normal spaces.
