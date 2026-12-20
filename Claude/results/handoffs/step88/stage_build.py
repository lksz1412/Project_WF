"""Build a local install stage (input of Collection/tools/install_local.ps1) from the release selection.

Usage (Git Bash, so git/diff resolve and os.devnull works): python -B -X utf8 stage_build.py
Stage: D:/Projects/Project_WF/_local_only/claude-p27-stage-<8 hex>/{AddOns/, receipt.json}
The file set is build.install_selection -> install_sources -> check_sources -> plan_entries of the
worktree's Collection; every staged file is re-hashed against the source before the receipt is written.
"""
import hashlib
import json
import os
import secrets
import shutil
import subprocess
import sys

WORKTREE = r"D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557"
LOCAL = r"D:/Projects/Project_WF/_local_only"
PREFIX = "Interface/AddOns/"

adjustments = []
# Git's diff.exe on Windows cannot read "nul"; patches.verify passes os.devnull to it.
os.devnull = "/dev/null"
adjustments.append("os.devnull set to /dev/null in this process (Git diff.exe cannot read Windows nul)")

sys.path.insert(0, os.path.join(WORKTREE, "Collection", "tools"))
import build  # noqa: E402


def git(*args):
    return subprocess.check_output(["git", "-C", WORKTREE, *args], encoding="utf-8").strip()


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    commit = git("rev-parse", "HEAD")
    clean = git("status", "--porcelain", "--", "Collection") == ""
    if not clean:
        raise SystemExit("Collection has uncommitted changes")
    install = build.load_json(build.INSTALL)
    manifest = build.load_json(build.MANIFEST)
    variant = install["unit_frames"]
    if install["version"] != build.core_version():
        raise SystemExit("install.json version differs from the Core TOC version")
    own, upstream = build.install_selection(install, variant)
    sources = build.install_sources(manifest, own, upstream)
    build.check_sources(manifest)
    entries, excluded = build.plan_entries(sources)

    name = "claude-p27-stage-" + secrets.token_hex(4)
    stage = os.path.join(LOCAL, name)
    if os.path.exists(stage):
        raise SystemExit("stage exists: " + stage)
    addons = os.path.join(stage, "AddOns")
    os.makedirs(addons)
    files, total = [], 0
    for arcname, full in entries:
        if not arcname.startswith(PREFIX):
            raise SystemExit("unexpected archive name: " + arcname)
        rel = arcname[len(PREFIX):]
        target = os.path.join(addons, *rel.split("/"))
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copyfile(full, target)
        size = os.path.getsize(target)
        digest = sha256(target)
        if size != os.path.getsize(full) or digest != sha256(full):
            raise SystemExit("copy differs from source: " + rel)
        files.append(dict(path=rel, bytes=size, sha256=digest))
        total += size
    # The staged tree holds exactly the planned files.
    on_disk = set()
    for dirpath, _dirs, names in os.walk(addons):
        for item in names:
            on_disk.add(os.path.relpath(os.path.join(dirpath, item), addons).replace(os.sep, "/"))
    verified = on_disk == {f["path"] for f in files}
    folders = sorted(folder for folder, _path, _origin in sources)
    receipt = dict(schema="devil-forever-local-staging/1", commit=commit, collection_clean=clean,
                   version=install["version"], variant=variant,
                   source_chain=["build.install_selection", "build.install_sources", "build.check_sources",
                                 "build.plan_entries"],
                   environment_adjustments=adjustments, staged_addons=addons, folders=folders,
                   folder_count=len(folders), file_count=len(files), bytes=total,
                   excluded_file_count=len(excluded), file_set_and_bytes_verified=verified, files=files)
    with open(os.path.join(stage, "receipt.json"), "w", encoding="utf-8") as fh:
        json.dump(receipt, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("stage", stage)
    print("commit", commit, "clean", clean, "version", install["version"], "variant", variant)
    print("folders", len(folders), "files", len(files), "bytes", total, "excluded", len(excluded), "verified", verified)
    return 0 if verified else 1


if __name__ == "__main__":
    sys.exit(main())
