# meshkeep.github.io

Meshkeep explores how people can exchange messages over radio at different times. The site describes the proposed local handover, published simulation results and the December 2026 MeshCore trial archive. See https://meshkeep.github.io/ and the [design repository](https://github.com/meshkeep/meshkeep-spec).

It is plain hand-written HTML and one `style.css` and a small optional `journey.js` for the three possible outcomes of a handover, with no generator and no external assets. A GitHub Actions workflow (`.github/workflows/pages.yml`) deploys it with the web console, which is not in this repo: `console.lock` names the meshkeep-app release (`<tag> <sha256>`) whose `meshkeep-console-<tag>.tar.gz` is downloaded, checked and published under `/console/`. A hash mismatch or a missing release fails the run before anything is deployed. Updating the console is a one-line change to `console.lock`. No page here registers a service worker scoped to `/`; the workflow checks it. The design and the code live in the other repos in the `meshkeep` organisation; the site only explains them.

## Writing rules

- Readers are radio amateurs trying the system, not developers. No protocol terms.
- Plain ASCII only: no em or en dashes, no curly quotes, no emoji, no exclamation marks.
- One paragraph per line in the source. Do not hard-wrap.
- Terse. Say a thing once. No filler or marketing tone.
- App wording matches the app exactly (`lib/meshkeep/ui/strings.dart` in meshkeep-app).
- Keep user instructions tied to the named trial builds. Label software experiments and future aims clearly, with no release promises.
- Never on the site: prices, shops or affiliate links, duty cycle, airtime or capacity figures, transmit power limits, the name of any real group or event.
- Every page carries the same header, nav and footer. Pages in `guides/` use `../` paths.
