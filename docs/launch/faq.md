# Public launch FAQ

Use these answers as a starting point for launch discussions. Update them when
the implementation or its verified compatibility changes.

## Is OpenInform a replacement for the UniFi controller?

Not as a general claim. OpenInform 0.1.1 implements selected switch and
access-point management functions and has a limited catalog of captured
configuration profiles. Routing, gateways, NAT, firewalls, VPNs, and Protect,
Talk, and Access are outside scope. Evaluate the exact function, model, and
firmware you need on spare hardware.

## Which devices are supported?

The published 0.1.1 package's captured-profile catalog contains USW-Aggregation,
USW-Pro-Max-24, U7-Pro-XG and U7-Pro-XG-B, USM25G8P, and USM25G8. Controller
`main` (pinned by this repository's `master` branch) expands the catalog to 23
inform identifiers across 15 models: it adds USW Pro Max 16, USW Pro Max 48,
USW Pro Aggregation, USW Enterprise 24 PoE, `USWED36`, `ECSAGG`/`USWF066`,
`USXG24`, and U7 Pro (`U7PRO`, `U7-Pro`), plus simulation-only U5G Max Outdoor
uplink profiles. USW Pro Max 16 and U7 Pro have additional hardware migration
evidence; several other entries are capture-tested only. Other switches and
access points may be adopted, but OpenInform skips configuration provisioning
when no profile exists. A captured profile is not a guarantee for every
firmware version or hardware revision. See the
[controller supported-models table](https://github.com/open-inform/openinform/blob/main/README.md#supported-models)
and the model catalog and fixture references for the source of truth.

## Does the demo prove that physical hardware works?

No. The demo uses DeviceSim's synthetic USW-Aggregation. It demonstrates the
controller's adoption and provisioning lifecycle. Hardware acceptance requires
an isolated test of the exact device and firmware with a recovery path.

## Can I try it without a device?

Yes. Build the separate DeviceSim tool and point it at an isolated controller.
The evaluation quick start explains the requirements and commands. Do not use
its optional decrypted-capture output in a public recording without following
the fixture-scrubbing process.

## Does the NetBox plugin synchronize NetBox back to devices?

No. The plugin retrieves controller health and inventory on demand, stores
read-only snapshots, and links them to existing NetBox devices. Version 0.1.1
has no scheduler and does not provision devices or create and update ordinary
NetBox inventory. The controller's separate C# integration is the optional
automatic NetBox writer.

## Is it safe to expose OpenInform to the internet?

Do not expose its device-facing listener or admin API directly to the
internet. All admin API operations require an API key, but device-facing
status, identity, health, inform, and firmware endpoints have a different
trust role. Restrict listeners to trusted networks and use HTTPS for
non-loopback admin traffic. Report suspected vulnerabilities through the
private security channel, not a public thread.

## Does the project include Ubiquiti firmware or controller code?

No. The repositories use observed network traffic, controller-generated
diagnostic outputs, interoperability testing, and AI-assisted analysis.
Firmware images are operator-managed deployment data. Import only images whose
source, platform, model list, and redistribution terms you have verified.

## What is the license?

The controller and OpenInform NetBox Plugin are `AGPL-3.0-only`. Read the
component licenses and notices for their exact terms. This launch material is
not legal advice.

## Is the project affiliated with Ubiquiti?

No. OpenInform is independent and is not affiliated with, endorsed by, or
sponsored by Ubiquiti Inc. Ubiquiti and UniFi are Ubiquiti Inc. trademarks,
used to describe compatibility.

## How can I help?

Start with the isolated quick start. Report the release version, environment,
exact model and firmware, expected result, observed result, and a minimal
reproduction. Documentation corrections, tests, and DeviceSim improvements
are also useful. Never include credentials, device keys, customer information,
private addresses, or raw captures in a public report.

## Is this production ready?

Version 0.1.1 is an initial technical release. Its automated tests and release
smoke tests passed, and the exact plugin wheel passed tests in a disposable
NetBox 4.7.0 installation. Those results do not establish suitability for your
production network. Evaluate it in isolation and make that decision from your
own requirements and hardware tests.
