# OpenInform 0.1.1 evaluation quick start

This guide evaluates the published controller on an isolated Linux host, then
connects the optional NetBox plugin. It is not a production deployment guide.
The OpenInform 0.1.1 coordinated release combines controller 0.1.0 with NetBox
Plugin 0.1.1 and seeks independent installation and hardware-compatibility reports.

Start with DeviceSim if you want to explore without changing a physical
device. For real hardware, use a spare device on an isolated test network with
physical access and a documented factory-reset path. Keep a known-good
controller available for recovery.

## Choose an evaluation path

| Path | What it demonstrates | What it does not demonstrate |
| --- | --- | --- |
| DeviceSim | Adoption, key rotation, provisioning, and acknowledgement using a synthetic USW-Aggregation | Hardware acceptance of the generated configuration |
| Spare physical device | Behavior of your exact model and firmware with OpenInform | Support for other models or firmware |
| NetBox plugin | Controller health, read-only inventory snapshots, manual synchronization, and links to existing NetBox devices | Device provisioning or automatic NetBox writes by the plugin |

A captured model profile is required before OpenInform generates a model's
configuration. The published `0.1.1` package evaluated in this guide contains
USW-Aggregation, USW-Pro-Max-24, U7-Pro-XG and U7-Pro-XG-B, USM25G8P, and
USM25G8. A current `main` build recorded by this repository's `master` branch
expands the catalog to 23 inform identifiers across 15 models, adding USW Pro
Max 16, USW Pro Max 48, USW Pro Aggregation, USW Enterprise 24 PoE, `USWED36`,
`ECSAGG`/`USWF066`, `USXG24`, and U7 Pro, plus simulation-only U5G uplink
provisioning. See the
[controller supported-models table](https://github.com/open-inform/openinform/blob/main/README.md#supported-models)
for evidence levels. Other switches and access points may be adopted, but
OpenInform skips their configuration push when no captured profile exists.

Read the [controller security guidance](https://github.com/open-inform/openinform#admin-and-device-http-surfaces),
[model-support workflow](https://github.com/open-inform/openinform/blob/main/docs/device-support.md),
and [firmware guidance](https://github.com/open-inform/openinform/blob/main/docs/firmware-upgrades.md)
before testing physical hardware. Disable automatic firmware upgrades for an
initial evaluation. Import only an image whose source, platform, model list,
and hash you have verified.

## Install the controller package

Requirements:

- Linux on x86_64 or ARM64 with glibc.
- `curl`, `tar`, and a SHA-256 checksum utility.
- The ICU runtime supplied by your distribution, in the `libicu` package
  family. Package names differ between distributions. The release smoke test
  used `libicu78` on Ubuntu 26.04; this does not establish compatibility with
  every distribution.
- A device-reachable management address if you will connect physical devices.

Choose your architecture and download the package and checksums. These
commands select only the matching package for verification.

```sh
VERSION=v0.1.0
case "$(uname -m)" in
  x86_64) RID=linux-x64 ;;
  aarch64|arm64) RID=linux-arm64 ;;
  *) printf 'Unsupported evaluation architecture\n' >&2; exit 1 ;;
esac
BASE_URL="https://github.com/open-inform/openinform/releases/download/$VERSION"
curl --fail --location --remote-name "$BASE_URL/openinform-$VERSION-$RID.tgz"
curl --fail --location --remote-name "$BASE_URL/SHA256SUMS"
grep "openinform-$VERSION-$RID.tgz\$" SHA256SUMS | sha256sum --check -
```

Extract into a new directory and change into it:

```sh
mkdir "openinform-$VERSION"
tar --extract --gzip --file "openinform-$VERSION-$RID.tgz" \
  --directory "openinform-$VERSION"
cd "openinform-$VERSION"
```

The package is self-contained: the .NET runtime does not need to be installed
separately. It contains the server, its web interface, and third-party notices.

## Start an isolated evaluation instance

Set an administrator key in the current shell. `read -s` keeps the value off
the screen; the variable remains available to processes started from this
shell. For a real deployment, inject the key through your secret manager
instead.

```sh
read -rsp 'New evaluation admin key: ' OPENINFORM_ADMIN_KEY; printf '\n'
export OPENINFORM_ADMIN_KEY
export Admin__ApiKey="$OPENINFORM_ADMIN_KEY"
```

Replace `192.0.2.10` below with the evaluation host's address on the device
network. Do not copy the documentation address into a real configuration.

```sh
export ASPNETCORE_URLS='http://0.0.0.0:8080'
export OpenInform__InformUrl='http://192.0.2.10:8080/inform'
export OpenInform__Discovery__Enabled='false'
export Database__ConnectionString='Data Source=./openinform.db'
./OpenInform.Server
```

The listener address and inform URL ports must agree. Discovery is disabled
in this minimal example so evaluation starts with manual device
configuration. See the controller README before enabling UDP discovery.

The server applies pending database migrations at startup. Keep the database
and any firmware store on persistent storage for anything beyond a disposable
evaluation.

## Open the interface and check the API

Open `http://192.0.2.10:8080` from a machine on the isolated management
network and enter the evaluation admin key. The browser stores it only for
the current tab's session.

From the shell where the key is set:

```sh
curl --fail http://127.0.0.1:8080/healthz/db
curl --fail --header "Authorization: Bearer $OPENINFORM_ADMIN_KEY" \
  http://127.0.0.1:8080/api/devices
```

The first request reports the database provider and connectivity. The second
requires the admin key. Use an HTTPS reverse proxy for any non-loopback admin
connection. Do not expose the device-facing listener or admin API directly to
the internet. Device status, identity, health, and firmware-download endpoints
are outside admin authentication; restrict them to trusted networks.

## Explore with DeviceSim

DeviceSim is a separate development tool, not part of the release archive.
It uses the controller API and drives a synthetic USW-Aggregation through its
lifecycle. A successful run proves controller behavior, not physical-device
compatibility.

On a development machine with .NET SDK 10.0.115 or a later patch in the
10.0.1xx band:

```sh
git clone --branch v0.1.0 --depth 1 https://github.com/open-inform/openinform.git
cd openinform
dotnet restore tools/OpenInform.DeviceSim/OpenInform.DeviceSim.csproj --locked-mode
export OPENINFORM_ADMIN_KEY='the-key-for-your-isolated-controller'
dotnet run --project tools/OpenInform.DeviceSim -- http://192.0.2.10:8080
```

Do not paste a real key into this example. Set the environment variable using
the same prompt method shown above. The optional second DeviceSim argument
captures decrypted protocol data and newly generated device keys. Omit it for
a public demonstration. Never publish its capture directory without following
the project's scrubbing and review process.

## Add the NetBox plugin

Use plugin 0.1.1 or later. The original 0.1.0 wheel is superseded because its
inventory pages could fail to render when devices were present.

Use a disposable NetBox 4.7 or later installation for the first evaluation.
Install the wheel into the same Python environment as NetBox:

```sh
VERSION=v0.1.1
BASE_URL="https://github.com/open-inform/openinform-netbox/releases/download/$VERSION"
curl --fail --location --remote-name \
  "$BASE_URL/openinform_netbox-0.1.1-py3-none-any.whl"
curl --fail --location --remote-name "$BASE_URL/SHA256SUMS"
grep 'openinform_netbox-0.1.1-py3-none-any.whl$' SHA256SUMS | sha256sum --check -
python -m pip install openinform_netbox-0.1.1-py3-none-any.whl
```

Add the plugin to the NetBox configuration:

```python
PLUGINS = [
    "openinform_netbox",
]
```

Apply its migrations from the NetBox directory and restart NetBox using the
installation's process manager:

```sh
python manage.py migrate openinform_netbox
```

In NetBox, open **Plugins > OpenInform controllers**, add the controller URL
and API key, then select **Synchronize now**. Keep TLS verification enabled.
The plugin makes read-only requests to the controller during synchronization;
it does not create or modify ordinary NetBox inventory. The optional C#
controller integration is the automatic NetBox writer and is configured
separately.

The controller token is stored unencrypted in the NetBox database so the
plugin can authenticate. Restrict configuration permissions and protect the
database and backups. Read the
[plugin documentation](https://github.com/open-inform/openinform-netbox#openinform-netbox-plugin)
for permissions, custom-field linking, and failure behavior.

## Report the result

Share the OpenInform version, operating environment, exact device model and
firmware, expected result, and observed result. Do not include admin keys,
device authkeys, wireless passphrases, customer names, private addresses, or
raw captures. Follow the public fixture workflow before proposing any
sanitized protocol example.

- [Open an installation report](https://github.com/open-inform/openinform-project/issues/new?template=installation-report.yml)
- [Report a security issue privately](https://github.com/open-inform/openinform/security/policy)
- [Read the contribution guide](https://github.com/open-inform/openinform-project/blob/master/CONTRIBUTING.md)

## Component references

- [OpenInform controller](https://github.com/open-inform/openinform)
- [OpenInform NetBox Plugin](https://github.com/open-inform/openinform-netbox)
- [Coordinated v0.1.1 release](https://github.com/open-inform/openinform-project/releases/tag/v0.1.1)
