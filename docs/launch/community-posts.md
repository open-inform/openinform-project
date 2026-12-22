# Community-specific launch drafts

Check the current venue rules and obtain any required moderator permission
before using these drafts. Add the public demo URL only after the recording
has been published and reviewed. Post each draft once, in the venue it was
written for; do not copy the full set across communities.

## NetDev Slack, NetBox channel

Ask the channel moderators which channel and format are appropriate for a new
open-source plugin announcement. Suggested post:

> I have released OpenInform NetBox Plugin 0.1.1, an AGPL-3.0-only plugin for
> NetBox 4.7+.
>
> It connects to one or more OpenInform controllers, checks database health,
> retrieves device inventory on demand, and displays read-only snapshots. A
> snapshot can link to an existing NetBox device through the `openinform_id`
> custom field. The plugin does not create or change ordinary NetBox
> inventory, and version 0.1.1 has no scheduler.
>
> The release includes a wheel, source distribution, and SHA-256 checksums.
> The release passed 21 isolated tests, and the exact wheel passed 11 tests
> hosted in a disposable NetBox 4.7.0 installation.
>
> I am looking for installation feedback, especially around permissions,
> controller connectivity, and inventory-linking workflows. A demo and
> isolated quick start are available here: https://github.com/open-inform/openinform-project/blob/master/docs/assets/openinform-demo.mp4
>
> Release: https://github.com/open-inform/openinform-netbox/releases/tag/v0.1.1
> Documentation: https://github.com/open-inform/openinform-netbox

## NetBox GitHub Discussions

Do not use the upstream NetBox repository's support forum as an advertising
channel without moderator approval. Suggested permission request:

> Hello. I maintain an independent AGPL-3.0-only NetBox plugin that displays
> read-only inventory from OpenInform controllers and links snapshots to
> existing NetBox devices. Version 0.1.1 supports NetBox 4.7+ and has been
> tested in a disposable NetBox 4.7.0 installation.
>
> Would a short release announcement with a demonstration and a request for
> installation feedback be appropriate in Discussions? If so, which category
> should I use? The project repository is
> https://github.com/open-inform/openinform-netbox.

If approved, adapt the Slack post to the selected category and keep support
requests for OpenInform in its own repository.

## r/selfhosted new-project megathread

Use the current megathread linked from the subreddit, not an old thread found
in search and not a standalone new-project post. Suggested comment:

> **Project name:** OpenInform
>
> **What it does:** An independent, self-hosted switch and wireless controller
> implementing the device-facing UniFi protocol. The optional NetBox plugin
> displays read-only controller inventory and supports manual
> synchronization.
>
> **Initial release:** 0.1.1, licensed AGPL-3.0-only. Linux x64 and ARM64
> packages and a NetBox plugin wheel are available with SHA-256 checksums.
>
> **Try it safely:** DeviceSim demonstrates adoption and provisioning without
> physical hardware. The quick start uses an isolated controller. Real-device
> configuration requires a captured model profile; the initial catalog is
> limited and exact hardware and firmware still need testing.
>
> **Feedback wanted:** Installation reports, exact model-and-firmware results,
> and documentation corrections.
>
> **Demo:** https://github.com/open-inform/openinform-project/blob/master/docs/assets/openinform-demo.mp4
>
> **Release:** https://github.com/open-inform/openinform-project/releases/tag/v0.1.1
>
> OpenInform is independent and is not affiliated with or endorsed by
> Ubiquiti.

## r/Ubiquiti

Permission from the moderators is required before using this draft; current
official rule text could not be retrieved during research. Do not assume that
an open-source license exempts a post from self-promotion rules.

Suggested moderator request:

> Hello. I have released an independent AGPL-3.0-only controller for selected
> UniFi switches and access points, with Linux packages, a device simulator,
> and an explicit model-support catalog. It does not claim to replace the
> official controller generally, and the announcement will clearly identify
> the initial supported profiles and hardware-testing limits.
>
> Would a release announcement with a short synthetic-device demo and a
> request for isolated hardware-testing reports be appropriate for
> r/Ubiquiti? If yes, what flair and disclosure format should I use?
>
> Project: https://github.com/open-inform/openinform-project

If permission is granted:

> **OpenInform 0.1.1: an independent controller for selected UniFi switches
> and APs**
>
> I have published the first coordinated release of OpenInform, an
> AGPL-3.0-only, self-hosted controller implementing the device-facing UniFi
> protocol.
>
> It includes discovery and adoption, configuration provisioning, firmware
> upgrades, a web interface, and an optional NetBox plugin. Routing,
> gateways, VPNs, and Protect, Talk, and Access are outside its scope.
>
> Configuration profiles on the current `master` branch cover
> USW-Aggregation, USW Pro Max 16/24/48, USW Pro Aggregation, USW Enterprise
> 24 PoE, `USWED36`, `ECSAGG`/`USWF066`, `USXG24`, U7 Pro, U7-Pro-XG, U7-Pro-XG-B,
> USM25G8P, and USM25G8 (23 inform identifiers across 15 models), plus
> simulation-only U5G Max Outdoor uplink profiles. A simulator run is not a
> substitute for testing exact hardware and firmware, and unknown models do
> not receive a guessed configuration.
>
> This is an initial technical release, not a general replacement claim for
> the official controller. Use spare hardware on an isolated network with a
> recovery path for evaluation.
>
> Demo: https://github.com/open-inform/openinform-project/blob/master/docs/assets/openinform-demo.mp4
> Release: https://github.com/open-inform/openinform-project/releases/tag/v0.1.1
>
> I am looking for installation reports and exact model-and-firmware results.
> Please do not attach raw captures, device keys, passwords, or private
> network details.
>
> OpenInform is independent and is not affiliated with, endorsed by, or
> sponsored by Ubiquiti.

## Show HN, after external evaluations

Title, within 80 characters:

> Show HN: OpenInform, a self-hosted controller for selected UniFi devices

First comment from the maintainer:

> I built OpenInform to explore how much of the switch and access-point
> management lifecycle could be implemented independently from observed
> device behavior. The 0.1.1 release includes a C#/.NET controller, Linux x64
> and ARM64 packages, and an optional NetBox plugin.
>
> You can try adoption, key rotation, provisioning, and acknowledgement with
> DeviceSim without connecting physical hardware. The demo uses that
> simulator; it is not presented as a hardware test.
>
> The support boundary is deliberate: configuration is generated only for a
> model with a captured profile. Unknown models do not receive an invented
> configuration. The current catalog and its evidence are in the repository.
>
> I would particularly like feedback on the evaluation path, protocol tests,
> and exact model-and-firmware results. Routing, gateways, VPNs, and Protect,
> Talk, and Access are outside scope.
>
> Quick start: https://github.com/open-inform/openinform-project/blob/master/docs/quick-start.md
> Demo: https://github.com/open-inform/openinform-project/blob/master/docs/assets/openinform-demo.mp4
> Release: https://github.com/open-inform/openinform-project/releases/tag/v0.1.1

Submit the runnable project or release, not the launch blog. Be available to
answer questions, disclose your role, and never ask friends or colleagues for
votes or comments.

## Short social post

> OpenInform 0.1.1 is available: an independent, self-hosted controller for
> selected UniFi switches and access points, with Linux packages and an
> optional NetBox plugin.
>
> Try the synthetic-device demo, check the explicit compatibility boundaries,
> and send an isolated installation or exact model-and-firmware report.
>
> https://github.com/open-inform/openinform-project/releases/tag/v0.1.1
>
> Independent project; not affiliated with or endorsed by Ubiquiti.

## Mastodon technical post

> Released OpenInform 0.1.1, an #OpenSource self-hosted switch and wireless
> controller implementing the device-facing UniFi protocol.
>
> Includes #DotNet Linux packages, DeviceSim, and an optional #NetBox plugin
> for read-only inventory and manual synchronization.
>
> This is an initial technical release with a limited captured-profile
> catalog, not a general controller-replacement claim.
>
> https://github.com/open-inform/openinform-project/releases/tag/v0.1.1
>
> Independent; not affiliated with or endorsed by Ubiquiti.

Add the demo link and image alt text when posting. Follow the norms of the
Mastodon instance you use and disclose that it is your project.
