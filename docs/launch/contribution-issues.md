# Initial contribution issues

Publish these as separate issues only after the maintainer accepts the scope
and is ready to review them. Apply `good first issue` and `documentation` or
`tests` as appropriate. Do not label a hardware-support task as a first issue:
it requires evidence, device access, and protocol review.

## 1. Add a validated quick-start variant for another Linux distribution

**Labels:** `good first issue`, `documentation`

The parent quick start covers the published Linux x64 and ARM64 packages and
notes that ICU package names vary by distribution. Add instructions for one
other glibc-based distribution after testing the exact release archive in a
fresh disposable environment.

Identify the distribution and version, architecture, ICU package, download and
checksum commands, service-working-directory assumptions, and the result of
`/healthz/db` plus authenticated and unauthenticated API checks. Do not add
instructions that were inferred from another distribution without running
them. Keep production service management and internet exposure out of this
evaluation guide.

Acceptance criteria:

- The distribution and architecture are explicitly identified.
- Commands were run from a fresh environment using the published archive.
- Checksum verification and API results are recorded without secrets.
- Existing model-support and security boundaries remain intact.

## 2. Add a sanitized DeviceSim transcript to the evaluation documentation

**Labels:** `good first issue`, `documentation`, `tests`

The simulator is the safest way for a new user to explore the controller, but
its lifecycle output is currently easier to discover by running it than by
reading the documentation. Add a short, reproducible example showing the
expected synthetic model, lifecycle stages, and the firmware-step skip when
no catalog image is present.

Use a fresh disposable run and synthetic data only. Do not include an admin
key, a generated device authkey, decrypted capture files, private addresses,
or host details. State clearly that the transcript is simulated and does not
establish physical-device compatibility. Link to the existing DeviceSim and
fixture documentation instead of duplicating the protocol description.

Acceptance criteria:

- The example comes from the stated controller release.
- The documented commands reproduce the lifecycle from a clean checkout.
- Sensitive values are omitted rather than replaced with plausible secrets.
- The documentation explains the skipped firmware steps accurately.

## 3. Add a CI smoke test for the DeviceSim quick-start command

**Labels:** `good first issue`, `tests`

The controller solution tests and DeviceSim build run separately. Add a
non-disruptive CI job or an extension of the existing test job that starts an
isolated controller with an ephemeral SQLite database and a
GitHub-generated demonstration credential, then runs DeviceSim against its
loopback listener.

Use an available non-privileged port and disable device discovery. Add a
bounded readiness check and ensure the controller is stopped when the job
finishes, including on failure. Do not enable live NetBox tests, connect to
physical devices, require a firmware image, or persist decrypted captures.
Keep credentials out of logs and artifacts.

Acceptance criteria:

- A clean Ubuntu runner completes the controller and DeviceSim lifecycle.
- Failure of either process fails the job with useful diagnostics.
- No service or database survives the job, and no secret is logged.
- The existing locked restore and separate DeviceSim build remain intact.

## Device-report intake

Enable GitHub Discussions on `openinform-project` and create a **Device
reports** category using `.github/DISCUSSION_TEMPLATE/device-reports.yml`.
Pin a post with these rules:

- Reports must use spare hardware on an isolated network with a recovery
  path.
- Include the exact model, reported model string if known, firmware, hardware
  revision, OpenInform version, and observed behavior.
- Separate adoption, provisioning, firmware download, and runtime behavior.
- State whether DeviceSim or physical hardware was used.
- Do not attach raw captures, credentials, device authkeys, passphrases,
  customer details, private network identifiers, or unreviewed mappings.
- Offer sanitized evidence only after reading the fixture workflow and
  reviewing the generated output.

Installation reports use `.github/ISSUE_TEMPLATE/installation-report.yml`.
Security reports remain in GitHub's private vulnerability-reporting flow.
