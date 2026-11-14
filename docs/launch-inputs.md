# Owner inputs before launch

**Current instruction: leave contacts blank for the review preview.** No phone or email is configured; the site says so rather than showing a placeholder. The evidence register is empty.

The current broad preview is a parody with fictional crew, reviews, project studies and character notes. The component library and local commits are implementation work, not owner approval of those claims. This checklist applies if a real business launch is chosen. Existing `verified`, `approved` and `placeholder` fields in parody datasets must not be mistaken for revision-bound evidence.

## First decision

Confirm whether Jeff supplies/builds doors, installs supplied doors, or both. Then confirm the public contact, business identity and actual coverage; the current copy has no confirmed town list. The [brand and marketing kit](brand/README.md) provides proposed commercial positioning ("A sliding door that fits the room") and voice, logo family, marketing plan, and copy templates awaiting this decision.

## Minimal launch checklist

- [ ] Review the proposed commercial direction in the [brand and marketing kit](brand/README.md).
- [ ] Real contact details and production HTTPS domain in the selected profile/launch overlay.
- [ ] Confirm `coverageConfirmed`, town/state/county records, public-address permission, normal SMS capability, separate emergency SMS capability, hours and `contactResponse`.
- [ ] Guides have real publication/review dates, named authors and reviewers.
- [ ] Confirmed business name, service descriptions, coverage wording, and contact preferences.
- [ ] Approved hero image, with permission to publish it.
- [ ] Review of the homepage, core FAQs, process descriptions, service pages, and contact/estimate copy.
- [ ] Review visitor component copy in `data/site_components.json`, including fictional stories and unresolved statuses. It is a registered core publication source. The review-only catalogue remains unavailable outside review mode.
- [ ] Review of privacy, terms, and accessibility wording.
- [ ] Choice of optional modules. Start from `hugo-launch.toml`; inactive datasets and pages need no business approval while unpublished; shared rendering code still participates in technical review.
- [ ] Phone, SMS, and email handoffs checked on the intended devices.
- [ ] Production gate passes, followed by explicit deployment authorization and live checks.

## Optional evidence

| Module | Required human evidence |
| --- | --- |
| Projects/gallery | Actual jobs, accurate scope/outcomes, photo ownership and permission; illustrative data must be replaced |
| Reviews | Exact quote, attribution, specific source, and evidenced publication date |
| About/team | Approved business history, names, roles, biographies, and photos |
| Stats/credentials | Real quantities, founding year, license/insurance facts and approved wording |
| Pricing/financing/warranty | Actual offers, terms, exclusions, accepted payment methods, and review ownership |
| Careers/promo/emergency | Current openings, real availability, confirmed emergency capability/contact, review date |
| Field guides | Technical review, accurate scope/jurisdiction, appropriate sources, approved images |

## Record approval of the exact revision

Generate the required-file inventory for the selected launch configuration:

```sh
.venv/bin/python scripts/review_packet.py --pending-only --output /tmp/jeff-owner-review.md
```

Review the file and its evidence. Only after approval, update its record in `data/evidence.json`: `approved`, `sha256`, `reviewer`, `reviewedOn`, `sources`, and optional `reviewAfter`. The inventory supplies hashes, not approval. Use real source references and actual dates. Keep private source evidence outside the public site repository; the record can refer to an internal evidence ID.

For credentials, pricing, and other datasets with `verified`, set the correctly typed field only when its content is confirmed. Replace placeholder media and clear `placeholder` only after review. Hash the final file after those edits. A changed hash requires another review.

Do not mark example content approved to obtain a green result. Tests use isolated synthetic fixtures; those approvals never apply to this repository's business data.

The inventory now groups technical versus business/content review and includes release scripts, workflow definitions, requirements and shared schemas. It does not create approvals. Production builds require a clean committed source revision and fail on Hugo warnings; source/output hashes are retained in the receipt. Do not stage or commit until Ryan delegates that action.
