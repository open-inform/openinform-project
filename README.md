# OpenInform Project

OpenInform is a self-hosted controller for network switches and wireless
access points. It implements the device-facing UniFi protocol so compatible
Ubiquiti hardware can be discovered, adopted, configured, monitored, and
upgraded without relying on a separate vendor controller.

The controller focuses on switches and access points. Routing, gateways,
NAT, firewalls, VPNs, and the Protect, Talk, and Access product families are
outside its scope.

This repository is the parent integration project. It records compatible
versions of the OpenInform components as git submodules and holds their
shared project documentation. Component implementation lives in the
submodules, not in this repository.

## Components

| Submodule | Purpose | Status |
|---|---|---|
| [`openinform/`](openinform/) | C#/.NET controller: device protocol, adoption, configuration, admin API, web interface, persistence, and tests | Functional implementation |
| [`openinform-netbox/`](openinform-netbox/) | Python/Django plugin for read-only OpenInform inventory, manual synchronization, and NetBox device links | Initial NetBox 4.7+ implementation |

## Getting started

Clone the parent repository and initialize its submodules:

```sh
git clone --recurse-submodules https://github.com/open-inform/openinform-project.git
cd openinform-project
```

For an existing clone, initialize the submodules with:

```sh
git submodule update --init --recursive
```

The OpenInform controller requires the .NET 10 SDK. Build and test it from
its submodule:

```sh
cd openinform
dotnet test OpenInform.sln
```

See [`openinform/README.md`](openinform/README.md) for controller setup and
[`openinform/docs/device-support.md`](openinform/docs/device-support.md) for
the complete new-device workflow. The plugin requires Python 3.12 or later
and NetBox 4.7 or later. Its isolated unit tests run without NetBox:

```sh
cd openinform-netbox
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/python -m unittest discover -s tests -t . -v
```

See [`openinform-netbox/docs/development.md`](openinform-netbox/docs/development.md)
for package, lint, and disposable NetBox-hosted tests.

## Working on the project

Make implementation changes in the appropriate submodule. After committing
them there, update the parent's submodule entry so the parent records the
intended component version. Changes to the parent repository alone do not
change a submodule's contents.

See [`AGENTS.md`](AGENTS.md) for repository ownership, testing, and
documentation conventions. Project policies are in [CONTRIBUTING.md](CONTRIBUTING.md),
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
