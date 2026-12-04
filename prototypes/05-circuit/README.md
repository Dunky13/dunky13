<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Circuit board: chip DUNKY13 MW-2011 wired to U1 Hikyo, U2 AJQ and U3 Kanarie" width="100%"></picture>
</p>

<p align="center"><b>Marc Went</b> · Senior Full Stack developer with focus on Node/TypeScript · <a href="https://went.io">went.io</a></p>

## Datasheets

<p align="center">
<a href="https://github.com/Hikyo-Org/Hikyo"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-hikyo-dark.svg"><img src="assets/card-hikyo-light.svg" alt="U1 Hikyo datasheet: secrets and configuration you can reason about" width="100%"></picture></a>
</p>
<p align="center">
<a href="https://github.com/Dunky13/agent-job-queue"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-ajq-dark.svg"><img src="assets/card-ajq-light.svg" alt="U2 Agent Job Queue datasheet" width="49%"></picture></a>
<a href="https://github.com/Dunky13/kanarie"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-kanarie-dark.svg"><img src="assets/card-kanarie-light.svg" alt="U3 Kanarie datasheet" width="49%"></picture></a>
</p>

- **U1 [Hikyo](https://github.com/Hikyo-Org/Hikyo)**: a fully open-source, self-hosted control plane for explicit values across development, staging, and production. [hikyo.app](https://hikyo.app) · [Docs](https://hikyo.app/docs/) · [Getting started](https://hikyo.app/docs/getting-started/)
- **U2 [Agent Job Queue](https://github.com/Dunky13/agent-job-queue)**: a shared job queue and macOS menu-bar app for keeping parallel coding agents within your machine's limits. [Homepage](https://dunky13.github.io/agent-job-queue/) · [Releases (DMG)](https://github.com/Dunky13/agent-job-queue/releases)
- **U3 [Kanarie](https://github.com/Dunky13/kanarie)**: a free, open-source menu bar app for macOS that lists your software, tells you which of it sends telemetry, and shows you how to switch that off. [Homepage](https://dunky13.github.io/kanarie/)

```sh
brew tap dunky13/kanarie https://github.com/Dunky13/kanarie
brew install --cask dunky13/kanarie/kanarie
```

## Bill of materials

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bom-dark.svg"><img src="assets/bom-light.svg" alt="Bill of materials: FilaBridge, SVG dark/light polymorph, Notary Watch, Mark Files As, Proxmox + OPNsense dashboard, Popul8, outlook_unsafelink" width="100%"></picture>
</p>

- **J1** [FilaBridge](https://github.com/Dunky13/filabridge): Go microservice bridging PrusaLink-compatible 3D printers and Spoolman for (mostly) automatic filament inventory.
- **J2** [SVG dark/light polymorph](#)
- **J3** [Notary Watch](https://github.com/Dunky13/notary-watch): native SwiftUI macOS dashboard for Apple notarization submissions.
- **J4** [Mark Files As](https://github.com/Dunky13/gh-review-mark-files-as): Chrome extension that marks all, or pattern-matched, files in a GitHub PR as viewed. [Chrome Web Store](https://chromewebstore.google.com/detail/cdodhippkioagjgbchpljiboecdljklm/)
- **J5** [Proxmox + OPNsense container dashboard](https://github.com/Dunky13/proxmox-opnsense-container-dashboard): one Go binary for LXC inventory, free VMIDs, KEA DHCP reservations, Caddy proxies.
- **J6** [Popul8](https://github.com/Dunky13/Popul8): CSV data plus SVG templates into editable, print-ready pages.
- **J7** [outlook_unsafelink](https://github.com/Dunky13/outlook_unsafelink): removes Outlook safelinks.

## Upstream patches

50 merged upstream PRs outside my own repos and Hikyo. Open ones are marked **open**.

**Open**
- mihonapp/mihon: [#4182 hide/unhide individual chapters](https://github.com/mihonapp/mihon/pull/4182) (**open**)
- simulot/immich-go: [#1454 incremental Google Takeout import](https://github.com/simulot/immich-go/pull/1454) (**open**, draft)

**Merged**
- open-pencil/open-pencil: [#708](https://github.com/open-pencil/open-pencil/pull/708) openpencil:// links, [#751](https://github.com/open-pencil/open-pencil/pull/751) Storybook export, [#761](https://github.com/open-pencil/open-pencil/pull/761) Storybook export from the CLI, [#1028](https://github.com/open-pencil/open-pencil/pull/1028) distinct layer GUIDs, [#1443](https://github.com/open-pencil/open-pencil/pull/1443) Node.js 26 release tooling
- beyonders-studio/initiative: [#2874](https://github.com/beyonders-studio/initiative/pull/2874) native Debian and Alpine servers, [#2912](https://github.com/beyonders-studio/initiative/pull/2912) hourly task repeats, [#2917](https://github.com/beyonders-studio/initiative/pull/2917) date/time correctness
- plhery/peek-delivery-tracker: [#33](https://github.com/plhery/peek-delivery-tracker/pull/33) generic OIDC sign-in, [#65](https://github.com/plhery/peek-delivery-tracker/pull/65) OCI repository names
- cmintey/wishlist: [#592](https://github.com/cmintey/wishlist/pull/592) locale error on signup, [#834](https://github.com/cmintey/wishlist/pull/834) Node 26 with SSR
- community-scripts: [#1242](https://github.com/community-scripts/DevScripts/pull/1242) wishlist app, [#2080](https://github.com/community-scripts/DevScripts/pull/2080) OpenBao, [#2507](https://github.com/community-scripts/DevScripts/pull/2507) Floci
- pingdotgg/t3code: [#18120](https://github.com/pingdotgg/t3code/pull/18120) Forgejo PR watches wake on edited comments
- linode/apl-core (2021): 20+ merged PRs including the new CLI ([#451](https://github.com/linode/apl-core/pull/451))

[All merged PRs](https://github.com/pulls?q=is%3Apr+author%3ADunky13+is%3Amerged)
