# OpenInform launch kit

Prepared on 2026-12-08 for the public `v0.1.1` coordinated release, which
combines controller `v0.1.0` with NetBox Plugin `v0.1.1`. Nothing in this
folder has been posted to an external community. It is a set of drafts and
operating instructions for the project owner.

## Launch position

OpenInform is an independent, self-hosted switch and wireless controller
implementing the device-facing UniFi protocol. The initial release combines
the C#/.NET controller with an optional Python/Django plugin for NetBox 4.7
and later.

The launch goal is useful external evaluation, not a claim that OpenInform is
a general replacement for the official UniFi controller. Lead with what can
be tried, show the supported scope, and ask for specific installation and
compatibility results.

Use "OpenInform" for the controller, "OpenInform NetBox Plugin" for the
plugin, and "I" for announcements from the current maintainer. Ubiquiti and
UniFi are Ubiquiti Inc. trademarks. The project is independent and is not
affiliated with, endorsed by, or sponsored by Ubiquiti.

## Materials

| Artifact | Purpose |
| --- | --- |
| [Evaluation quick start](../quick-start.md) | Published-package installation, DeviceSim, and NetBox evaluation |
| [Demo script and storyboard](demo-script.md) | A 75-second synthetic-device demonstration and recording checklist |
| [Technical launch article](blog.md) | Long-form project-owned announcement and LinkedIn adaptation |
| [Community posts](community-posts.md) | Tailored copy for NetBox, self-hosted, UniFi, and Show HN audiences |
| [Outreach plan](outreach-plan.md) | Researched venues, restrictions, sequence, and moderator requests |
| [Outreach tracker](outreach-tracker.csv) | Record permission, publication, and useful responses without personal data |
| [Frequently asked questions](faq.md) | Accurate answers about scope, security, compatibility, and licensing |
| [Contribution issues](contribution-issues.md) | Three bounded first issues and a device-report intake proposal |
| [Media guide](media.md) | Captured assets, accessibility, privacy, and replacement instructions |

## Before publication

1. Enable GitHub Discussions on the parent repository. Create a **Device
   reports** category using the form in `.github/DISCUSSION_TEMPLATE/`, and a
   **General** category for questions. Keep security reports in GitHub's
   private vulnerability-reporting flow.
2. Pin the evaluation quick start in Discussions. Publish only the first
   issues the maintainer is prepared to review.
3. Keep the demo's synthetic data label and transcript with every copy. If a
   faster external video host is used, add that public URL to both READMEs and
   retain the repository fallback.
4. Ask about undocumented channel rules before posting. A relevant audience
   is not permission to promote a project.
5. Publish the NetBox announcement first. Respond to questions with exact
   versions and limitations rather than general compatibility assurances.
6. Use the current new-project megathread on `r/selfhosted`. Do not make a
   standalone promotional post for this newly released project.
7. Hold Show HN until a few people outside the project have installed it and
   the maintainer can respond to technical questions for several hours.

## Suggested GitHub metadata

Parent repository description:

> Coordinated releases and documentation for OpenInform, an independent self-hosted switch and wireless controller with an optional NetBox plugin.

Controller description:

> Independent self-hosted switch and wireless controller implementing the device-facing UniFi protocol. C#/.NET, AGPL-3.0-only.

Plugin description:

> Read-only OpenInform controller inventory, manual synchronization, and device links for NetBox 4.7+. AGPL-3.0-only.

Suggested topics, applied where relevant: `openinform`, `self-hosted`,
`network-automation`, `unifi`, `netbox`, `netbox-plugin`, `dotnet`, `csharp`,
`django`, `networking`, `interoperability`.

Set the coordinated release page as the parent repository's website. Leave
repository social-preview images explicit rather than relying on a random
README image.

## Launch follow-up

Publish a short installation walkthrough after the first external questions,
a NetBox integration walkthrough after plugin feedback, and a technical
article about protocol interoperability after legal and privacy review.
Regularly report tested model, firmware, OpenInform version, and observed
result. Do not infer support for an entire product family from one device.

Measure completed evaluations, actionable installation reports, reproducible
device reports, documentation corrections, and repeat contributors. Stars and
post views are secondary. Update the tracker with counts and dates, not
usernames, email addresses, private network details, or capture contents.

The demo uses synthetic DeviceSim data and a disposable NetBox installation.
No physical-device demonstration, independent user testimonial, or broad
production-readiness claim is implied by these materials.
