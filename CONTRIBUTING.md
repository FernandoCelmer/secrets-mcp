# Contributing

```bash
make install
make check
```

## Branches and commits

Git-flow: `feature/<issue>`, `bugfix/<issue>` from `develop`; `release/<version>`,
`hotfix/<issue>` into `main`. Commits follow
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).

## Release and deploy

Both go through the Action Platform.

1. Update `version` in `pyproject.toml` and `.claude-plugin/plugin.json`.
2. Merge `develop` into `main` and create the release on the platform.
3. Deploy the release to the `prod` scope (PyPI) or the `docs` scope (site). The platform
   dispatches `publish.yml` or `docs.yml` on the release tag. A tag or a push publishes nothing.

PyPI uses trusted publishing with the workflow `publish.yml` and the environment `pypi`.
