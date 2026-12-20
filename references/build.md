# Building and testing an interactive edition

## Fast path

Work from the skill folder. Use Python 3.9+ with no third-party dependencies. Create a fresh UTF-8 audience record outside the skill, and put only reviewed files in the release directory. For a smoke test with the fictional fixture:

```sh
python3 scripts/render.py examples/story.json demo.html
```

For a real build, pass the path to the creator's public JSON and a new output path ending in .html. Open the **generated** file. The template alone has no story. The output works offline in modern browsers. It includes chapter navigation, previous and next buttons, keyboard arrows, reduced motion, a counting note, optional interactions, replay, and a 1080 × 1350 PNG download. Clicking a public link requires a connection. The template has no network dependencies, tracking, automatic audio, or publishing step.

## Record contract

See [the sample](../examples/story.json). Use plain text. Unknown fields, duplicate keys, unsafe link schemes, invalid quiz answers and a private edition are rejected. Validation checks structure. Review the content yourself for privacy and accuracy.

| Field | What to provide |
|---|---|
| edition | Literal `public` after audience review. This marks share-safe content and grants no publishing permission. |
| period | Visible year or date range including any partial-year cutoff. |
| displayName | Optional approved alias. Omit for an anonymous cover. |
| coverage | Brief audience-safe explanation of actual sources, clock, time zone, counting method, qualifiers, and gaps. |
| takeaway | Self-contained line for the PNG. Keep under 90 characters when practical. Preserve any qualifiers and units. |
| chapters | Ordered nonempty array. Each needs a short title, a bright six-digit hex color for the dark background and a nonempty scenes array. |
| scenes | Each needs a unique stable lowercase id using letters, digits and hyphens, a short headline and body. Optional label, plus at most one feature below. IDs must be public slugs, never source IDs. |

Feature options for a scene:

- **link** — object with text and url. Verify the destination is public, current, and intended. Use HTTPS with no secrets or tracking parameters.
- **quiz** — question in the headline, context in the body, and a quiz object with choices (two to four distinct strings), correct (zero-based integer), and reveal (reason). The viewer can skip with Next. Count updates automatically.
- **days** — object keyed by local YYYY-MM-DD. Each value contains files (integer ≥ 0 or null) and highlight (safe summary or null). The date picker shows only included dates. Explain coverage in the scene. The renderer does not filter dates for you.

Keep headlines near 3–9 words and copy near 20–40 words. Use the first scene as the cover. The last scene gets Save recap and Replay. Supply a separate closing scene after a quiz. Use the creator’s language throughout. Localize the template's English controls, date labels, document language, status messages, and canvas text when needed.

## Art direction and extensions

Replace the sample's groove motif with a shape from the creator's work in both the SVG and canvas. A field recording can become a waveform, a design draft a stack of proofs, a route a timeline. Keep one type system and consistent controls. Use approved work at full size for at least one payoff when available. Put essential information in text.

For a chrome-inspired treatment, try a dark square grid with a multicolor cover, emerald mesh, blue rings, amber honeycomb, and an iridescent closing chapter. Assign colors by the actual story. An oversized outlined chapter number can sit behind a distinct reflective shape. Keep movement subtle and the text stable.

The template is a starter. For requested extras, work on a copy, extend the validator and UI together, and keep the original private sources away from the renderer. Preserve the single public data placeholder and render strings through textContent. For large assets, edit the small template and rebuild. Keep only rights-cleared assets. The default content security policy permits inline scripts and styles plus embedded images. If adding media, allow only the specific media sources required.

- **Charts and calendars** — display units, denominators, event basis, legend and accessible text. Support tap, focus and hover. Use comparable scales. Show unknown days separately from zeros. On a filter change restore the exact final values after any motion.
- **Media and 3D** — opt in to sound, provide visible play/pause and stop on exit or tab hide. Supply stills for reduced motion, incompatible transparent video, blocked media, and missing WebGL. Use licensed fonts and approved art. Start third-party embeds only with permission and disclose the network requirement.
- **Links and sharing** — link the first useful mention per scene. Keep links outside buttons. If publishing was requested, use the authorized destination. For a hosted edition, place Open Graph and large-image Twitter metadata early in the head with an absolute public 1200 × 630 preview URL. Verify both responses and the deployed edition. Keep local research out of the deployment.

## Before handoff

1. Reconcile all claims with the ledger. Test coverage boundaries, time zone changes, ties, duplicate exports, shared projects, and measured zero versus unknown. A removed project must disappear everywhere. Recalculate affected totals and label changed scope.
2. Inspect audience JSON, full HTML, rendered text on every scene and interaction, links, metadata, filenames, accessible names, quiz reveals, screenshots and downloads. Scan exclusions case-insensitively and inspect visual assets. Check for previous creator or example residue. Never embed hidden private copy.
3. Test at 1440 × 900 and 390 × 844. Inspect screenshots, overflow and contrast. Keep desktop scenes within the viewport and all phone controls reachable. Check start, previous, next, chapter jumps, keyboard focus, date picker, answers, skips, notes, save and replay. Check console errors, offline behavior and reduced motion. For custom media test blocked playback, still fallback, Safari where available and sound off.
4. Open the PNG independently. Check dimensions, legibility, qualifier retention, and margins. Recheck after changes to title length, language, chapter order, or color. Compare final text after animations with the approved record.
5. Give the creator the HTML, editable public JSON and requested exports. Report gaps and skipped tests accurately in a private note. Keep the public folder isolated from private evidence and never deploy the entire working directory.
