# OpenInform

**Independent, self-hosted switch and wireless control, with optional NetBox inventory.**

OpenInform implements the device-facing UniFi protocol so compatible Ubiquiti
switches and access points can be discovered, adopted, configured, monitored,
and upgraded without relying on a separate vendor controller.

**Version 0.1.1 was a coordinated patch release** combining controller
0.1.0 with NetBox Plugin 0.1.1. The `master` branch of this repository now
records a newer controller `main` commit with substantially expanded switch
and access-point support; a new tagged release has not been cut yet. OpenInform
remains an initial technical release, not a claim of feature parity with the
official UniFi controller. Evaluate your exact model and firmware on spare
hardware before considering any production use.

[Evaluation quick start](docs/quick-start.md) |
[Device onboarding cookbook](https://github.com/open-inform/openinform/blob/main/docs/device-onboarding-cookbook.md) |
[Coordinated v0.1.1 release](https://github.com/open-inform/openinform-project/releases/tag/v0.1.1) |
[Controller source](https://github.com/open-inform/openinform) |
[NetBox plugin](https://github.com/open-inform/openinform-netbox) |
[Launch kit](docs/launch/README.md)

![OpenInform dashboard showing a synthetic DeviceSim USW-Aggregation in the Adopted state](docs/assets/controller-dashboard.png)

## See it run

The 75-second demonstration shows the controller, DeviceSim's synthetic
USW-Aggregation, and a read-only inventory snapshot in disposable NetBox 4.7.
It does not show physical-hardware acceptance of a configuration.

[Watch the demonstration](docs/assets/openinform-demo.mp4) |
[Read the demo transcript](docs/launch/demo-script.md)

## What is included

- **OpenInform controller:** C#/.NET device protocol, adoption,
  configuration provisioning, firmware upgrades, authenticated admin API,
  browser interface, persistence, and DeviceSim.
- **OpenInform NetBox Plugin:** Python/Django support for NetBox 4.7+, with
  multiple controller configurations, health checks, read-only inventory
  snapshots, manual synchronization, and links to existing NetBox devices.

The controller's separate C# NetBox integration is the optional automatic
NetBox writer. The plugin does not provision devices or autonomously rewrite
NetBox inventory.

## Compatibility and safety boundaries

Configuration is generated only for a model with a captured profile. The
`master` branch pins a controller `main` commit whose profile catalog covers
23 inform identifiers across 15 distinct models:

- **Switches:** USW-Aggregation (`USW-Aggregation`), USW Pro Max 24
  (`USW-Pro-Max-24`, `USPM24`), USW Pro Max 16 (`USW-Pro-Max-16`, `USPM16`),
  USW Pro Max 48 (`USW-Pro-Max-48`, `USPM48`), USW Pro Aggregation
  (`USW-Pro-Aggregation`, `USAGGPRO`), USW Enterprise 24 PoE
  (`USW-Enterprise-24-PoE`, `US624P`), the `USWED36` board profile, ECS
  aggregation (`ECSAGG`, `USWF066`), the `USXG24` board profile, and USW Flex
  2.5G 8 (`USM25G8` non-PoE and `USM25G8P` PoE).
- **Access points:** U7-Pro-XG and U7-Pro-XG-B (`U7-Pro-XG`, `U7-Pro-XG-B`)
  and U7 Pro (`U7PRO`, `U7-Pro`, using a per-device migration profile that
  preserves radios, SSIDs, and mesh settings).
- **Simulation only:** U5G Max Outdoor (`U5G-Max-Outdoor`, `U5GMAXO`) mobile
  uplink provisioning with per-box authenticated lease and rollback events;
  live modem passthrough is not yet validated.

Hardware-verified switch migration covers USW-Pro-Max-16. U7 Pro forward
adoption, configuration acknowledgement, key preservation, and independent
rollback recovery have also been verified on hardware. Several other switch
profiles are currently validated by captured goldens rather than hardware
apply tests. The full evidence-level matrix is in the
[controller README](https://github.com/open-inform/openinform#supported-models).
Other switches and access points may be adopted, but OpenInform skips their
configuration push when no profile exists. A simulator run does not establish
physical-device compatibility.

The combined controller on `master` also adds key-preserving moves in both
directions to a co-located UniFi controller (`POST /api/devices/{mac}/migrate`),
including UniFi `cancel-migrate` cleanup on return, and expanded per-port
intent (VLAN lists, PoE, mirror destination, speed/duplex, STP, LLDP-MED, port
security, and per-device etherlight colors). The published `v0.1.1` packages
predate these additions.

The controller focuses on switches and access points, with simulated U5G
uplink management. Routing, gateways, NAT, firewalls, VPNs, and the Protect,
Talk, and Access product families are outside its scope.

Use a spare device on an isolated network with a known-good controller and a
documented factory-reset path. Do not expose device-facing listeners or the
admin API directly to the internet. Read the
[controller security guidance](https://github.com/open-inform/openinform#admin-and-device-http-surfaces)
and [device-support workflow](https://github.com/open-inform/openinform/blob/main/docs/device-support.md).

## Start evaluating

The [quick start](docs/quick-start.md) uses the published packages, verifies
their SHA-256 checksums, and offers both DeviceSim and disposable NetBox
paths. The controller packages are self-contained for Linux x64 and ARM64;
the target host does not need a separate .NET runtime.

For a source build, clone this repository with its submodules:

```sh
git clone --recurse-submodules https://github.com/open-inform/openinform-project.git
cd openinform-project
```

For an existing clone, run `git submodule update --init --recursive`.

The controller requires .NET SDK 10.0.115 or a later patch in the 10.0.1xx
band. Build and test it from `openinform/`:

```sh
dotnet test OpenInform.sln
```

The plugin requires Python 3.12 or later and NetBox 4.7 or later. Its
isolated tests run without NetBox:

```sh
cd openinform-netbox
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/python -m unittest discover -s tests -t . -v
```

See the [controller documentation](https://github.com/open-inform/openinform)
and [plugin development guide](https://github.com/open-inform/openinform-netbox/blob/main/docs/development.md)
for component-specific instructions.

## Contribute

Useful first contributions are installation reports, exact
model-and-firmware results, documentation corrections, tests, and DeviceSim
improvements. Do not post credentials, device authkeys, wireless passphrases,
customer information, private addresses, or raw captures.

New-device work starts with the [device onboarding cookbook](https://github.com/open-inform/openinform/blob/main/docs/device-onboarding-cookbook.md).
Each repository also has an `AGENTS.md` with its implementation ownership,
required checks, and security boundaries for coding agents.

- [Open an installation report](https://github.com/open-inform/openinform-project/issues/new?template=installation-report.yml)
- [Read the contribution guide](CONTRIBUTING.md)
- [Review proposed first issues](docs/launch/contribution-issues.md)
- [Report a security issue privately](SECURITY.md)

This parent repository records compatible component versions as git
submodules. Implementation changes belong in the component that owns them;
update the parent only after the intended component commit exists.

Project policies are in [CONTRIBUTING.md](CONTRIBUTING.md),
[GOVERNANCE.md](GOVERNANCE.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and
[SECURITY.md](SECURITY.md).

## Independence and licensing

OpenInform is independent and is not affiliated with, endorsed by, or
sponsored by Ubiquiti Inc. UniFi and Ubiquiti are trademarks of Ubiquiti
Inc.; they are used only to describe device compatibility.

Protocol research and implementation use observed network traffic,
controller-generated diagnostic outputs, interoperability testing, and
AI-assisted analysis. No Ubiquiti software or firmware is included. See the
[`openinform` compatibility statement](openinform/README.md).

Both components are licensed under the GNU Affero General Public License,
version 3.0 only (`AGPL-3.0-only`). See [`openinform/LICENSE`](openinform/LICENSE)
and [`openinform-netbox/LICENSE`](openinform-netbox/LICENSE).
