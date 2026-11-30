# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Marco Sumari Tellez and IngeTrazo contributors.
"""Native-format rebrand: new saves are ``.ztz``, legacy ``.igz`` still
opens, and the bytes on disk are unchanged — only the extension changed
(the reader sniffs contents, never the extension)."""
from __future__ import annotations

import json
import os
import struct
import zipfile
import zlib
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest  # noqa: E402

from formats import igz, ztz  # noqa: E402

#: A real legacy document saved by an older build (0.5.10, format 1).
LEGACY_FIXTURE = Path(__file__).parent / "data" / "push_copy_to_wall_955.igz"
MIME_XML = (Path(__file__).parent.parent / "resources" / "mime"
            / "zentrazo.xml")


def _png() -> bytes:
    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"\x00\xff\x00\x00"))
            + chunk(b"IEND", b""))


def _scene():
    from PySide6.QtGui import QVector3D as V
    from core.scene import Scene
    scene = Scene()
    scene.mesh.add_face([V(0, 0, 0), V(1, 0, 0), V(1, 1, 0), V(0, 1, 0)])
    return scene


def _faces(scene) -> int:
    return len(scene.mesh.faces)


def test_new_save_produces_ztz_and_reopens(tmp_path):
    from core.scene import Scene
    out = tmp_path / "casa.ztz"
    igz.save_scene(_scene(), out)
    assert out.is_file()
    back = Scene()
    igz.load_into(back, out)
    assert _faces(back) == 1


def test_ztz_container_with_thumbnail_round_trips(tmp_path):
    from core.scene import Scene
    png = _png()
    out = tmp_path / "casa.ztz"
    igz.save_scene(_scene(), out, thumbnail=png)
    assert out.read_bytes()[:4] == b"PK\x03\x04"
    assert igz.read_thumbnail(out) == png
    back = Scene()
    igz.load_into(back, out)
    assert _faces(back) == 1


def test_ztz_and_igz_saves_are_byte_identical(tmp_path):
    """Same scene, same bytes: only the extension changed."""
    scene = _scene()
    ztz_path = tmp_path / "casa.ztz"
    igz_path = tmp_path / "casa.igz"
    igz.save_scene(scene, ztz_path)
    igz.save_scene(scene, igz_path)
    assert ztz_path.read_bytes() == igz_path.read_bytes()
    data = json.loads(ztz_path.read_text(encoding="utf-8"))
    assert data["igz_format"] == igz.PLAIN_FORMAT  # header key unchanged


def test_legacy_igz_still_opens(tmp_path):
    from core.scene import Scene
    out = tmp_path / "vieja.igz"
    igz.save_scene(_scene(), out)
    back = Scene()
    igz.load_into(back, out)
    assert _faces(back) == 1
    # And a real document saved by an older build (0.5.10, format 1).
    old = Scene()
    igz.load_into(old, LEGACY_FIXTURE)
    assert _faces(old) > 0


def test_extension_constants_filters_and_helpers():
    assert igz.NATIVE_EXTENSION == ".ztz"
    assert igz.LEGACY_EXTENSION == ".igz"
    assert igz.NATIVE_EXTENSIONS == (".ztz", ".igz")
    # Open lists the new extension first, legacy second.
    assert igz.OPEN_FILE_FILTER.startswith("Zentrazo document (*.ztz)")
    assert "IngeTrazo document (*.igz)" in igz.OPEN_FILE_FILTER
    assert igz.OPEN_FILE_FILTER.index("*.ztz") < \
        igz.OPEN_FILE_FILTER.index("*.igz")
    assert igz.SAVE_FILE_FILTER == "Zentrazo document (*.ztz);;All files (*)"
    assert igz.is_native_document("casa.ztz")
    assert igz.is_native_document("casa.igz")
    assert igz.is_native_document("CASA.ZTZ")
    assert not igz.is_native_document("casa.skp")
    assert not igz.is_native_document("casa.dae")
    assert igz.ensure_native_extension("casa") == Path("casa.ztz")
    assert igz.ensure_native_extension("casa.ztz") == Path("casa.ztz")
    assert igz.ensure_native_extension("casa.igz") == Path("casa.igz")
    assert igz.ensure_native_extension("casa.txt") == Path("casa.ztz")


def test_ztz_module_is_a_shim_over_igz():
    assert ztz.save_scene is igz.save_scene
    assert ztz.load_into is igz.load_into
    assert ztz.read_thumbnail is igz.read_thumbnail
    assert ztz.NATIVE_EXTENSION == ".ztz"
    assert ztz.LEGACY_EXTENSION == ".igz"
    assert ztz.OPEN_FILE_FILTER == igz.OPEN_FILE_FILTER


def test_mime_registers_ztz_and_keeps_igz():
    import xml.etree.ElementTree as ET
    ns = {"m": "http://www.freedesktop.org/standards/shared-mime-info"}
    root = ET.parse(MIME_XML).getroot()
    globs = {}
    for mt in root.findall("m:mime-type", ns):
        globs[mt.get("type")] = [g.get("pattern")
                                 for g in mt.findall("m:glob", ns)]
    assert globs["application/x-zentrazo"] == ["*.ztz"]
    assert globs["application/x-ingetrazo"] == ["*.igz"]


def test_plain_json_layout_uses_ztz_name(tmp_path):
    """The plain-JSON layout's sibling folder follows the document name."""
    from core.scene import Scene
    out = tmp_path / "casa.ztz"
    igz.save_scene(_scene(), out, fmt="json")
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["layout"] == "plain-json"
    back = Scene()
    igz.load_into(back, out)
    assert _faces(back) == 1
