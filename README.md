# P vs NP Research Archive

This repository indexes and stores reproducible research packages from the P vs NP interdisciplinary research programme.

## Current publication status

The publishing session found 51 original ZIP packages: Attempts 102–105 and 149–195. Every archive passed a ZIP structural-integrity check. The repository currently contains the archive inventory and research documentation; the ZIP binaries are packaged in the companion bundle and are awaiting the final binary-upload step.

Their exact filenames, byte sizes, SHA-256 digests, and integrity status are recorded in `ARCHIVE_INDEX.json`. The complete set of available original ZIPs is included in the companion bundle `P_vs_NP_Research_Complete_Archive_Bundle.zip` prepared with this repository update.

Attempts 001–101 and 106–148 were not present in the publishing session. They are not reconstructed or fabricated. Note that the available archive set starts at Attempt 102.

## Scientific cautions

These archives contain exploratory mathematical work, local polynomial-calculus derivations, Boolean quotient identities, computational checks, and open proof obligations. A finite verifier or local certificate does not establish a global lower bound.

The inherited bipartite LPS mod-3 Tseitin lower-bound input remains conditional. The latest recorded best claimed unrestricted quotient-PC transfer bound remains `<= 2D+1`; a global `2D` simulation has not been established. Ordinary total-degree Polynomial Calculus and multilinear quotient-PC must remain distinct. Nothing here establishes `P = NP` or `P != NP`.

See `RESEARCH_STATUS.md` and `ARCHIVE_INDEX.json`.

## Uploading the full binary archive set

The companion ZIP bundle contains the original ZIPs under `archives/`, this README, the archive index, research status, checksum manifest, and `upload_to_github.py`. Extract the bundle, set `GITHUB_TOKEN` to a GitHub token with repository Contents write access, then run:

```bash
python upload_to_github.py /path/to/extracted_bundle
```

The script validates ZIP integrity and archive/index path consistency, then writes all files in one Git tree and commit to `main`. It never embeds or prints the token.
