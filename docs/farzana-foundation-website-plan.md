# Farzana Foundation Website Plan and Local Build Checkpoint

Date: 31 December 2026. Status: local build checkpoint 0.1.0. Planning design only. Nothing is incorporated, registered or funded yet. Farzana Foundation name locked by Hriduan on 2 January 2027. Legal and tax confirmation is required before incorporation, fundraising, registration or foreign transfer.

Authority: business structure and working principles v4 dated 31 December 2026, website build programme dated 31 December 2026, GitHub Pages website standard dated 31 December 2026, Farzana Foundation build brief dated 31 December 2026.

Hard gate: no push before Hriduan approves the exact website update. No deployment before approval.

## 1. Purpose

Run national and international charity operations and events with dignity and proof. Publish transparency so every donor can see where support went.

The website explains the planned Foundation in easy language. It shows planned programmes, planned events, donation readiness, volunteer readiness and the transparency standard. It claims no result before real operations begin.

## 2. Audience

Donors, volunteers, event participants, beneficiary communities, partner charities, auditors and journalists.

Write for the least technical reader first. Short sentences. Easy language. Every technical term explained on first use. Bangla support: Not stated. Bangla pages need Hriduan approval plus translation quality control.

## 3. Business structure role

Independent charity Foundation, working name Farzana Foundation, running directly under Hriduan Omor Siam. Independent from Omor Consortium ownership. Separate accounts, separate audit, separate safeguarding and published transparency.

Connected only to Omor Consortium directly. No subsidiary connects directly. Company support routes through the Consortium first with written terms, fair value recording and conflict checks.

Ten percent of audited yearly consolidated net profit after tax and lawful reserves goes to charity works through a board-approved transfer with published reporting. Loss years carry no forced transfer. No borrowing funds a donation. Restricted donor money stays separate from the pledge.

Omor Consortium website and channels will showcase the Foundation and promote its events and operations with donate, event, volunteer and transparency links while stating independence and separate accounts. Promotion never implies Consortium ownership of charity funds.

## 4. Approved concept reference

Locked design: Dignity and Proof. Deep emerald, graphite, gold and ivory. Monumental serif headlines. Gold hairlines. Calm premium spacing.

The approved concept image appears at the end of this document. Concept sample figures, sample dates and sample totals are design samples only. They are not real claims. None of them entered the website build.

Final photography must be owned or licensed with rights recorded. No living creature appears in current site media. Current imagery stays abstract.

## 5. Pages and clean URLs

- `/` home with mission, pledge, programme grid, planned events and transparency record.
- `/about/` independence, governance, safeguarding, money rules and legal path.
- `/programmes/` six core programme areas with filters plus appeal proof standard.
- `/events/` planned event types with Not stated dates and places.
- `/donate/` donation readiness gates. No donation route is open yet.
- `/volunteer/` planned roles with safeguarding, vetting and training gates.
- `/transparency/` public record, audit plan, proof rules and 10 percent transfer record.
- `/contact/` contact channels with Not stated values until verification.
- Custom not-found page with route search and home route. It is never linked in navigation.

Clean real URLs only. Directory routes with an index file inside each route folder. No file-name URL in visible links, canonicals, sitemap, social cards or internal navigation. Trailing slash policy stays consistent.

Canonicals and sitemap locations carry the live GitHub Pages project address. Custom domain is skipped for now by Hriduan direction dated 1 January 2027. Custom domain name: Not stated. Address switch: one file drives every public URL. Edit `site.config.json` only. Set `base_url` to the custom domain origin with no trailing slash. Set `base_path` to an empty string for a root domain. Rebuild with `python3 tools/build_site.py`, then redeploy. Canonical tags, Open Graph URLs, sitemap, robots, structured data and share links update together in that one change. Internal links stay clean and relative, so no page ever needs an address edit. A switch test proves the move on every test run.

## 6. UI system with dark and light parity

Dark mode: deep emerald and graphite ground, ivory text, gold accents.
Light mode: ivory surface, deep emerald text, gold hairlines.

Parity is mandatory. Identical content, identical modules and identical module order in both themes. One DOM serves both themes. Only colour tokens change. Toggle persists across pages. System preference applies on first visit. Contrast passes the test suite in both themes.

Responsive layout covers mobile, tablet, laptop, PC and TV widths. Tap targets stay at least 44 pixels. Text reflows at 200 percent zoom. Reduced motion is respected. Focus stays visible in both themes.

## 7. Content plan and truth rules

Mission in easy language. Programme pages with verified numbers only. Transparency library with audited reports after operations begin. Event pages only when date and place are confirmed. Beneficiary stories only with written consent.

No invented beneficiary counts, donation totals, registration numbers or partner names. Unknown items read Not stated. Planning estimates stay labelled as planning estimates.

Comma rule in all public copy: no comma before a conjunction word. Religious-event ban respected in all copy. No clickbait. Confirmed, reported, unconfirmed and speculation stay distinct where news appears.

## 8. Features in this checkpoint

- Theme toggle with persistence plus system preference on first visit.
- Mobile navigation with expanded state announced to assistive technology.
- Programme filter by national, international and community reach.
- Event filter by community, health, education, fundraising and transparency type.
- Route search on the not-found page.
- Structured data, social cards, sitemap and robots pre-launch block.
- Abstract social image with no living creature.

Donation flow, event registration and volunteer application stay closed. Each opens only after lawful registration, safeguarding and published controls are ready. No form collects personal data in this checkpoint.

## 9. Interlinks

Only direct connection is Omor Consortium. Live URL: Not stated. The network footer names Omor Consortium with its role on every page. The link activates after Hriduan approves the live address.

No subsidiary link appears as a direct partner link. Company support routes through the Consortium first. Community Complex promotion needs independence stated wherever it appears.

## 10. GitHub Pages and custom domain after approval

Repository target: farzana-foundation on GitHub account hriduan-workspace. Status verified 1 January 2027: public with main branch. Hriduan approved checkpoint 0.1.0 for push on 1 January 2027 once the repo is public-ready.

After Hriduan approval: push to main triggers build, test and Pages deployment through the prepared workflow. Deployment verifies live URL, title, canonical, sitemap, robots, key routes, dark and light parity, mobile layout and interlinks before anyone reports the site live. Rollback is a revert commit plus redeploy, verified live.

Custom domain connects only after approval plus ownership confirmation. DNS records follow GitHub Pages instructions exactly. A CNAME file is added only where the publishing source requires it. HTTPS is enforced after certificate issuance. One canonical host choice only.

Pre-launch index block: noindex meta tag on every page plus robots disallow rules. Both lift only in the approved launch change.

## 11. Testing and verification evidence

Local test suite: 26 tests. Coverage includes routes, unique titles, unique descriptions, clean canonicals, file-name link ban, internal link resolution, sitemap match, shared components, heading order, structured data, comma rule, religious-event ban, concept sample figure ban, independence wording, pledge wording, donation closure, external resource ban, secret shapes, token contrast, responsive breakpoints, reduced motion, focus visibility, theme persistence hooks, performance budget and local HTTP serving of every route.

Performance budget: CSS under 60 KB total, JavaScript under 15 KB, each HTML route under 80 KB, social image under 150 KB, zero external requests.

Visual screenshot evidence stays limited in this checkpoint. Headless browser capture was unavailable in the local environment. A live browser attempt could not reach the loopback preview address. No public preview was created because the no-deployment gate holds. Layout verification rests on the test suite plus responsive CSS checks. Screenshot capture at every width in both themes remains an acceptance task before push.

## 12. Weaknesses first

- Repository verified public on 1 January 2027. Social image ships as SVG in the repository push. PNG social image plus plan PDF stay in the local ZIP deliverable because the connector push accepts UTF-8 text files only.
- Custom domain name is Not stated. Canonical origin, sitemap origin and social card origin stay as clean paths until launch.
- Omor Consortium live URL is Not stated. The network footer carries no live link yet.
- Contact channels, registration number, tax status, trustees and chief executive all read Not stated.
- Donation, volunteer and event registration routes stay closed by design until legal and safeguarding gates pass.
- Photography is absent by design. Owned or licensed imagery with recorded rights is still needed for a richer public launch.
- Bangla language support is Not stated.
- Drive folder mapping for the ZIP checkpoint is Not stated in local records. ZIP and PDF are prepared locally for upload after mapping confirmation.
- Visual screenshots at mobile, tablet, laptop, PC and TV widths in both themes still need capture before push.

## 13. Roadmap

Phase 1: local build from approved concept with honest status labels. Done in checkpoint 0.1.0.
Phase 2: Hriduan review with correction rounds plus acceptance checklist sign-off.
Phase 3: approval, push to main, GitHub Pages deploy, live verification, custom domain connection, HTTPS enforcement.
Phase 4: interlink activation across sister sites, sitemap submission, monthly status review, Drive ZIP checkpoint.

Dates: Not stated. Roadmap order is a plan, never a guarantee.

## 14. Risks

Risk: donation collection before lawful registration. Mitigation: donate page stays informational with a personal account warning.
Risk: safeguarding failure. Mitigation: safeguarding policy publishes before volunteer intake, events with children or beneficiary photography.
Risk: inflated impact claims. Mitigation: verified numbers only with source and date. Concept samples excluded by test.
Risk: stale status claims. Mitigation: monthly status review with honest labels.
Risk: broken interlinks after a sister site moves. Mitigation: monthly link crawl.
Risk: secret leakage in a public repository. Mitigation: secret shape scan in the test suite plus manual review before push.

## 15. Launch checklist

- Approved concept matched in both themes.
- Dark and light parity verified with screenshots.
- Mobile, tablet, laptop, PC and TV checks passed.
- Accessibility checks passed.
- Clean URLs verified with no file-name visible links.
- Canonical origin set to the final domain.
- Sitemap and robots updated for launch. Noindex block removed.
- Structured data and social cards verified on the live domain.
- Custom not-found page verified live.
- Interlink crawl passed with independence stated.
- Comma rule check clean in site copy plus PDF copy.
- No invented claims. Not stated where unknown.
- README complete. Drive ZIP updated. Detailed PDF updated.
- Hriduan approval recorded for the exact update.

## 16. Acceptance sign-off

Website: Farzana Foundation. Locked design: Dignity and Proof. Rebuild checkpoint: 0.2.0 dated 1 January 2027. Custom domain skipped for now. Live address is the GitHub Pages project address.

Builder sign-off: Not stated.
Hriduan approval: checkpoint 0.1.0 approved 1 January 2027 for push once the repo is public-ready. Repository verified public on 1 January 2027.
Live verification after deploy: Not stated.

Approval covers the exact update shown. Earlier approval never stretches to new scope.
