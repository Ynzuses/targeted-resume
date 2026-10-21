# Layout, visual style and document delivery

## Set the design before composition

Read the selected audience workflow. Reuse suitable geometry from an approved prior document, while retaining only sections and visual elements that serve this reader. Track explicit user decisions such as right-aligned header information. Do not reset them through template replacement.

Start with the recipient's page size (A4/Letter); absent instructions, use the local convention. Practical starting points are 16–20 mm margins, 10–11 pt body text, 11–12 pt section headings and 18–22 pt name text, with consistent paragraph spacing. These are adjustable defaults, not rigid standards. Check actual font metrics and a full-size render; readability matters more than a nominal number. Body text predominantly below 9.5 pt needs review. Do not use 8–9 pt text to fit content while large areas remain empty.

Prefer a single readable text column, one body font family, consistent dates and a small number of weights/sizes. A restrained serif body is acceptable for a research CV if glyphs and extraction work. Use installed, embeddable fonts with correct scientific and language glyphs. English body text is normally left-aligned; justification can create large word gaps. Chinese paragraphs may justify if visually even. Dates/header blocks can align right without justifying the body. Respect an explicit user choice unless a demonstrated issue warrants an explained revision.

## Restrained style presets

White background; body `#222222`; secondary text `#4A4A4A`. Use at most one accent, normally for headings and a thin rule. Ordinary bullets remain dark. Pick once, then preserve across the application package. No default bright Office-blue theme, coloured banner/skill-chip combination, decorative icon rows, gradients or skill bars.

| Preset | Heading/accent | Rule (non-text) | Default use |
| --- | --- | --- | --- |
| Graphite | `#30383B` | `#B8BEBD` | Research CV; quiet neutral hierarchy |
| Forest | `#2D5148` | `#B5C2BD` | Company resume when no style is approved |
| Ink | `#314653` | `#B8C0C6` | Alternative cool neutral |
| Plum | `#554652` | `#C6BBC3` | Alternative muted warm accent |

All text colours should meet at least 4.5:1 contrast against their background; rules are not text. Verify custom colours. Never use colour alone to communicate role, date, hierarchy or proficiency. Check grayscale readability. An approved existing style or required institutional template overrides these defaults.

Do not randomise fonts/colours for each recipient or promise that a palette conceals AI use. Specific, truthful writing and careful typography create credibility. Individuality can come from measured spacing, title hierarchy and one chosen accent without departing from academic/professional conventions.

## Pagination and whitespace

Compose a continuous document before adding page breaks. Inspect paragraph/page settings and table row behaviour when unexpected gaps appear:

1. Remove accidental hard page breaks and blank paragraphs; inspect `page_break_before`, `keep_with_next`, `keep_together`, widow/orphan control, table row non-splitting and oversized cells.
2. Keep section headings with the first content lines. Do not chain every bullet or every paragraph of a long project together.
3. Let long entries flow at logical bullet/paragraph boundaries. A continuation label is preferable to stranding the lower third of the previous page merely to keep a whole project together.
4. Edit repetition and excessive methods detail, then adjust normal spacing, type size and margins modestly. Do not fill with empty sections, inflated achievements or decorative bands. Do not reduce type first.
5. If both pages are sparse with small text, restore readable typography and reflow; then assess whether one or two pages best serves the content. If only the final page is shorter, that may be entirely appropriate.

Calculate bottom gap from the last **body** text to the usable body area's bottom, excluding footer/page numbers; a footer must not disguise an empty page. The checker flags non-final gaps over 22% of the body height and final-page gaps over 33% for review. These are heuristics, not mandatory fill targets. Record a reason for intentional gaps; do not inflate content to pass. Text geometry ignores images/tables as visual areas, so inspect the rendered document before deciding what to change.

## Export from the approved master

- Record the approved editable source, content version and translation relationship. If the user reviewed Word, the reviewed DOCX governs layout.
- Export that DOCX with Word or a compatible office renderer, then verify the result. If the renderer fails, report that limitation; do not silently rebuild a different document from Markdown/ReportLab and call it an export.
- Alternative typesetting may be useful, but it is a new layout candidate needing comparison and the workflow's normal review. Existing authorization may allow making that candidate; it does not make old visual approval apply to it.
- Verify that the PDF contains all approved text and no stale/rejected text, comments, tracked revisions, placeholders, wrong target names or broken links. Check relevant headers, tables and footers as well as main paragraphs.
- Render **every page of the exact final PDF** at readable resolution. Inspect a whole-page view for density and balance, and full size for fonts, scientific characters, italics, dates, hanging bullets, clipping, broken tables, orphan headings and reading order. Re-render after any layout/export change.
- Run the checker; inspect text extraction and links. An automated pass only covers observable checks. Record source/export hashes, renderer, page count and actual visual-review status. If unavailable, mark that check unverified.
- Use a concise attachment filename such as `GivenName_FamilyName_CV.pdf` or a role-specific variant. Keep approval labels and internal notes out of the attachment name/content. Never overwrite a sent artifact without explicit authorization.

## Checker usage and limits

`scripts/validate_resume_artifacts.py` preserves the existing PDF, `--require`, `--forbid`, `--max-bytes` and `--max-pages` interface. `--purpose company` defaults to a one-page cap; `--purpose research` flags more than two pages for review unless an explicit maximum is set. Neither default overrides the recipient's requirements or an established career-stage decision.

PyMuPDF enables geometry/font checks. `--layout required` fails if unavailable; `auto` reports incomplete review instead of a full pass; `skip` is an explicit text-only check. pypdf or pdftotext can provide text fallback. Use an existing approved environment; do not install into a shared environment without its authorization.

The report includes page body-bottom/gap and small-text fractions without dumping contact details. `--header-band` and `--footer-band` are exclusion strips in PDF points (default 36 each); confirm that they match the actual document. Adjust them for real headers/footers, never to hide body text. Threshold flags are configurable for documented layout decisions. Exit codes: 0 = requested automated checks passed, 1 = constraint failure or review finding, 2 = inspection/argument error. Visual approval is always a separate step.
