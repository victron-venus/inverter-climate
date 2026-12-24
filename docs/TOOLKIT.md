# Toolkit provenance

## Selective toolkit maintenance

The existing vendored baseline is retained. The following behavior-preserving
changes are backported from [toolkit 6f58bc1](https://github.com/victron-venus/venus-os-ci-toolkit/commit/6f58bc1f401015750a5e5cf2c3cb6ce4a0410432):

- ASCII-only NIGHTLY identity pattern.
- Prepare exception-test fixtures before entering the expected-error assertion.

The repository-specific imports, type annotations, policy and workflow inputs
remain authoritative; this is not a full generator upgrade.

Additional helper maintenance was ported from reviewed [toolkit source 0613931](https://github.com/victron-venus/venus-os-ci-toolkit/tree/0613931b412bf69abc6ebfe0fd11d03175eb57dc/scripts), proposed in [toolkit PR 125](https://github.com/victron-venus/venus-os-ci-toolkit/pull/125), which was pending upstream merge when this port was prepared. Use a set for membership-only preparation checks and remove the redundant VersionError catch already covered by ValueError.
