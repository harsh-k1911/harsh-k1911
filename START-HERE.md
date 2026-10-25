# Midnight Chai — your GitHub profile

The profile is built for **harsh-k1911**. It includes an animated banner, separate phone and desktop layouts, light/dark artwork, contact buttons, two project covers, a real MindShare screenshot, and an optional contribution-snake workflow.

## Put it on GitHub

1. Open [your profile repository](https://github.com/harsh-k1911/harsh-k1911).
2. Replace the root `README.md` with this package's `README.md`.
3. Upload the entire `assets` folder beside it. Keep the folder name and file names unchanged.
4. Commit the change and open [your profile](https://github.com/harsh-k1911).

You need both `README.md` **and** `assets/`; uploading the Markdown alone will leave the artwork missing. The `design/`, `extras/`, preview, and instruction files do not have to be uploaded.

## Replace your three dummy contacts

In `README.md`, use **Replace All** for each value below. Each link is used near the top and again in the contact section.

| Dummy value | Replace with |
|---|---|
| `https://example.com/portfolio` | Your complete portfolio URL |
| `https://example.com/linkedin` | Your complete LinkedIn profile URL |
| `hello@example.com` | The email address you want publicly displayed |

These are intentionally reserved example addresses, not verified contact links. You asked to fill them in yourself later.

## How the animation behaves

- The prompt types first, followed by **code, chai, create.**
- Steam moves above the chai cup during the opening.
- The reveal and cursor finish in about four seconds; the final tagline stays readable.
- Animation runs when the image is loaded. Browser image caching can mean returning to a page does not replay it; reload the image or page to replay.
- Visitors requesting reduced motion receive a static banner; the SVG also includes its own reduced-motion rule.
- Fonts are converted to vector outlines, so the banner does not need a font server or a visitor's installed fonts.
- The banner is an animated image, not an interactive terminal.

`preview.html` lets you inspect the profile locally, switch theme, use a phone-width view, and replay the animation. It previews the content GitHub's Markdown renderer returned, with relative image links for local viewing. GitHub's surrounding profile interface and final image caching can differ.

## Optional amber contribution snake

The banner animation already works without GitHub Actions. To add the separate contribution animation:

1. Copy `extras/contribution-snake.yml` into your profile repository as `.github/workflows/contribution-snake.yml`.
2. Open the repository's **Actions** tab, choose **Generate amber contribution snake**, and select **Run workflow**.
3. Wait for the run to succeed and confirm the two SVGs exist on the new `profile-art` branch.
4. Paste the content of `extras/snake-section.md` into `README.md`, between the stack and contact sections.

The optional workflow publishes generated snake artwork to `profile-art` and refreshes daily. It uses the repository's built-in token with permission to write that branch; no personal token is requested. Keep `profile-art` dedicated to generated artwork. The workflow has been prepared but has not been installed or run against your account.

## Keep the profile personal

- Pin **MindShare** and **ReqDelta** on your profile.
- Add short repository descriptions and relevant topics to those projects.
- Update the introduction when your focus changes.
- The MindShare screenshot shows its public sample/local workspace. The ReqDelta graphic is a stylized JSON illustration, not an app screenshot or a claim that a release is publicly downloadable.

## Edit the artwork later

`design/build_assets.py` contains the palette, wording, layout, and animation timings. `design/fonts/` contains the open-source fonts and their licenses. To regenerate on a machine with Python, install `design/requirements.txt`, then run `python design/build_assets.py` from this package's root. Rebuilding changes SVGs only; it does not change your README, screenshot, or contact URLs.

For an entirely static profile, change the four animated hero filenames in the README to their corresponding `-static.svg` versions.

## Credits

- JetBrains Mono and Caveat: SIL Open Font License; full licenses are in `design/fonts/`.
- Contribution animation, if enabled: [Platane/snk](https://github.com/Platane/snk).
- Project descriptions are based on [MindShare](https://github.com/harsh-k1911/Mindshare_react) and [ReqDelta](https://github.com/harsh-k1911/Reqdelta) as inspected on 25 October 2026.
