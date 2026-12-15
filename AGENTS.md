# AGENTS.md

## Git

### Personal fork (`17795/jellyfin-plugin-ai-search`)

- `origin` is the personal fork. `upstream` is `Franciskid/jellyfin-plugin-ai-search`.
- Keep `main` aligned with `upstream/main` using fast-forward updates only. Merge `main` into `personal` with a normal merge to preserve upstream history.
- `personal` is the long-lived branch for local customizations. Branch from it for new work using `feature/<topic>` or `fix/<topic>`.
- Review and test each change, then squash-merge it into `personal` as one commit. Small changes can be merged locally. For a fork PR, target `17795/jellyfin-plugin-ai-search:personal`.
- For contributions to the upstream project, start a separate branch from an up-to-date `main` and include only the intended upstream changes.
