# OpenInform

**Independent, self-hosted switch and wireless control, with optional NetBox inventory.**

OpenInform implements the device-facing UniFi protocol so compatible Ubiquiti
switches and access points can be discovered, adopted, configured, monitored,
and upgraded without relying on a separate vendor controller.

[Evaluate v0.1.1](https://github.com/open-inform/openinform-project/blob/master/docs/quick-start.md) |
[Watch the demo](https://github.com/open-inform/openinform-project/blob/master/docs/assets/openinform-demo.mp4) |
[Coordinated release](https://github.com/open-inform/openinform-project/releases/tag/v0.1.1)

![OpenInform controller displaying a synthetic DeviceSim switch and the NetBox plugin displaying its synchronized inventory](../assets/openinform-overview.png)

## Two components, one coordinated release

- **[OpenInform](https://github.com/open-inform/openinform):** a C#/.NET
  controller with device discovery and adoption, configuration provisioning,
  firmware upgrades, an authenticated admin API, a browser interface, and
  DeviceSim.
- **[OpenInform NetBox Plugin](https://github.com/open-inform/openinform-netbox):**
  a Python/Django plugin for NetBox 4.7+, with controller health checks,
  read-only inventory snapshots, manual synchronization, and links to
  existing NetBox devices.

The plugin does not provision devices or autonomously rewrite NetBox
inventory. The controller's separate C# integration is the optional automatic
NetBox writer.

## Initial-release boundaries

The 0.1.1 coordinated release combines controller 0.1.0 with NetBox Plugin
0.1.1 for technical evaluation. Configuration is generated only
for models with captured profiles. The initial catalog contains
USW-Aggregation, USW-Pro-Max-24, U7-Pro-XG and U7-Pro-XG-B, USM25G8P, and
USM25G8. Other switches and access points may be adopted, but unknown models
do not receive a guessed configuration.

The demo uses synthetic DeviceSim data, not physical hardware. For real
hardware, use a spare device on an isolated network with a known-good
controller and a documented recovery path. Routing, gateways, NAT, firewalls,
VPNs, and Protect, Talk, and Access are outside scope.

## Add support for a new device

Start with the [device onboarding cookbook](https://github.com/open-inform/openinform/blob/main/docs/device-onboarding-cookbook.md).
It covers pre-adoption captures, existing-key migration, verified local
firmware, and hardware acceptance checks. The worked U5G Max Outdoor example
includes a cached-firmware upgrade that OpenInform completed over the
management IPv4 network after UniFi reported download failures.

Configuration profiles require a separate evidence and golden-test process in
the [model support guide](https://github.com/open-inform/openinform/blob/main/docs/device-support.md).
Successful adoption alone does not make an unknown model safe to provision.
Each public repository includes an `AGENTS.md` with its build, test, security,
and ownership guidance for coding agents.

## Evaluate and contribute

Start with the [evaluation quick start](https://github.com/open-inform/openinform-project/blob/master/docs/quick-start.md).
It includes published-package checksums, DeviceSim, and the NetBox plugin.

Useful contributions include installation reports, exact
model-and-firmware results, documentation corrections, tests, and DeviceSim
improvements. Never post credentials, device authkeys, wireless passphrases,
customer data, private addresses, or raw captures.

[Contributing](https://github.com/open-inform/openinform-project/blob/master/CONTRIBUTING.md) |
[Security policy](https://github.com/open-inform/openinform-project/blob/master/SECURITY.md) |
[Launch materials](https://github.com/open-inform/openinform-project/tree/master/docs/launch)

OpenInform is independent and is not affiliated with, endorsed by, or
sponsored by Ubiquiti Inc. Ubiquiti and UniFi are Ubiquiti Inc. trademarks.
Both components are licensed under `AGPL-3.0-only`.
