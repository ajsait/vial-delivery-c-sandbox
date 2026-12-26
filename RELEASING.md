# Releasing

1. On a branch, set `__version__` in `shop/__init__.py` and move the `## Unreleased` entries under a new `## X.Y.Z` heading, leaving an empty `## Unreleased` above it.
2. Open a pull request; CI must pass, and a maintainer merges it.
3. After the merge, tag the merge commit `vX.Y.Z` and publish it with `gh release create vX.Y.Z --generate-notes`. Publishing a release emails every customer.
