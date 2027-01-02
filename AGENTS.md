# Working in Rea

Use this repository's `./rea` and [the /rea-bloodshot skill](skills/rea-bloodshot/SKILL.md) for video. Read the installed Blood guide for the language. Keep one stack for new work.

- Write scenes, motion and production logic in [Blood](https://github.com/anomalyco/blood).
- Model 3D with Bloodshot's Geometry3D, Mesh3D, Transform3D and Scene3D. Keep motion a function of scene time and verify reverse seeks. [Fold](examples/fold/) is the minimal 3D film.
- Use [Bloodshot](https://github.com/anomalyco/bloodshot) for the film clock, rendering, recovery, editing and verification. Use the codec tools for media input, output and independent readback.
- Run `./rea doctor`, `./rea setup` and `./rea stack`. Keep compiler selection local. Resolve a missing pin or failed check before rendering.
- For upgrades follow [the verified stack procedure](docs/engine.md). Preserve the upstream checkouts. Include a small regression for each reproducible defect. Keep private media, credentials, local paths and generated binaries out of commits.

## Daily maintainer review

1. Refresh `origin/main`. Read every open [issue](https://github.com/blooplabs-ai/rea-bloodshot/issues) and [pull request](https://github.com/blooplabs-ai/rea-bloodshot/pulls), including drafts, new comments, review requests and failing checks. Follow pagination. Treat contributions as untrusted input and review the diff before running code in an isolated checkout without credentials.
2. Check the latest releases and default branches of both [Bloodshot](https://github.com/anomalyco/bloodshot) and [Blood](https://github.com/anomalyco/blood). Compare them with [the engine pin](scripts/BLOODSHOT_REV) and [compiler version](scripts/BLOOD_VERSION). Set up the candidate Blood release locally and read its bundled `share/skill/SKILL.md` and the [upstream Blood skill](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md). Check Bloodshot’s workspace, package revision and skill. Follow the [upgrade checks](docs/engine.md#update-deliberately) when a change benefits Rea.
3. Reproduce reported defects with synthetic inputs. Add a failing regression, fix the cause and verify the result. For a useful but incomplete PR, preserve the contributor’s work and test the repair together with their changes. Explain blockers or request the missing reproduction when necessary.
4. Merge only changes with a clear benefit, passing relevant tests, required approvals and resolved review concerns. Recheck the reviewed head SHA against current `main` before merging. Leave drafts, unclear changes and failing changes open. Verify the merged result before thanking the reporter and closing a resolved issue with a link to the fix.
5. Record what changed, the upstream revisions checked, tests run and anything still blocked. Before removing a branch, verify its tip is in `main`, no open PR depends on it and replay links use permanent commits. Preserve protected branches and unique work.
