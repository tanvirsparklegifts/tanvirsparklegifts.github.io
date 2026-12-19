# Accessibility, Consistency & Export Guide
## Icon consistency
- Preserve 128×128 viewBox and aspect ratio; never stretch non-proportionally.
- Use the original palette and test contrast on the actual background.
- Suggested minimum: 24 CSS px for UI icons; 48–96 px for feature illustrations.
- Check thin strokes at final display size.

## Accessibility
- Standalone icons include title and description metadata.
- If decorative beside equivalent text, hide the image from assistive technology in the host interface.
- If meaningful alone, provide an accessible name in the host UI too; SVG metadata alone is not sufficient.
- Never encode status using color alone.

## Infographic layouts
- Process: four sequential steps.
- Metrics: three metric cards with editable sample placeholders.
- Comparison: two-column criteria layout.
- Replace sample values; add source and reporting period for factual data. Avoid misleading scales.

## Export checklist
1. Open each SVG in a browser and a vector editor.
2. Check viewBox, clipping, stroke consistency and font rendering.
3. Confirm contrast against intended backgrounds.
4. Replace placeholders and fact-check claims.
5. Export PNG at target dimensions and inspect at 100%.
6. Keep editable SVG source with every export.
