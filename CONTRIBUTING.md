# Contributing

```bash
make install
make check
```

## Branches and commits

Git-flow: `feature/<issue>`, `bugfix/<issue>` from `develop`; `release/<version>`,
`hotfix/<issue>` into `main`. Commits follow
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).

## Release

1. Update `version` in `pyproject.toml` and `.claude-plugin/plugin.json`, `LAST_VERSION`
   and `CHANGELOG.md`.
2. Merge into `main` and push the tag `v<version>`.
3. The release workflow tests, builds and publishes the GitHub release. PyPI publishing
   runs only when the repository variable `PUBLISH_PYPI` is `true` and trusted publishing
   is configured.
