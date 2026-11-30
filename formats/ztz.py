# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Marco Sumari Tellez and IngeTrazo contributors.
"""The native Zentrazo document format (``.ztz``).

New name for :mod:`formats.igz`: the implementation still lives there —
renaming that module would touch every ``from formats.igz import ...``
across the app (core, views, scripts, tests), and the on-disk
``"igz_format"`` header key keeps its name anyway, so the old module
name still describes the bytes. Import from here in new code;
:mod:`formats.igz` stays the canonical module.
"""
from __future__ import annotations

from formats.igz import (
    CONTAINER_FORMAT,
    CURRENT_FORMAT,
    GEOMETRY_FORMAT,
    LEGACY_EXTENSION,
    NATIVE_EXTENSION,
    NATIVE_EXTENSIONS,
    OPEN_FILE_FILTER,
    PLAIN_FORMAT,
    PLAIN_JSON_LAYOUT,
    SAVE_FILE_FILTER,
    SAVE_FORMATS,
    THUMBNAIL_ENTRY,
    NonFiniteDocumentError,
    ensure_native_extension,
    is_native_document,
    load_into,
    read_thumbnail,
    save_scene,
)

__all__ = [
    "CONTAINER_FORMAT",
    "CURRENT_FORMAT",
    "GEOMETRY_FORMAT",
    "LEGACY_EXTENSION",
    "NATIVE_EXTENSION",
    "NATIVE_EXTENSIONS",
    "OPEN_FILE_FILTER",
    "PLAIN_FORMAT",
    "PLAIN_JSON_LAYOUT",
    "SAVE_FILE_FILTER",
    "SAVE_FORMATS",
    "THUMBNAIL_ENTRY",
    "NonFiniteDocumentError",
    "ensure_native_extension",
    "is_native_document",
    "load_into",
    "read_thumbnail",
    "save_scene",
]
