# Constellation Consumer Test

[![External consumer verification](https://github.com/AdityaSreevatsaK/Constellation-Consumer-Test/actions/workflows/constellation.yml/badge.svg)](https://github.com/AdityaSreevatsaK/Constellation-Consumer-Test/actions/workflows/constellation.yml)

Independent public reference installation of [GitHub Constellation](https://github.com/AdityaSreevatsaK/GitHub-Constellation). This repository calls the upstream Action at a reviewed full commit SHA; it does not vendor its rendering code.

## Live gallery

The images below are generated from the repository owner's authenticated, API-visible GitHub contribution calendar. They are not a guarantee of private-inclusive totals. They appear once the first successful publication completes. The gallery shows animated SVGs; GIF versions are still generated in the same folder, `assets/constellation/`.

### Comet Streaks

![Comet Streaks, night theme, animated contribution calendar](assets/constellation/comet-night-animated.svg)

[Still night image](assets/constellation/comet-night-still.svg)

![Comet Streaks, paper theme, animated contribution calendar](assets/constellation/comet-paper-animated.svg)

[Still paper image](assets/constellation/comet-paper-still.svg)

### Celestial Cartographer

![Celestial Cartographer, night theme, animated contribution calendar](assets/constellation/cartographer-night-animated.svg)

[Still night image](assets/constellation/cartographer-night-still.svg)

![Celestial Cartographer, paper theme, animated contribution calendar](assets/constellation/cartographer-paper-animated.svg)

[Still paper image](assets/constellation/cartographer-paper-still.svg)

### Starforge

![Starforge, night theme, animated contribution calendar](assets/constellation/starforge-night-animated.svg)

[Still night image](assets/constellation/starforge-night-still.svg)

![Starforge, paper theme, animated contribution calendar](assets/constellation/starforge-paper-animated.svg)

[Still paper image](assets/constellation/starforge-paper-still.svg)

## Reproduce this installation

See [the workflow](.github/workflows/constellation.yml) and [upstream installation guide](https://github.com/AdityaSreevatsaK/GitHub-Constellation/blob/5c60ef6b5e3cc761af878cee04cdbcbd99062b32/docs/PROFILE_INSTALLATION.md). The read-only test checks SVG-only generation, GIF generation, stale-variant replacement, invalid token rejection, failure preservation, and all six GIFs. The separate write-enabled job publishes only validated images to this repository. No personal access token is required.

The workflow runs on relevant configuration pushes or manual dispatch. No scheduled refresh is enabled yet. It does not modify the owner's GitHub profile or upload raw calendar snapshots. The animated SVGs include a `prefers-reduced-motion` rule that stops their motion in browsers that apply it. The still-image links above never animate.
