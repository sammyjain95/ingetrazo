# Zentrazo — rebrand notes

Zentrazo is a fork of **IngeTrazo** (github.com/ingelibre/ingetrazo),
a free 3D modeler for architecture, engineering and 3D design by
Marco Sumari Tellez. This fork renames and rebrands the application;
it changes no features.

## Licence and attribution (non-negotiable, do not remove)

- Zentrazo stays under **GPL-3.0-or-later**, the same licence as IngeTrazo.
  It is not relicensed and cannot be closed-sourced.
- All original copyright notices are kept verbatim, e.g.
  `Copyright (C) 2026 Marco Sumari Tellez and IngeTrazo contributors.`
- `AUTHORS`, the OpenSKP acknowledgement, and the sister-project links
  (IngeCAD, IngePresupuestos) are kept. IngeCAD and IngePresupuestos are
  separate projects and are **not** rebranded.
- Nothing here implies the original authors endorse Zentrazo.

## What was renamed

- App name everywhere user-visible: **IngeTrazo -> Zentrazo**
  (window titles, About dialog, menus, messages, CLI `prog`, version
  banner, log and settings locations, AppUserModelID, single-instance
  socket, MCP server name, Flatpak ID `com.ingetrazo.IngeTrazo` ->
  `com.zentrazo.Zentrazo`, desktop file, Inno Setup, PyInstaller spec,
  snap, macOS bundle).
- CLI entry: `ingetrazo` -> `zentrazo`; MCP server script
  `scripts/ingetrazo_mcp.py` -> `scripts/zentrazo_mcp.py` and the
  `mcpServers` key / `claude mcp add` name `ingetrazo` -> `zentrazo`.
- Native file format: new saves use **`.ztz`** (MIME
  `application/x-zentrazo`). The on-disk bytes are **unchanged** — the
  `"igz_format"` header key, the ZIP/JSON layout, and the
  `formats/igz.py` module name are kept for byte compatibility, with a
  thin `formats/ztz.py` shim. Legacy **`.igz` files still open** (open
  filter, recent files, autosave recovery, component library, delivery
  packages). Save dialogs, Save As, autosave slots (`untitled.ztz`),
  and the component library all default to `.ztz`.
- Default UI language: **English on a fresh install**, regardless of
  system locale. A saved language choice is still honoured, and
  "Same as the system" still follows the OS. All other translations
  are kept; English was already the source language of the `tr()`
  strings.
- Icons: a new, original Zentrazo mark — one continuous teal
  (`#166A62`) stroke tracing an isometric cube outline, unfilled —
  in `resources/icons/zentrazo.svg` plus PNGs (512–16), `.ico` and
  `.icns`. IngeTrazo's logo artwork is not reused; the old icon files
  are still in the tree (unused references were switched to the new
  ones) and can be deleted in a later cleanup.
- Docs: `README.md` rewritten in English as Zentrazo, with a
  "Forked from IngeTrazo" section. `CHANGELOG.md` has a top
  `[Unreleased]` entry for the fork (base version 0.6.4.2).
- Translations: all 26 `i18n/*.json` catalogues migrated — 2,160
  entries where the English source string or its translation named
  IngeTrazo now name Zentrazo instead (proper-noun substitution
  only; no sentence was retranslated). Old keys were removed, so
  catalogues did not grow.
- Exported-file identity: DAE `authoring_tool`, glTF `generator`
  and mesh/node names, IFC owner history / application / organisation,
  PDF creator, and the AI `User-Agent` now say Zentrazo. Import
  still accepts the old identities (`_STRUCTURED_PROFILE =
  "IngeTrazo"`, glTF generator `"IngeTrazo"`, `INGETRAZO_*` env vars)
  so files written by IngeTrazo keep working.
- Component library: new components save as `.ztz`; renaming or
  moving a file preserves its own suffix, so a legacy `.igz`
  component stays `.igz`.

## What was deliberately kept (and why)

- **Internal identifiers**: `rust/ingetrazo_core`, `INGETRAZO_*`
  environment variables (`INGETRAZO_REQUIRE_RUST`,
  `INGETRAZO_AI_PORT`, `INGETRAZO_AI_HOST`, `INGETRAZO_AI_TIMEOUT`,
  `INGETRAZO_HEADLESS_TIMEOUT`, `INGETRAZO_BRIDGE_PORT`), logger
  names (`ingetrazo.plugins`, …), `formats.igz` module name, the
  `"igz_format"` JSON key, `application/x-ingetrazo` MIME type for
  legacy files, and the `ingetrazo_layers` / `ingetrazo:*` settings
  and glTF keys. Renaming these would break saved files, scripts,
  and existing user setups for no user-visible benefit.
- **URLs**: `ingetrazo.com`, `github.com/ingelibre/ingetrazo`, and
  `ingetrazo-docs.pages.dev` still point at the original project.
  There is no Zentrazo domain, repo URL, issue tracker, or Flatpak
  remote yet; `README.md` therefore gives no download URLs and the
  quick-start uses a `<your-user>/zentrazo.git` placeholder.
- **Publishing**: the Flatpak-repo publish job, SignPath project
  slug, and winget identifier still reference the original project
  and were left untouched.
- **Bundled starter components** (`resources/components/*.igz`) are
  still `.igz` files on disk; they open as before.
- **Historical record**: CHANGELOG history, dated quotes, and
  version-qualified history ("IngeTrazo 0.5.8") stay verbatim.
- **No migration**: the first Zentrazo run starts with fresh
  settings and fresh `Zentrazo` user folders; old `IngeTrazo`
  settings/folders are orphaned, not migrated. Old `.igz` autosave
  slots are not recovered (new slots are `.ztz`).

## Verification

- `python main.py --check` on Linux, Python 3.12, PySide6 6.11.3,
  `QT_QPA_PLATFORM=offscreen`: **OK** (after installing the
  `mapbox_earcut` / `openskp` runtime deps into the local venv;
  the app icon resolves to `zentrazo_256.png`, the MCP server to
  `scripts/zentrazo_mcp.py`).
- Targeted test run over every area the rebrand touches (43 test
  files: format, language, MCP/AI bridge, IFC, autosave, about,
  library, macOS registration, Blender render, AppImage, Flatpak,
  installer, extension manager, help, user library, project tabs):
  **529 passed, 11 skipped** on the final run (see below for the
  one known flaky test). The run started at 48 failures, all
  rebrand-caused (tests asserting the old name/paths); each was
  fixed by updating the test to the new name or, where the code was
  wrong (AppImage integration still writing the old desktop entry,
  library rename/move forcing `.ztz` onto legacy `.igz` files),
  by fixing the code.
- The **full** test suite (~9,500 tests) could not be completed on
  this VM: a single-process run reached only ~8% in 20 minutes, and
  a parallel run was OOM-killed at 6 GB RAM. The full suite still
  needs a run on a bigger machine before the first release.
- Known flaky test (passes alone, failed once in the big combined
  run): `test_extension_manager.py::test_on_windows_the_manager_appears_only_once_painted`.
  It is a paint-timing test, not a rebrand assertion; re-run it
  before release and, if it still flakes, check it against the
  unmodified fork.

## Still owed before shipping under the name Zentrazo

1. **Trademark and domain check** for "Zentrazo" (a web search found
   no software by that name, which is not a trademark check), plus a
   real repo URL, issue tracker, website, and Flatpak remote.
2. **First release artefacts**: build and smoke-test the Flatpak,
   AppImage, Windows installer, and macOS app from `zentrazo.spec`;
   the macOS app is still unsigned and DWG import is still
   Linux-only (both pre-existing gaps).
3. **Re-extract translations**: `tr()` source strings changed, so
   non-English catalogues fall back to English for renamed strings
   until they are re-extracted.
4. Delete the now-unused IngeTrazo icon files, if desired.
5. `git push` to the fork (nothing in this rebrand has been pushed).
