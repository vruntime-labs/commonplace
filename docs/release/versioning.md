# Commonplace versioning

Commonplace uses Semantic Versioning (`MAJOR.MINOR.PATCH`) for platform releases. The current platform version is recorded in the root [`VERSION`](../../VERSION) file. Individual resource versions in the content catalogue describe upstream resources and are separate from the Commonplace platform version.

## Version increments

- **MAJOR**: incompatible changes to the platform's public behaviour, content schema, or contributor workflow. Before `1.0.0`, breaking changes increment the minor version instead.
- **MINOR**: backward-compatible functionality or significant additions.
- **PATCH**: backward-compatible bug fixes, content corrections, and maintenance changes that do not add a new feature.

## Release procedure

1. Update `VERSION` to the release number.
2. Move the relevant entries from `Unreleased` into a dated version section in `CHANGELOG.md`.
3. Commit the release changes and create a matching Git tag prefixed with `v` (for example, `v0.1.0`).
4. Publish the corresponding GitHub Release using the matching changelog section.

Use `Unreleased` for changes that have not yet shipped. Do not treat planning-document revisions or upstream resource versions as platform releases.
