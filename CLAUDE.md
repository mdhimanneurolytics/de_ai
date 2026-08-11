# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository overview

This is a Microsoft Fabric workspace repo, synced via Fabric's Git integration. It contains Fabric items (currently a single Notebook) exported in Fabric's source format rather than a conventional application codebase. There is no build system, package manager, linter, or test suite in this repo.

## Structure

Each Fabric item lives in its own `<ItemName>.<ItemType>/` folder, e.g. `Notebook/Notebook_Date_df.Notebook/`:
- `notebook-content.py` — the actual notebook source, in Fabric's "# CELL" / "# METADATA" percent-style format. This is what you edit.
- `.platform` — Fabric-generated metadata (display name, item type, `logicalId`). Don't hand-edit `logicalId`; it's how Fabric's Git integration tracks the item across renames.

New Fabric items (notebooks, pipelines, lakehouses, etc.) follow this same `<Name>.<ItemType>/` convention when added.

## Working with notebook source files

- Cells are delimited by `# CELL ********************` comments; metadata blocks by `# METADATA ********************` followed by a `# META { ... }` JSON block. Preserve this structure exactly — Fabric's Git sync parses it, and malformed markers can break round-tripping back into the Fabric UI.
- The `# META` JSON at the top of the file declares the kernel (e.g. `synapse_pyspark`); per-cell `# META` blocks declare the language for that cell. Keep these consistent with the code they annotate.
- Notebooks run against a Fabric/Synapse Spark runtime (`spark`, `display()`, etc. are provided by that environment, not imported locally). There is no local execution environment in this repo — code can't be run or tested outside of Fabric.
