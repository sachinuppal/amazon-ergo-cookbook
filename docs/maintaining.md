# Maintain and release the cookbook

Markdown is the editable source. The skill and helper files live under `amazon-ergo-codex-kit/skill/amazon-ergo-setup`; do not maintain a second copy in another tracked directory. Keep dated observations in SETUP-STATUS.md and the benchmark evidence, then update the guide and video narration when those observations change.

## Local validation

```sh
python3 -m unittest discover -s amazon-ergo-codex-kit/tests -v
python3 tools/check_repository.py
```

For skill frontmatter, the optional Codex skill-creator validator can be run when available. For the fictional demo, use a separately generated implementation and its acceptance tests; the starter intentionally omits `expenses.py`.

## Refresh downloads

```sh
python3 -m pip install -r tools/requirements-pdf.txt
python3 tools/build_pdfs.py
```

The PDFs are written to `output/pdf`. Render every page with a PDF renderer and inspect layout after changing a guide. Copy the reviewed PDFs to the kit, update VALIDATION.md, then run:

```sh
python3 tools/package_release.py
```

The package script writes `dist/amazon-ergo-video-giveaway.zip` and SHA256SUMS.txt. It also copies both PDFs into the kit and `dist/`. It packages only the reviewed kit and public benchmark files, excluding event logs, caches and credentials. PDFs and ZIPs belong in versioned GitHub Releases; generated build/inspection files are ignored by Git.

Before release, run checks, review the exact diff and file list, verify that benchmark output hashes still match preserved originals, and scan for private data. Publish a tag, release notes, two PDFs, the ZIP and its checksum list. A release must state whether Ergo inference actually succeeded. Never publish an access error as a model-quality score.
