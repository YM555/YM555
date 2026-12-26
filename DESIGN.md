# GitHub profile dots

The profile image is a real accent of the design: rose-pink hair, vermilion linework, soft blush, ink-violet shading and an ivory collar.

The hero is a **door at dusk**, not a generic developer dashboard. A giant, glossy lapel pin / door-knocker sits in an illustrated architectural portal. Its rim is an enamel atelier seal with a pink heart and a cream caps lock LED: the physical echo of Knock. When the cursor brushes the rim, the plate flexes and the LED warms up. In the prefers-reduced-motion mode the resting plate stays still; hover remains immediate. Halftone shadows, radial glints and kinetic orbit fragments act as material around the hardware. At rest, the poster should already read as a designed identity; motion should not be needed to decode it.

## Palette

- Night ink `#17101e`: main enamel surface and poster background
- Lacquer `#23172e`: hardware tray and ribbed surfaces
- Porcelain `#fff0dd`: wordmark, high contrast text, keytops
- Peach tick `#ffa89c`: warm secondary marking and typewriter cursor
- Rose `#ff6486`: main portrait accent, star highlights and halo
- Amber `#ffd394`: status LED and hand-shaped highlights

## Type and composition

Bodoni Moda (display) / IBM Plex Sans (reading and technical captions) / IBM Plex Mono (system markings and coordinates). The type is intentionally mixed: the massive italic high-contrast wordmark and the pinned plaque's rosy pressure effects create editorial and physically manufactured sensations. Subtitles have technical, menu-like tracking while main copy remains human.

At desktop 1280 x 640, the feature is split: the oversized YM555 sits top-left and is clamped just below a tall horizontal doorway frame that rises beyond the viewport. A tilted ivory lapel plate is attached right-of-center with a hook and a small chain. The name caption is at lower-left and the project teaser is a bottom strip, rather than a normal row of stats. The opening is rectangular yet inset in the poster. Tiny brand legends punctuate without visual clutter. Use meaningful real copy, no invented product feature lists, no custom bio that the account does not state, no fake graphs.

At mobile (390): name has priority, followed by the big enamel plate, then project teaser. Scale independently rather than letting the art overlap the text. Show no illegibly small specimen copy; keep 44+ CSS px hit areas in the companion page. Hero image includes everything in a single linked-rich SVG; the README preview is the actual image served as assets/hero.svg on the current branch's raw URL (no third-party card dependency or GitHub API calls in README). Optional secondary SVG puts a single typographic knock punchline and three factual project tags; it should be a quiet horizontal band, not a second poster. README uses centered native HTML for content and image, accessible labels, UTC freshness in an understated caption. Avoid Markdown in HTML anchors.

## Voice

YM555's actual name and public profile are sparse. Use `Make a little noise.` / `敲一下。` as the unifying call to action. Echo it with an onomatopoeia on a ribbed strip, not an essay. Content focus: local-first API client `knock` (Tauri 2, Rust, React, MIT), available on public GitHub. Other three repos limited to source facts: Rain-cloud — Java; dateparser — Python to Java; notes — notes/collection. Never claim released downloads, users, commits or verified identities. Explicitly label the accent as an interactive web companion separate from the GitHub profile image. (It is an optional extra surface for the same identity.)

## Companion page

One self-contained HTML, restrained grain background, centered editorial lay-out with the SVG hardware hero. Because it is a preview rather than an interactive clone of GitHub, use its title like a small design specimen, but no gimmicky easter-egg graveyard. Native `<button>` changes the ring pulse and updates a visible pitch / status sentence. Keyboard Enter/Space and reduced-motion modes work. No analytics, no remote requests, no service. Cross-links point to GitHub repos on the final page only. Asset-independent hero is embedded so preview stays standalone.
