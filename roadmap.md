# Jeff Does Doors roadmap

Current implementation details and the complete findings-to-solutions list live in [improvement status](docs/improvement-status.md). Validation instructions live in [verification](docs/verification.md). This roadmap does not treat local code as accepted business behavior.

## Implemented — enquiry through aftercare component expansion

- Eight reusable guide additions: enquiry summary, site observations, permission tracker, disruption plan, estimate breakdown, payment milestones, removal/reuse plan, and product care guide.
- The living guide now renders 42 specimens: 32 contractor components, six shared patterns, and four foundations. Each addition has searchable fictional character copy, a data contract, usage snippet, and direct task link.
- Native care disclosures, a labelled estimate scroll region, visible unresolved states, and responsive layouts. No new JavaScript or data-delivery workflow.
- Shared wrapper support for future reuse; these eight currently have guide placements only. Twenty-four earlier components remain placed across twelve visitor routes.
- Regression coverage authored in `tests/test_contractor_expansion.py`; no tests run by the agent. Local staging compilation succeeded. Owner verification remains pending.

## Implemented foundation

- Barn-door website with four proposed services, illustrative media and explicit review mode.
- Shared inquiry contract, target-date/starting-point capture, optional device draft recovery and optional receipt-based Cloudflare intake.
- Product-specific measurement guidance, clearer comparisons and delivery-mode copy.
- Single-opening survey and job packet with editable file export/import, dimensions, hardware references, scope, materials, installation checks and handover.
- Bounded operator CLI, PR validation, source/output hash receipts, warning failures and clean production source requirements.

The October 3 owner-run checks cover that earlier foundation; they are historical evidence, not a pass for the October 12 changes.

## Implemented — October 12 component and character pass

- Review-only living style guide with 28 specimens: 18 contractor components, six shared patterns and four foundations; searchable examples, usage snippets and links to real placements.
- All 18 contractor components integrated across 12 visitor routes, with page copy independent of guide fixtures and registered for publication review.
- Responsive component styling, a text-first mobile hero, wrapping headers and an opaque mobile menu. Bounded Chrome viewport and keyboard checks are recorded in the component guide.
- Shorter, more varied Jeff/Doreen/Lenny copy and three optional native-disclosure Easter eggs on Home, Gallery and About.
- Review corrections reconnect FAQ clearances to product-specific guidance, align delivery help with configuration, validate those FAQ sources and correct the generated feature-menu description.

The source review and local staging compilation are complete. Current automated regressions are authored but remain owner-run; prior component-only results predate visitor integration. Local commits do not authorize a push or deployment.

## Implemented — October 13 inventory expansion

- Six project-paperwork patterns: decision register, responsibility matrix, site-access plan, material schedule, punch list and document register.
- The guide now has 34 specimens, including 24 contractor components. All 24 now appear across 12 visitor routes. The additions cover the four service pages, Contact, and FAQ with independent page-specific copy.
- Native read-only markup, explicit example/status text, real resource links and contained comparison tables; no new scripts or persistence.
- Authored coverage for repeated instances, escaped content, document-link omissions, table semantics, page-wrapper reuse, all 24 placements, read-only states and form-first ordering. Automated execution remains owner-run.
- The six changed visitor pages received 320px visual checks; installation and Contact also received 1440px checks. The existing stacked records and contained table scrolling fit the new content without a separate page stylesheet.

## Implemented — brief and survey keyboard and high-zoom focus

- Brief preparation scrolls to start of draft result, keeping title visible at 200%/400% zoom.
- Survey preparation reveals and focuses `#survey-result-title` heading with visible outline rather than oversized result container.
- Explicit survey packet actions (prepare, download, copy, print) and import errors focus and reveal status message while preserving current field values.
- Authored UI regression tests in `tests/survey-ui.test.cjs` covering result focus, action error handling, and unit-conversion behavior without focus theft.

## Implemented — homepage concept spread ("The next opening")

- Four architectural concept studies on Home: sculpted oak slider, amber reeded glass panels, folding walnut screen, and terrazzo-inspired pivot.
- Uncropped 3:2 layout with 480w, 960w, and 1536w responsive WebP variants, explicit dimensions, and native full-image links without lightbox or JavaScript dependencies.
- Clear AI concept disclosures in section header, figure captions, links, and image alt text; excluded from completed work or product claims.
- Integrated into publication source policy via `data/publishing.json`.
- Authored regressions in `tests/test_next_openings.py` covering placement with gallery disabled, accessible labels/disclosures, subpath URLs, and publication inventory. Execution remains owner-run.

## Implemented — commercial brand and marketing kit (owner review)

- Proposed commercial direction compiled in `docs/brand/`: 7-page printable brand book PDF (`jeff-does-doors-brand-book.pdf`) and build script (`build-brand-book.py`).
- Positioning and voice guide (`positioning-and-voice.md`) establishing interior sliding barn-door focus, campaign line “A sliding door that fits the room”, and primary CTA “Tell Jeff about your door”.
- Visual identity standards (`visual-identity.md`) with 5 logo variants (light, dark, black, white, roundel) in vector SVG and transparent PNG, typography pairing (Jost and Newsreader), and sRGB palette.
- Editable HTML/CSS collateral proofs (`collateral.html`, `collateral.css`) for business cards, project handout, social feed/story, estimate cover, and vehicle/signage panels.
- Market landscape and SWOT analysis (`swot.md`) with 12 prioritized findings and 4 strategic go/no-go decisions.
- 90-day marketing plan (`marketing-plan.md`) with campaign phases, lead-handling priorities, channel matrix, and performance template (`campaign-review.md`).
- Multi-channel copy kit (`copy-kit.md`) covering search metadata, Google Business Profile, partner outreach, and customer notifications.
- Single-page owner review sheet (`jeff-review-sheet.pdf`) for decision sign-off.

## Implemented — mobile header wrapping and navigation isolation

- Responsive media query in `assets/scss/_accessibility.scss` for viewports <= 1100px: `.site-header__brand-group` takes `flex: 1 1 0; min-width: 0;` with `overflow-wrap: anywhere;` on `.brand__copy`, preventing longer brand names from displacing the mobile navigation button off-screen.
- Responsive inner-page rule at <= 760px: `.site-header` switches to relative positioning with flex-wrap and row-gap, with `.page-hero` top padding reset to `0` so page hero content follows natural wrapped header height without clipping.

## Implemented — retired GitNexus code-intelligence tooling

- Cleaned `.claude/skills/` of GitNexus skill files (`gitnexus-cli`, `gitnexus-debugging`, `gitnexus-exploring`, `gitnexus-guide`, `gitnexus-impact-analysis`, `gitnexus-refactoring`).
- Replaced generated GitNexus instruction blocks in `AGENTS.md` and `CLAUDE.md` with clean instructions to trace affected imports, callers, routes, templates, and focused tests using native repository searches and source reads.

## Next: current regression run and remaining acceptance

Run `bash scripts/verify-local.sh` and review its output against the exact working-tree or committed revision checked. Native Chrome 200%/400% and keyboard checks now cover the six paperwork specimens and placements; the resulting focus-overlap and status-column fixes are implemented locally. The single-page brief and survey now also have bounded native 200%/400% checks and corrected result/error focus; see the verification record for the exact interactions observed. Extend coverage to wider choices/disclosures, the optional brief wizard, save/restore, re-import, clipboard and print, and complete no-JavaScript, forced-colors, reduced-motion and screen-reader checks. Trial a real opening and check export/re-import and print. See [verification](docs/verification.md) for observed browser evidence and unperformed checks.

## Next: supply the business facts

If this parody preview is taken toward a real business launch, confirm supply/fabrication/installation scope first. Then confirm contacts, coverage, response expectations, exclusions, owner story, authentic photography and usage rights, and any pricing/warranty/payment terms. Select only approved modules for that launch; the current fictional preview intentionally exercises a broader set. Record actual reviewed revisions in the evidence register; hashes are not signatures.

## Next: operations and authorized release

Choose the receiving workflow and production host, configure the selected environment and prove receipt/recovery/retention. Review sources, commit only after Ryan delegates it, run the production gate, and publish only after separate authorization. Existing GitHub Pages staging and proposed Cloudflare production are different hosting arrangements.

## After a field trial

Prioritize several openings per job, structured materials/estimating, dimensioned drawings, verified hardware catalog, local photo evidence and a customer handover package according to actual friction. Add an authenticated operator inbox only after the access model is chosen. Keep maintenance refactors incremental and backed by browser evidence.
