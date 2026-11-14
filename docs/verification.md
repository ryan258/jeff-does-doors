# Verification and remaining acceptance

## Commercial brand kit, mobile header wrapping, and agent cleanup — November 14, 2026

Added the proposed commercial brand and marketing kit in `docs/brand/`, mobile header wrapping rules in `assets/scss/_accessibility.scss`, and cleaned agent configuration files.

Observations and checks:

- **Brand and marketing kit**: Complete owner review deliverables placed in `docs/brand/`: 7-page printable brand book PDF (`jeff-does-doors-brand-book.pdf`), owner review sheet (`jeff-review-sheet.pdf`), Python build script (`build-brand-book.py`), editable HTML/CSS collateral proofs (`collateral.html`, `collateral.css`), vector SVG and transparent PNG logo exports across five variants (light, dark, black, white, roundel), local fonts with open-source licenses (Jost, Newsreader), positioning and voice guidelines (`positioning-and-voice.md`), market SWOT analysis (`swot.md`), 90-day marketing plan (`marketing-plan.md`), and marketing copy kit (`copy-kit.md`). The brand book build script runs independently and does not affect the Hugo site build pipeline.
- **Mobile header wrapping & navigation preservation**: Updated `assets/scss/_accessibility.scss` with two responsive breakpoints:
  - At or below 1100px: `.site-header__brand-group` takes `flex: 1 1 0; min-width: 0;` and `.brand__copy` applies `overflow-wrap: anywhere;`, while `.site-header__mobile-nav` remains `flex: 0 0 auto;`. This ensures a longer brand headline wraps cleanly without pushing the mobile navigation button off-screen.
  - At or below 760px on inner pages (`.page:not(.page--home)`): the header takes relative positioning and `flex-wrap: wrap; row-gap: 8px;`, with `.page-hero` top padding reset to `0` so content flows naturally beneath the wrapped mobile header.
- **Agent configuration & GitNexus retirement**: Deleted obsolete `.claude/skills/gitnexus-*` skill files and removed GitNexus MCP/CLI references from `AGENTS.md` and `CLAUDE.md`. Replaced with explicit instructions to trace affected imports, callers, routes, templates, and focused tests using native repository searches and source reads.
- **Local deterministic gates**: `git diff --check` reported zero whitespace errors. `python3 scripts/feature_docs.py --check` passed with no discrepancies. No submodules exist in this repository (`git submodule status` returned empty and `.gitmodules` is absent).
- **Pending verification**: Automated test suites and staging checks remain owner-run via `bash scripts/verify-local.sh`. Full device testing of the brand collateral and physical print checks remain owner tasks.

Owner verification command: `bash scripts/verify-local.sh`. Local changes are bundled into logically grouped commits per Ryan's explicit delegation. No push, deployment, or publication performed.

## Enquiry through aftercare guide expansion — October 13, 2026

Added eight contractor partials, guide fixtures and contracts, task links, namespaced responsive styles, and wrapper allowlist entries. The guide now renders 42 specimens, including 32 contractor components. These eight have guide placements only; the existing 24 visitor placements retain their independent copy.

The existing GitNexus index returned `UNKNOWN` for the guide, catalogue dataset, wrapper and stylesheets, with no callers or processes resolved. Source inspection confirmed the catalogue renderer, shared stylesheet imports and wrapper call sites across the 12 visitor routes. These empty graph results were not treated as a low-risk finding. The recorded installed GitNexus runner was used after the default launcher tried to provision a package manager outside the sandbox; no re-indexing was performed.

Local Hugo staging compilation succeeded with the actual profile and staging configuration. Browser inspection confirmed 42 rendered specimens, 32 contractor entries, and all eight new task-link destinations. At an emulated 320px viewport, the page width was 320px, all eight preview containers stayed within the viewport, and there were no duplicate IDs. The estimate's 620px table remained inside its 210px scroll region. At 1440px the page width was 1440px. Visual spot checks inspected the enquiry summary at 320px and disruption plan at 1440px. All three product-care disclosures began closed.

No tests were executed, as requested. Eight regression cases were authored in `tests/test_contractor_expansion.py` for owner execution: searchable live specimens, hostile nested text, empty states, repeated IDs and references, estimate table semantics, native care/payment structure, action-pair omission/subpaths, and shared-wrapper reuse. Compilation and these browser observations do not establish keyboard, screen-reader, real-device, no-JavaScript, forced-colors, or business acceptance for the additions.

Owner verification remains `bash scripts/verify-local.sh`. Changes remain local and uncommitted; no staging, push, deployment, or publication was performed.

## Project brief and survey keyboard/zoom follow-up — October 13, 2026

Local browser review of the current single-page brief at `/#brief` and survey at `/survey/`, using disposable entries and native Chrome zoom. Chrome's control confirmed 200% (960×451 CSS pixels, devicePixelRatio 2) and 400% (480×225, ratio 4). This extends the paperwork-component pass below; it is not a full accessibility acceptance result.

Corrections made:

- Brief preparation previously used nearest-edge scrolling on a result taller than the viewport. At 200% this could leave the result title above the viewport. It now aligns the result start; the title was visible after preparation at both zoom levels.
- Survey preparation focused the entire long packet, leaving its heading above the viewport at 400%. It now focuses and reveals the packet heading, with a visible outline; observed at both zoom levels.
- Invalid survey preparation left focus on the action while the error was several screens above it. Explicit prepare/export/download/copy/print validation failures now focus and reveal the status message. Import failures use the same visible status treatment. Typing and unit-conversion feedback do not move focus. The invalid-prepare recovery path was exercised at 400%; the other error-action branches have authored, unexecuted regression coverage, rather than individual browser acceptance.

Observed browser coverage:

- Empty brief submission at 200% returned focus to the required town field. Disposable town and opening text produced a local draft.
- At 400%, Enter opened and closed the optional-details disclosure. Selecting target-date timing exposed the date field; Tab reached it, its full control and focus outline were visible, and native Tab traversed the remaining optional fields and result actions. Closing the disclosure removed its fields from the Tab path. Date entry itself was not exercised.
- From the prepared brief, Tab reached Copy brief and then Download brief. Shift+Tab from Copy returned to Prepare. Chrome reported the brief text download complete.
- Native Tab traversed the survey field groups and action row into the footer at 400%. Shift+Tab from the focused packet heading returned to New opening. The New opening confirmation was opened and dismissed with Escape; no reset was accepted.
- An invalid survey width showed a focused, fully visible error at 400%. Tab from that message reached the first job field. Correcting the width to `36 1/2` and selecting millimetres yielded `927.1`; preparation then focused the visible packet heading.
- Chrome reported both survey JSON and text downloads complete. This confirms downloads, not file-content or re-import acceptance.
- No page-wide horizontal overflow was found in the observed brief and survey states at 200%/400%. Expanded brief controls were also checked at 400%. These measurements do not establish all longer-content or device combinations.

The staging build compiled 26 pages with warnings treated as failures. Focused source and generated-artifact audits returned zero issues; JavaScript syntax, generated feature documentation and diff whitespace checks passed. Automated suites were not run. Regression cases were authored for survey heading focus, explicit action/import-error focus with field preservation, and unit-conversion errors without focus theft. Run `bash scripts/verify-local.sh` locally and retain the output with the revision checked.

Repeatable manual checks: prepare each workflow at 200%/400% and confirm its title is visible; submit an invalid survey measurement and confirm the error is visible, correct it and prepare again; traverse the brief's open/closed optional fields and survey action row in both directions. Repeat with intended assistive technology and longer entries.

Not verified here: screen-reader announcements, other browsers, real devices, reduced motion, forced colors, no-JavaScript operation, the feature-gated brief wizard, device save/restore, imported packet replacement, clipboard contents, print preview/output, or online delivery. Device saving stayed off, native zoom was restored to 100%, and nothing was pushed or deployed.

## Homepage concept spread ("The next opening") — October 13, 2026

Visual and markup review of the `#next-openings` section on the homepage across desktop, 390px, and 320px viewports. The section sits between `#styles` and `#catalog`, and renders four uncropped 3:2 architectural door concepts with responsive WebP variants (480w, 960w, 1536w).

Observed checks:
- Section has `aria-labelledby="next-openings-title"` and `aria-describedby="next-openings-disclosure"`.
- Each figure has an explicit numbered index, movement/material badge, heading, description, visible AI concept disclosure tag, and full-image direct link with accessible `aria-label`.
- Direct image links open the full 1536px WebP asset directly; no lightbox script or JavaScript required.
- Staging build compiled cleanly with `next_openings.json` registered in `data/publishing.json`.
- Four owner-run regressions in `tests/test_next_openings.py` cover section placement with gallery disabled, accessible labels/disclosures, subpath URL resolution, and publication inventory coverage. Run `bash scripts/verify-local.sh` for the complete local test run.

## Keyboard and native browser zoom — October 13, 2026

Checked all six project-paperwork specimens and their six visitor placements in Chrome using native browser zoom, confirmed by Chrome’s own zoom control and page metrics. The 100% baseline was 1920 CSS pixels wide with devicePixelRatio 1; 200% produced 960 CSS pixels with ratio 2, and 400% produced 480 CSS pixels with ratio 4. Usable height varied with browser chrome (approximately 451px at 200% and 225–239px at 400%). These were real browser zoom checks, distinct from the earlier viewport and root-font-size simulations.

Two issues were corrected:

- At 400%, the fixed Message bar overlapped the bottom of the focused document link. At or below 700px width and 480px height, the bar now follows the footer in normal flow. At taller phone sizes it remains fixed, with root scroll padding reserved for focused content.
- The two new tables squeezed status labels into broken words at 200%. Their final columns now have a 9rem minimum width, keeping labels such as “Unassigned” and “Scope discussion” readable while retaining contained horizontal scrolling.

Observed after correction:

- All six guide specimens and all six placements fit at 200% and 400% without page-wide horizontal overflow or clipped non-table headings, text or actions. The tables intentionally retain their own horizontal scroll regions.
- Tab from each guide heading reaches the next real control: usage disclosure for static records/access prompts, a scroll region for either table, and the survey link for the document register. All six usage disclosures opened with Enter; Tab reached each placement link, and Enter opened its intended page section.
- Both guide tables accepted ArrowRight and allowed Tab onward to the usage disclosure and Shift+Tab back to the region. Both visitor tables accepted keyboard focus and ArrowRight, and Tab exited to the following page links. No keyboard trap was observed.
- The visitor document link showed its full focus outline at 400% after the fix; Enter opened the existing survey. At an additional 390×844 viewport check, the bar remained fixed and focused document links in both guide and FAQ cleared it.
- At 390×480 the bar was static with no reserved body padding; at 390×481 it was fixed with 88px root scroll clearance. Native Chrome zoom was restored to 100% and the temporary viewport override was cleared after inspection.
- The final Hugo staging build compiled 26 pages with warnings treated as failures. Focused source/output audits returned zero issues; generated feature documentation and diff whitespace checks passed.

Repeatable manual regression coverage (automated suites do not establish these behaviors):

1. At 200% and 400% native zoom, visit the six guide specimens and follow their placement links by keyboard. Expect readable text, visible focus and no page-wide horizontal scrolling.
2. For responsibility and material tables in both contexts, Tab into the region, use left/right arrows, and Tab/Shift+Tab out and back. Expect contained scrolling and no focus trap.
3. At a viewport at or below 700×480, focus the document-register survey link. Expect the Message bar in normal flow and the entire focus outline visible. At 390×844, expect the bar fixed with focused links above it. Also inspect the 480px height boundary and the ordinary footer/contact path after changing the sticky-call-bar feature.
4. Verify the two table status columns wrap between words; repeat with longer product/status text before reusing these patterns.

This pass changes CSS only, alongside documentation. Automated tests were not run. Screen-reader, real-device, other-browser, reduced-motion and the wider brief/survey workflow acceptance remain separate. Local commit authorization does not include pushing or deployment.

## Final expansion review and local commit scope — October 13, 2026

Reviewed the six new partials, shared styling, guide data, page wrapper, six visitor placements, regression fixtures, documentation and Git state. No functional blocker was found in that bounded review. One regression weakness was corrected: the nested-text escaping assertion previously searched the entire guide, where the escaped example JSON could mask unsafe specimen rendering. Each of the six repeated specimens now receives hostile nested text and has its actual preview checked independently for escaped text and absence of executable tags. These strengthened cases have not been executed by the agent.

A fresh staging compilation produced 26 pages under `/subpath/` with warnings treated as failures. Focused source and generated-artifact audits returned zero issues, and changed Python files parsed successfully. The six visitor placements were rechecked at 320px: no page overflow, duplicate IDs, unresolved heading/hint references, unexpected form controls or clipped non-table content were found. The FAQ document register received a fresh visual spot check. The integration record below contains the earlier desktop and keyboard observations for that revision.

The local commit groups are reusable components and guide coverage; visitor integration and its coverage; then reconciled documentation. Automated suite execution remains owner-run with `bash scripts/verify-local.sh`. No submodules or tracked Git links are present. Push, deployment and publication are outside this batch.

## Project-paperwork visitor integration — October 13, 2026

All 24 contractor components now have placements across 12 visitor routes; the living guide retains 34 specimens. The six additions appear on installation, replacement, hardware, adjustments, Contact, and FAQ. Page-specific copy remains independent of guide fixtures, and actual work, orders, visits and acceptance remain unconfirmed.

Observed checks for this integration:

- Hugo 0.166.0 Extended compiled 26 pages with `--panicOnWarning` under `/subpath/`. Focused staging source and generated-artifact audits returned zero issues.
- Chrome emulation at 320px showed document width equal to viewport width on all six changed visitor routes. All six received visual spot checks, with no clipped new headings, record text or actions outside the intentional table scroll areas. Installation and Contact also received visual checks at 1440px, with no page overflow.
- Both new tables retained contained scroll regions (286px viewport, 620px table), and ArrowRight moved each 40px while focused. Status labels and record facts stack on narrow screens; Contact access areas become one column and FAQ document statuses wrap below the description.
- The guide rendered 24 actual-placement links, including the six new destinations, without duplicate IDs. Generated feature documentation, changed Python syntax and diff whitespace checks passed. GitNexus change analysis reported low risk with no partial/truncated result; source and browser review supplement its limited Hugo caller coverage.
- Regression coverage now expects all 24 placements and guide links, preserves service placements without catalogue data, and checks read-only records, keyboard table regions, form-first ordering and the real survey link. Tests were authored, not executed by the agent. Run `bash scripts/verify-local.sh` for the current revision.

The integration reuses the shared responsive component styles and adds no scripts or persistence. These observations do not establish real-device, browser-zoom, no-JavaScript or assistive-technology acceptance. Local review and commit authorization do not include pushing or deployment.

## Earlier component inventory expansion — October 13, 2026

Ryan refreshed GitNexus before this pass. The index matched `f2c5df1` (224 files, 1,017 nodes, 2,220 edges, 36 processes). The existing 28-specimen catalogue received a source and mobile browser review; no blocker was found in that bounded review. The expansion adds six read-only project-paperwork patterns, bringing the guide to 34 specimens and 24 contractor components. At that stage, visitor integration covered 18 components across 12 routes; the later integration described above brings it to all 24.

The new owner-run cases cover repeated IDs, escaping, caption/header/hint semantics, read-only states, real document links and omitted actions, and reuse through the existing page wrapper without new scripts. The agent has not run the automated tests. Earlier passing results below apply only to the revisions described.

Observed checks for the expansion:

- Hugo 0.166.0 Extended compiled 26 pages with `--panicOnWarning` at a `/subpath/` base URL. Staging source and generated-artifact audits returned zero issues.
- The browser rendered all 34 specimens without duplicate IDs at 390px. All six new previews had no out-of-viewport text or controls at 320px, excluding their intentional table scroll regions. The document-register mobile layout and site-access desktop layout received visual spot checks; document width matched the viewport at 320px, 390px and 1440px.
- ArrowRight moved the focused material table's horizontal scroll position. Searching “responsibility matrix” returned that specimen; reset restored all 34 entries and returned focus to search.
- Generated feature documentation, diff whitespace and changed Python syntax checks passed. Real device, browser zoom, no-JavaScript and assistive-technology acceptance remain separate.

## Earlier source review — October 13, 2026

The component library and site integration are implemented: 28 guide specimens, 18 contractor components across 12 visitor routes, mobile layout refinements, a sitewide character-copy pass and three native-disclosure Easter eggs. The final source review corrected FAQ clearance/delivery drift, aligned FAQ answer-source validation with rendering and regenerated the feature menu from corrected documentation text.

Evidence for this change set:

- Source review covered tracked changes and new components, scripts, datasets and regression files. GitNexus impact analysis was paired with direct source inspection where Hugo/data references or new files were unresolved. Graph results are not a substitute for runtime validation; the index was not rebuilt.
- The final local staging compilation passed with Hugo 0.166.0 Extended and `--panicOnWarning`, producing 26 pages under a `/subpath/` base URL. The staging source audit and generated-artifact audit each returned zero issues. Generated feature documentation matched its source, changed Python files parsed, and `git diff --check` passed. These are build/static checks, not execution of the automated suites or the full release command.
- The October 12 Chrome pass inspected all 12 integrated visitor routes at 320px for document width and clipped content, with visual spot checks at 320px or 390px and selected tablet/desktop checks. Home/Gallery choices, menu scrolling, contained comparison scrolling and the optional notes received bounded keyboard checks. The detailed observations are in [the component guide](component-library.md).
- A 200% root-font-size simulation was checked on the homepage. This is not full browser zoom, a real-device check or screen-reader acceptance.
- Ryan reported nine Python component-library tests and nine JavaScript choice tests passing before visitor integration. The later integration, copy, Easter-egg and review-fix coverage has been authored but not executed by the agent. The current complete suite is pending.
- No submodules or tracked Git links were found. Local commit authorization does not include a push or deployment.

## Historical owner results — October 3, 2026

**Owner-run automated verification passed after two corrections:** deprecated Hugo `site.Data` references were replaced with `hugo.Data`, and the search-ranking fixture was updated to query its barn-door title.

- Ryan’s full run passed all 24 Python tests, including the production-release fixtures.
- That run passed 46 of 47 Node tests; the sole failure was the stale search-ranking fixture. After its correction, Ryan’s targeted rerun passed both tests in `tests/brief-core.test.cjs`. All 47 Node cases therefore have passing evidence across these runs; this is not a claim of a subsequent single full-suite run.
- The follow-up command completed the feature-documentation check, staging source/generated-artifact audit, and `git diff --check` successfully.
- The staging receipt records `passed`, zero issues, Hugo 0.166.0, and `checkedAt: 2026-10-04T00:14:35.224206+00:00` (October 3 locally). It names revision `e84ddd97bebc67154a0bb255e27fa86dbcad2b86` with `workingTreeDirty: true`, covering the uncommitted corrections through its source hashes.

Codex read Ryan’s terminal results and the generated report; it did not run tests, builds or GitNexus analysis. Documentation-only status updates followed the successful checks. Browser, physical-device, professional field and live-provider acceptance remain separate.

## Current owner-run command

Run the complete verification against the current working tree, and retain which revision and local changes were checked:

```sh
bash scripts/verify-local.sh
```

Requires Hugo Extended 0.166.0, Node 22 (including `node:sqlite`), and the Python dependencies in `requirements.txt`. The script chooses `.venv/bin/python` when present and explains dependency setup if unavailable. It runs Python and Node regressions, checks the feature documentation, performs the temporary subpath staging build/audit, and checks diff whitespace. It does not deploy, send inquiries, call live providers or rebuild GitNexus. Tests create disposable Git repositories and synthetic approvals only inside temporary fixtures.

Existing foundation coverage includes rendered inquiry choices against the shared schema, every supported barn-door option, local runtime service IDs against the catalog, starting-point/date persistence, storage readback, receipt idempotency, immutable retry behavior, survey parsing/import/arithmetic, operator query boundaries, clean production provenance and output manifest hashes. UI mocks and generated markup checks are not real-browser evidence.

The new component tests add catalogue filtering and clipboard fallback, choice isolation and restored selection, escaped text, repeated-instance IDs, route placement, feature suppression, subpaths, source inventory and native-disclosure placement. Review-fix cases cover the shared FAQ guidance and delivery modes. These are authored expectations until the owner runs them.

The staging report is `/tmp/jeff-does-doors-preview-report.json`; this temporary file can be overwritten by a later run. A production build should remain blocked in the current real checkout: contacts, coverage, source approvals and production URL are unresolved. Creating local commits does not resolve those publication requirements.

## Browser and field acceptance

- At narrow/mobile widths, the hero text/action appears before the image; no horizontal page overflow. FAQ jump label remains readable; the comparison region scrolls with keyboard focus.
- At 200%/400% zoom and with reduced motion, traverse navigation, brief optional fields, errors and results. Confirm announcements and focus with the intended screen reader.
- Exercise every brief choice, optional target date, restore/delete and denied storage. Confirm starting point and date in exported and received versions when online sending is deliberately configured.
- Verify direct email/SMS recipients and text on actual devices. Long messages must instruct copying/pasting rather than silently lose part of the message. A handoff is not a receipt.
- Survey: enter an inch fraction, convert to millimetres and back, change weight units, leave dimensions unknown, and record an insufficient width/headroom/capacity. No case should imply installation approval.
- Survey: export JSON, change fields, import the saved file, reject a malformed/oversized file, cancel replacement, and change fields while a file loads. Current work must remain when an import is rejected.
- Survey: save/restore/delete, start another opening, expire storage, deny clipboard/storage, download text and print. Check that print contains the packet rather than the form/navigation. Device copy and downloaded copies have separate lifetimes.
- Survey: complete one real opening with a professional using the actual manual. Check datum meanings, dimensions, materials/scope, unresolved checks and customer handover needs.
- Guide and choices: search/filter/reset, direct specimen links, clipboard denial, arrow-key selection and independent instances. Verify checked radio, displayed panel, status text and focus agree.
- Easter eggs: all three start closed, open/close from the keyboard, keep focus on their summaries and remain outside forms and error recovery.
- No JavaScript: navigation and content remain readable; choice controls and guide filters stay hidden while all option panels/specimens remain visible. Native disclosures and checkboxes remain usable. Brief/survey enhancements explain their JavaScript requirement.

## Provider and release acceptance

The existing GitHub Pages workflow deploys staging on authorized pushes to `main` or manual dispatch. The separate PR workflow validates with read-only permissions. Repository configuration is not proof that either workflow has run remotely.

Cloudflare Functions/D1/Turnstile/Email acceptance remains separate. Exercise confirmed receipt, lost acknowledgment, wrong identity, notification failure/recovery, lead status changes and retention against explicitly selected test resources. Verify actual HTTP headers on the chosen host; `_headers` is a Cloudflare mechanism and does not configure GitHub Pages headers.

After explicit release authorization, review pending sources and real business evidence, commit the intended revision, build with the production release gate and deploy the exact audited output. Source/output SHA-256 maps identify bytes; they do not constitute signatures or proof of hosting, delivery, accessibility conformance or physical installation suitability.
