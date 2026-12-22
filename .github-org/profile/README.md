# OpenInform

**Sovereign control for organizations that rely on Ubiquiti hardware.**

OpenInform is an independent, open-source, self-hosted controller for supported
switches and access points. It centralizes discovery, adoption, configuration, monitoring,
and firmware lifecycle management so network teams can operate their
infrastructure without depending on a separate vendor controller.

Firmware upgrades use controller-hosted images, checksum metadata,
one-device-at-a-time execution per site, and explicit progress and failure
states. SSH administration uses named users, MFA, unique per-device keys,
host-key verification, and auditable sessions, with model-specific hardening
gates before enforcement. These controls support staged rollouts, recovery,
and reduced risk of unauthorized root and SSH access; they are not a guarantee
against every firmware failure or unknown backdoor.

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

## Initial-release and current boundaries

The tagged 0.1.1 coordinated release combines controller 0.1.0 with NetBox
Plugin 0.1.1 for technical evaluation. Controller development on `main`
also adds key-preserving migration to and from a co-located UniFi controller.
Configuration is generated only for models with captured profiles. The current
`master` branch records that controller `main` build, expanding the initial
six-model catalog to 23 inform identifiers across 15 models: USW-Aggregation,
USW Pro Max 16/24/48, USW Pro Aggregation, USW Enterprise 24 PoE, `USWED36`,
ECS aggregation (`ECSAGG`, `USWF066`), `USXG24`, U7 Pro (`U7PRO`, `U7-Pro`),
U7-Pro-XG and U7-Pro-XG-B, USM25G8P, and USM25G8, plus simulation-only U5G Max
Outdoor uplink profiles. Other switches and access points may be adopted, but
unknown models do not receive a guessed configuration. See the
[controller supported-models table](https://github.com/open-inform/openinform/blob/main/README.md#supported-models)
for which models are hardware-verified versus capture-tested or simulated.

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
