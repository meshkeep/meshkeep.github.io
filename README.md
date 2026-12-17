# meshkeep.github.io

Meshkeep adds guaranteed delivery to MeshCore private channels for event organisers. Guides for organisers and members: https://meshkeep.github.io/guides/. Design: https://github.com/meshkeep/meshkeep-spec.

The Meshkeep website: what Meshkeep is, how it works, guides for organisers and members, privacy, and current status.

It is plain hand-written HTML and one `style.css`, with no generator and no external assets. A GitHub Actions workflow (`.github/workflows/pages.yml`) deploys it with the web console, which is not in this repo: `console.lock` names the meshkeep-app release (`<tag> <sha256>`) whose `meshkeep-console-<tag>.tar.gz` is downloaded, checked and published under `/console/`. A hash mismatch or a missing release fails the run before anything is deployed. Updating the console is a one-line change to `console.lock`. No page here registers a service worker scoped to `/`; the workflow checks it. The design and the code live in the other repos in the `meshkeep` organisation; the site only explains them.

## Writing rules

- Readers are radio amateurs who run or join events, not developers. No protocol terms.
- Plain ASCII only: no em or en dashes, no curly quotes, no emoji, no exclamation marks.
- One paragraph per line in the source. Do not hard-wrap.
- Terse. Say a thing once. No filler or marketing tone.
- App wording matches the app exactly (`lib/meshkeep/ui/strings.dart` in meshkeep-app).
- Describe only what exists on `main` of the repos. A planned feature gets at most one line saying it is not available yet.
- Never on the site: prices, shops or affiliate links, duty cycle, airtime or capacity figures, transmit power limits, the name of any real group or event.
- Every page carries the same header, nav and footer. Pages in `guides/` use `../` paths.
