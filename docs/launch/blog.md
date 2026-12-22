# OpenInform 0.1.1: an independent controller for selected UniFi devices

OpenInform is an independent, self-hosted switch and wireless controller. It
implements the device-facing UniFi protocol so compatible Ubiquiti hardware
can be discovered, adopted, configured, monitored, and upgraded without a
separate vendor controller. The `v0.1.1` coordinated release combines
controller `v0.1.0` with NetBox Plugin `v0.1.1` under `AGPL-3.0-only`.

This is an initial release for technical evaluation. It is not a claim of
feature parity with the official UniFi controller. The project focuses on
switches and access points; routing, gateways, NAT, firewalls, VPNs, and the
Protect, Talk, and Access product families are outside its scope.

## What is included

The C#/.NET controller provides device discovery and adoption, configuration
provisioning, firmware upgrades, a browser administration interface, an
authenticated admin API, and optional NetBox synchronization. SQLite is the
default database; MySQL and MariaDB are also supported by the persistence
layer.

OpenInform NetBox Plugin is a separate Python/Django plugin for NetBox 4.7
and later. It configures one or more controller connections, retrieves health
and device information on demand, displays read-only inventory snapshots, and
links those snapshots to existing NetBox devices through the `openinform_id`
custom field. The plugin does not provision devices or autonomously rewrite
NetBox inventory.

Linux x64 and ARM64 controller packages, a plugin wheel and source
distribution, and SHA-256 checksums are attached to the component releases.

## Compatibility is explicit

OpenInform generates a device configuration only when a captured profile
exists for that model. The 0.1.1 release catalog contained USW-Aggregation,
USW-Pro-Max-24, U7-Pro-XG and U7-Pro-XG-B, USM25G8P, and USM25G8. Current
controller `main` (pinned by `master`) expands this to 23 inform identifiers
across 15 models, adding USW Pro Max 16/48, USW Pro Aggregation, USW Enterprise
24 PoE, `USWED36`, `ECSAGG`/`USWF066`, `USXG24`, and U7 Pro, with simulation-only
U5G Max Outdoor uplink profiles. Other switches and access points may be
adopted, but their configuration push is skipped when no captured profile
exists. A profile and a simulator run are not substitutes for testing the
exact physical model and firmware.

For a first hardware evaluation, use a spare device on an isolated network
with a known recovery path. Keep automatic firmware upgrades disabled and
verify the image source, platform, model list, and hash before importing one.

## Try it without a physical device

DeviceSim drives a synthetic USW-Aggregation through adoption, key rotation,
provisioning, and acknowledgement against a live controller. The accompanying
75-second demonstration uses this simulator and a disposable NetBox
installation. It demonstrates controller behavior, not hardware acceptance of
a configuration.

Start with the [evaluation quick start](../quick-start.md). It covers package
verification, a disposable controller, DeviceSim, and the NetBox plugin. The
demo script and screenshots are available in the launch kit for anyone who
wants to reproduce the presentation.

## Security and deployment boundaries

Every admin API request requires a bearer key, and an unconfigured admin key
fails closed. Device-facing inform, status, identity, health, and firmware
endpoints are not private administrative interfaces. Restrict those listeners
to trusted device and management networks, use HTTPS for non-loopback admin
connections, and do not expose them directly to the internet.

The plugin's controller token is stored unencrypted in the NetBox database so
it can authenticate during synchronization. Protect that database and its
backups, and limit who can change controller configuration.

## What would help next

- Install the release in an isolated environment and report what worked or
  where the instructions stopped being clear.
- Test a supported model and firmware on spare hardware with a recovery path.
- Improve documentation, tests, device evidence handling, and the simulator.
- Try the NetBox plugin and report workflow or permissions problems.

Please do not post admin keys, device authkeys, wireless passphrases, customer
data, private addresses, or raw captures. The project has a deterministic
scrubbing and review workflow for protocol fixtures, and a private security
reporting channel for vulnerabilities.

## Project links

- [Coordinated v0.1.1 release](https://github.com/open-inform/openinform-project/releases/tag/v0.1.1)
- [OpenInform controller](https://github.com/open-inform/openinform)
- [OpenInform NetBox Plugin](https://github.com/open-inform/openinform-netbox)
- [Evaluation quick start](../quick-start.md)
- [Contributing](https://github.com/open-inform/openinform-project/blob/master/CONTRIBUTING.md)
- [Security policy](https://github.com/open-inform/openinform-project/blob/master/SECURITY.md)

OpenInform is independent and is not affiliated with, endorsed by, or
sponsored by Ubiquiti Inc. Ubiquiti and UniFi are trademarks of Ubiquiti Inc.

---

## LinkedIn adaptation

I have published OpenInform 0.1.1, an independent, self-hosted switch and
wireless controller implementing the device-facing UniFi protocol.

The initial release includes a C#/.NET controller, Linux x64 and ARM64
packages, and an optional NetBox plugin for read-only inventory snapshots and
manual synchronization. It is an early technical release, with an explicit
model-profile catalog rather than a claim of general UniFi controller
replacement.

A 75-second demo uses a synthetic device and disposable NetBox installation
to show adoption, provisioning, and inventory synchronization. DeviceSim
makes it possible to evaluate the controller without changing physical
hardware.

I am looking for isolated installation reports, exact model-and-firmware
compatibility results, documentation feedback, and contributions.

Coordinated release:
https://github.com/open-inform/openinform-project/releases/tag/v0.1.1

OpenInform is not affiliated with, endorsed by, or sponsored by Ubiquiti.
Ubiquiti and UniFi are trademarks of Ubiquiti Inc.

#OpenSource #NetworkAutomation #NetBox #SelfHosted #DotNet

## Technical follow-up article outline

Title: **Building an interoperable controller from observed device behavior**

1. Explain the interoperability problem and why device model, firmware, and
   protocol version must remain distinct.
2. Describe discovery, inform envelopes, authenticated message handling, and
   adoption at the level already documented publicly.
3. Show why configuration profiles come from observed evidence, not marketing
   names or inferred hardware similarity.
4. Explain deterministic fixture scrubbing, collision checks, golden tests,
   and DeviceSim. Clearly separate simulated evidence from hardware results.
5. Discuss protocol-version compatibility, configuration acknowledgement, and
   the firmware-download trust boundary.
6. Close with the reviewable ways to contribute: installation reports,
   sanitized evidence, tests, and documentation.

Before publishing this article, review every protocol statement against the
public documentation and every example against the privacy policy. Do not
publish vendor firmware, proprietary controller code, raw customer captures,
or unreviewed remap tables.
