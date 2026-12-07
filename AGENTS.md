# Working in the OpenInform project

This repository coordinates OpenInform components through git submodules.
The parent repository holds shared documentation and records which component
versions belong together. Implementation code belongs in the component that
owns it.

## Repository layout

- `openinform/` - the C#/.NET controller, device protocol, admin API, web
  interface, persistence, and tests.
- `openinform-netbox/` - the Python/Django NetBox plugin for controller
  configuration, read-only inventory snapshots, manual synchronization, and
  links to existing NetBox devices. The controller's C# integration remains
  the only automatic NetBox writer.

Each submodule is an independent git repository with its own history. Work
inside a submodule when changing that component. Update the parent's
submodule entry only after the component commit that should be recorded
exists.

The parent currently has no configured remote. Do not add a remote or push
anything without an explicit request. Follow the configured git policy:
leave commits for human confirmation rather than committing automatically.

## Changes and tests

Keep changes within the component that owns the behavior. Do not duplicate
controller implementation into the NetBox plugin, or plugin implementation
into the controller. If the components need a new interface, document its
contract and keep each side's responsibilities clear.

After changing the controller, run from `openinform/`:

```sh
dotnet test OpenInform.sln
```

The controller uses the .NET 10 SDK. For the NetBox plugin, use Python 3.12
or later and run its isolated checks from `openinform-netbox/`:

```sh
.venv/bin/python -m unittest discover -s tests -t . -v
.venv/bin/ruff check .
.venv/bin/python -m build
```

Create `.venv` and install `.[dev]` as described in the plugin's development
guide first. Run its NetBox-hosted tests only in a disposable NetBox 4.7+
installation. Never run them against a production database.

For coordinated changes across components, test each changed component and
verify that the parent records the intended submodule commits. Do not claim
a component works from tests run in another repository.

## Documentation and public artifacts

Use "OpenInform" for the controller and "OpenInform NetBox Plugin" for the
plugin. Describe device compatibility accurately. Ubiquiti and UniFi are
Ubiquiti Inc. trademarks; the project is independent and is not affiliated
with, endorsed by, or sponsored by Ubiquiti.

Protocol research and implementation use observed network traffic,
controller-generated diagnostic outputs, interoperability testing, and
AI-assisted analysis. Do not include third-party controller software or
firmware in these repositories.

Keep public documentation consistent with implemented behavior. Mark planned
features as planned. Documentation and links in a repository must work from
the files available in that repository or from public URLs.

Never commit credentials, private host details, raw captures containing
customer data, real device authentication keys, or private network
identifiers. Scrub fixture data and review new public artifacts for private
material before publishing them.

## Private material

Local research, private captures, credentials, and reference packages are not
part of this project. A fresh clone of the parent and its submodules must
remain usable without them. Do not add dependencies on local material or copy
private content into either submodule.
