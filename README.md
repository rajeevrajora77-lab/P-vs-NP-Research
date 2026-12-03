# P vs NP Research Archive

This repository indexes and stores reproducible research packages from the P vs NP interdisciplinary research programme.

## Current publication status

The initial archive inventory found 51 original ZIP packages available in the publishing session: Attempts 102–105 and 149–195. Every archive passed a ZIP structural-integrity check before publication preparation.

**Important:** The 51 ZIP binaries themselves could not be transferred through the currently available GitHub connector actions in this session (the connector exposes text/blob operations but no local-file upload or Git push action). Their exact filenames, byte sizes, SHA-256 digests, and integrity status are recorded in `ARCHIVE_INDEX.json`. The original ZIPs remain available as downloadable files in the originating ChatGPT conversation.

Attempts 001–101 (except the available archive labelled 102) and 106–148 were not present in the publishing session. They are not reconstructed or fabricated.

## Scientific cautions

These archives contain exploratory mathematical work, local polynomial-calculus derivations, Boolean quotient identities, computational checks, and open proof obligations. A finite verifier or local certificate does not establish a global lower bound.

The inherited bipartite LPS mod-3 Tseitin lower-bound input remains conditional. The latest recorded best claimed unrestricted quotient-PC transfer bound remains `<= 2D+1`; a global `2D` simulation has not been established. Ordinary total-degree Polynomial Calculus and multilinear quotient-PC must remain distinct. Nothing here establishes `P = NP` or `P != NP`.

See `RESEARCH_STATUS.md` and `ARCHIVE_INDEX.json`.

## Uploading the full binary archive set

The prepared bundle contains the original ZIPs under `archives/`. To publish them from your own machine, extract `P_vs_NP_Research_Complete_Archive_Bundle.zip`, place `upload_to_github.py` beside the extracted `archives/` folder and metadata files, set `GITHUB_TOKEN` to a GitHub token with repository Contents write access, and run:

```bash
python upload_to_github.py /path/to/extracted_bundle
```

The script validates ZIP integrity and archive/index path consistency, then writes all files in one Git tree and commit to `main`. It never embeds or prints the token.
