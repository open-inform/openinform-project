# Contributing to the OpenInform project

Implementation changes belong in the component repository that owns the
behavior. Read the component's `CONTRIBUTING.md` and run its checks before
submitting a pull request. Use this parent repository for coordinated component
versions and shared project documentation.

Keep raw captures, credentials, private mappings, customer identifiers, and
local reference packages out of every repository. Public examples must use
synthetic or deliberately scrubbed identifiers.

## Developer Certificate of Origin

Every commit must include a `Signed-off-by` trailer using the contributor's
real name and an email address they control:

```text
Signed-off-by: Jane Contributor <jane@example.net>
```

The sign-off certifies the terms in [DCO](DCO). Add it with `git commit -s`.
It is a certification of origin, not a copyright assignment. Contributions are
licensed under the receiving repository's `AGPL-3.0-only` license.

Contributors must have the right to submit everything in their change.
AI-assisted contributions are subject to the same review, testing, DCO, and
license requirements as other contributions. Do not submit generated material
that you have not reviewed or cannot license under these terms.

Participation follows the [Code of Conduct](CODE_OF_CONDUCT.md). Project
roles and decision-making are described in [GOVERNANCE.md](GOVERNANCE.md).
