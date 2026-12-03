#!/usr/bin/env python3
"""Publish a prepared P-vs-NP archive bundle to GitHub via the Git Data API.

Usage:
  export GITHUB_TOKEN=github_pat_...
  python upload_to_github.py /path/to/extracted_bundle

The bundle directory must contain archives/*.zip, README.md,
ARCHIVE_INDEX.json, RESEARCH_STATUS.md and SHA256SUMS.
"""
from __future__ import annotations
import base64, json, os, pathlib, sys, urllib.error, urllib.request, zipfile

REPOSITORY = "rajeevrajora77-lab/P-vs-NP-Research"
BRANCH = "main"
API = "https://api.github.com"

def api(method: str, path: str, payload: dict | None = None):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("Set GITHUB_TOKEN in your environment first.")
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(API + path, data=data, method=method, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
        "User-Agent": "P-vs-NP-research-archive-publisher",
    })
    try:
        with urllib.request.urlopen(req, timeout=90) as response:
            raw = response.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"GitHub API {method} {path} failed ({exc.code}): {detail}") from exc

def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    required = ["README.md", "ARCHIVE_INDEX.json", "RESEARCH_STATUS.md", "SHA256SUMS"]
    missing = [name for name in required if not (root / name).is_file()]
    archive_dir = root / "archives"
    if missing or not archive_dir.is_dir():
        raise SystemExit(f"Incomplete bundle: missing={missing}; expected archives/")
    index = json.loads((root / "ARCHIVE_INDEX.json").read_text(encoding="utf-8"))
    expected = {x["path"] for x in index["available_archives"]}
    actual = {p.relative_to(root).as_posix() for p in archive_dir.glob("*.zip")}
    if expected != actual:
        raise SystemExit(f"Archive/index mismatch: index={len(expected)}, files={len(actual)}")
    for rel in sorted(actual):
        with zipfile.ZipFile(root / rel) as z:
            bad = z.testzip()
            if bad:
                raise SystemExit(f"Corrupt archive {rel}: {bad}")

    ref = api("GET", f"/repos/{REPOSITORY}/git/ref/heads/{BRANCH}")
    parent_sha = ref["object"]["sha"]
    parent = api("GET", f"/repos/{REPOSITORY}/git/commits/{parent_sha}")
    base_tree = parent["tree"]["sha"]
    paths = sorted(p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts)
    entries = []
    for i, path in enumerate(paths, 1):
        rel = path.relative_to(root).as_posix()
        blob = api("POST", f"/repos/{REPOSITORY}/git/blobs", {
            "content": base64.b64encode(path.read_bytes()).decode("ascii"),
            "encoding": "base64",
        })
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        print(f"[{i}/{len(paths)}] staged {rel}")
    tree = api("POST", f"/repos/{REPOSITORY}/git/trees", {"base_tree": base_tree, "tree": entries})
    commit = api("POST", f"/repos/{REPOSITORY}/git/commits", {
        "message": "Publish complete available P vs NP research archives",
        "tree": tree["sha"], "parents": [parent_sha],
    })
    api("PATCH", f"/repos/{REPOSITORY}/git/refs/heads/{BRANCH}", {
        "sha": commit["sha"], "force": False,
    })
    verified = api("GET", f"/repos/{REPOSITORY}/git/trees/{commit['tree']['sha']}?recursive=1")
    published = {x["path"] for x in verified.get("tree", [])}
    absent = [x["path"] for x in entries if x["path"] not in published]
    if absent:
        raise SystemExit(f"Commit created but verification missed: {absent[:10]}")
    print(f"SUCCESS: {len(entries)} files committed as {commit['sha']}")
    print(f"https://github.com/{REPOSITORY}/tree/{BRANCH}")

if __name__ == "__main__":
    main()
