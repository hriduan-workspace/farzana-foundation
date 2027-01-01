# Omor Foundation website

Repository target: `omor-foundation` on GitHub account `hriduan-workspace`.
Visibility requirement: public with README included.
Repository status verified 1 January 2027: public on GitHub with main branch. Hriduan approved checkpoint 0.1.0 for push on 1 January 2027 once the repo is public-ready.

> Planning design only. Nothing is incorporated, registered or funded yet. Omor Foundation is a working name until Hriduan locks the final name. Legal and tax confirmation is required before incorporation, fundraising, registration or foreign transfer.

## Purpose

Website for the independent charity Foundation with working name Omor Foundation. It presents planned charity operations and events with donate, event, volunteer and transparency routes. Independence and separate accounts stay stated plainly on every page.

The corresponding side chat owns this website. Main chat Business Headquarter coordinates cross-brand decisions, routing, approvals and rollups.

## Locked design

Locked design: **Dignity and Proof**.

Deep emerald, graphite, gold and ivory palette. Monumental serif headlines. Gold hairlines. Calm premium spacing.

Dark and light parity is mandatory. Both themes carry identical content, identical modules and identical module order. One DOM serves both themes. Only colour tokens change. Theme choice persists in the browser. System preference applies on first visit.

Concept sample figures, sample dates and sample totals were not carried into this build. Every number on the site is either the 10 percent pledge rule or an honest Not stated label.

## Structure and clean URLs

Clean directory routes only. Visible links never use file names. No file-name URL appears in navigation, canonicals, sitemap, social cards or internal links. Trailing slash policy stays consistent.

Routes:

- `/`
- `/about/`
- `/programmes/`
- `/events/`
- `/donate/`
- `/volunteer/`
- `/transparency/`
- `/contact/`
- Custom not-found page served by the host. It is never linked in navigation.

Local structure:

```text
.
|-- README.md
|-- CHANGELOG.md
|-- index.html
|-- about/index.html
|-- programmes/index.html
|-- events/index.html
|-- donate/index.html
|-- volunteer/index.html
|-- transparency/index.html
|-- contact/index.html
|-- 404.html
|-- assets/tokens.css
|-- assets/site.css
|-- assets/site.js
|-- assets/favicon.svg
|-- assets/og-image.svg
|-- tools/build_site.py
|-- tests/test_site.py
|-- docs/
|-- sitemap.xml
|-- robots.txt
`-- .nojekyll
```

Canonicals, Open Graph URLs and sitemap locations carry the live GitHub Pages project address: https://hriduan-workspace.github.io/omor-foundation/. Custom domain is skipped for now by Hriduan direction dated 1 January 2027. Internal links stay relative so clean routes work under the project path.

Indexing is open for the approved live rebuild. Robots rules allow crawling with the live sitemap address.

## Content truth rules

- Independent charity under Hriduan Omor Siam. Separate accounts, separate audit and separate safeguarding.
- Only direct connection is Omor Consortium. No subsidiary connects directly. Company support routes through the Consortium first.
- Ten percent of audited yearly consolidated net profit after tax and lawful reserves goes to charity works through a board-approved transfer with published reporting. Loss years carry no forced transfer. No borrowing funds a donation.
- No donation claim until a lawful route exists. The donate page accepts nothing yet.
- No invented claims, prices, dates, people, testimonials, statistics or legal status.
- Planning estimates stay labelled as planning estimates. Unknown fields read Not stated.
- No secrets in the repository, ZIP or PDF.
- Comma rule in public copy: no comma before a conjunction word.
- Religious-event ban respected in all copy.
- No living creature appears in site media. Imagery stays abstract until owned or licensed photography is recorded.

## Components

SiteHeader, HeroDignity, ProgrammeGrid, EventList, DonatePanel, VolunteerPanel, TransparencyTable, NetworkFooter, ThemeToggle, SkipLink, Breadcrumbs and SeoHead render from `tools/build_site.py` with styles in `assets/site.css` plus tokens in `assets/tokens.css`.

Programme and event filters use progressive enhancement. Content stays readable with JavaScript off. The not-found page carries route search with a home route.

## Local run

Static site with no install step. Python 3 standard library only.

```bash
python3 tools/build_site.py
python3 -m http.server 8000
```

Then open `http://localhost:8000/` in a browser.

Edit copy and templates in `tools/build_site.py`. Edit design tokens in `assets/tokens.css`. Edit layout in `assets/site.css`. Rebuild after every copy change so generated pages stay in sync.

## Test commands and gates

```bash
python3 tools/build_site.py
python3 -m unittest discover -s tests -v
```

The suite covers route existence, unique titles, unique descriptions, clean canonicals, file-name link ban, internal link resolution, sitemap match, shared components, heading order, structured data, comma rule, religious-event ban, concept sample figure ban, independence wording, pledge wording, donation closure, external resource ban, secret shapes, token contrast, responsive breakpoints, reduced motion, focus visibility, theme persistence hooks, performance budget and live route serving over local HTTP.

Performance budget: CSS under 60 KB total. JavaScript under 15 KB. Each HTML route under 80 KB. Social image under 150 KB. Zero external requests.

Acceptance gates before any push request:

- Build passes with zero errors.
- Full test suite passes.
- Clean URL check passes with no file-name visible links.
- Dark and light module parity passes. Visual check in both themes at mobile, tablet, laptop, PC and TV widths.
- Accessibility checks pass for keyboard use, visible focus, contrast, zoom and reduced motion.
- SEO checks pass for title, description, canonical, sitemap, robots, structured data and social cards after final domain origin is set.
- Custom not-found page works with search and a home route.
- Interlink crawl passes. Foundation independence stated. Consortium link activates only with an approved live URL.
- No secret, token, private key or personal data exists anywhere in the repository.
- Comma rule passes in public copy and PDF copy.
- README complete. Drive ZIP updated. Detailed PDF updated.
- Hriduan approval recorded for the exact update before push.

## GitHub Pages deployment

Deployment boundary: **no push and no deploy before Hriduan approves this website update.** Checkpoint 0.1.0 approval recorded 1 January 2027 for push once the repo is public-ready. Later updates need fresh approval for the exact update.

After approval, the deployment path is:

1. Push to `main` triggers the workflow in `.github/workflows/pages.yml`.
2. The workflow builds pages, runs the test suite, uploads the Pages artifact and deploys.
3. Deployment verifies live URL, title, canonical, sitemap, robots, key routes, dark and light parity, mobile layout and interlinks before anyone reports the site live.
4. Rollback is a revert commit plus redeploy, verified live.

Verify workflow action versions at approval time. Remove the noindex meta tag and robots block only in the approved launch change.

Codespaces may be used for build and test after repository setup. Delete unused codespaces after merge and keep the zero budget rule.

## Custom domain steps

Custom domain is skipped for now by Hriduan direction dated 1 January 2027. It connects later only after fresh approval plus domain ownership confirmation. Custom domain name: Not stated.

Address switch: one file drives every public URL. Edit `site.config.json` only. Set `base_url` to the custom domain origin with no trailing slash. Set `base_path` to an empty string for a root domain. Rebuild with `python3 tools/build_site.py`, then redeploy. Canonical tags, Open Graph URLs, sitemap, robots, structured data and share links update together in that one change. Internal links stay clean and relative, so no page ever needs an address edit. A switch test proves the move on every test run.

1. Confirm the exact domain and canonical host choice. Choose apex or `www` as canonical, never both indexed.
2. Add the domain in GitHub Pages custom domain settings for this repository.
3. Create DNS records at the registrar exactly as GitHub Pages instructs for the chosen host type. Never guess record values.
4. Add a `CNAME` file only where GitHub Pages requires it for the chosen publishing source.
5. Wait for certificate issuance, then enforce HTTPS.
6. Update canonicals, sitemap, robots, Open Graph and structured data to the final custom domain.
7. Verify every route on the live domain in dark mode and light mode.
8. Document cache rules where Cloudflare fronts the domain. HTML uses short cache. Static assets use long cache with hashed file names.

## Interlink map

- Omor Foundation links directly to Omor Consortium only. Live URL: Not stated.
- Omor Consortium showcases the Foundation and promotes its events and operations with donate, event, volunteer and transparency links while stating independence and separate accounts.
- No subsidiary link appears as a direct partner link on this site.
- Company support, sponsorship, logistics, produce, legal help and employee volunteering route through Omor Consortium first, then through written agreements at fair value or recorded donation in kind.

## Licence

Licence remains none unless Hriduan orders a licence. Public visibility does not grant reuse rights beyond GitHub terms.
