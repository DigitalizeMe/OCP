"""SSoT-Pfade der veroeffentlichten Ontologiepakete.

Eine OCP-TBox: ``OCP/TBOX/OCP_TBOX.ttl``. Niemals ``OCCP/TBOX/OCP_TBOX.ttl``.
``_shared`` kann neben den Paketen liegen oder als Kopie im Paketordner.
"""
from __future__ import annotations

import sys
from pathlib import Path

SHARED_DIR = Path(__file__).resolve().parent
PACKAGE_NAMES = ("OCP", "OCCP", "OULD", "AMO")
SUITE_NAMES = PACKAGE_NAMES + ("cMod",)


def _zip_main_names(name: str) -> tuple[str, ...]:
    """Canonical folder and GitHub ZIP folder (``OCP`` / ``OCP-main``)."""
    return (name, f"{name}-main")


def _is_suite_dir_name(name: str) -> bool:
    if name in SUITE_NAMES:
        return True
    if name.endswith("-main") and name[:-5] in SUITE_NAMES:
        return True
    return False


def _has_package_child(root: Path) -> bool:
    """True, wenn unter ``root`` mindestens ein veroeffentlichtes Paket liegt."""
    for name in PACKAGE_NAMES:
        for folder in _zip_main_names(name):
            if (root / folder / "TBOX" / f"{name}_TBOX.ttl").is_file():
                return True
    for folder in _zip_main_names("cMod"):
        if (root / folder / "run_cma_offline.py").is_file():
            return True
        if (root / folder / "_runner" / "validate.py").is_file():
            return True
    return False


def _detect_publication_root() -> Path:
    """Suite-Root mit den Paketordnern OCP, OCCP, OULD, AMO, cMod.

    Layout A: ``_shared`` liegt direkt unter dem Suite-Root.
    Layout B: ``_shared`` liegt als Kopie in einem Paket. Der Suite-Root ist das
    Elternverzeichnis dieses Pakets, auch wenn nur dieses eine Paket vorliegt.
    """
    parent = SHARED_DIR.parent
    if _has_package_child(parent):
        return parent
    grand = parent.parent
    if _has_package_child(grand):
        return grand
    if _is_suite_dir_name(parent.name):
        return grand
    if parent.name == "_runner" and _is_suite_dir_name(grand.name):
        return grand.parent
    return parent


PUBLICATION_ROOT = _detect_publication_root()


class MissingRequiredArtifact(FileNotFoundError):
    """Required TBox/SHACL/CONSTRUCT/ABox is missing (exit should be ≠ 0)."""


def ensure_import_path() -> Path:
    """Put the directory that contains ``_shared`` on sys.path."""
    root = str(SHARED_DIR.parent)
    if root not in sys.path:
        sys.path.insert(0, root)
    suite = str(PUBLICATION_ROOT)
    if suite not in sys.path:
        sys.path.insert(0, suite)
    return PUBLICATION_ROOT


def require_file(path: Path, role: str = "file") -> Path:
    """Return path if it is an existing file; otherwise raise (no silent skip)."""
    resolved = Path(path).resolve()
    if not resolved.is_file():
        raise MissingRequiredArtifact(f"required {role} missing: {resolved}")
    return resolved


def package_dir(name: str) -> Path:
    key = name.upper()
    if key not in PACKAGE_NAMES:
        raise ValueError(f"unknown PUBLICATION package: {name!r}")
    for folder in _zip_main_names(key):
        p = PUBLICATION_ROOT / folder
        marker = p / "TBOX" / f"{key}_TBOX.ttl"
        if marker.is_file():
            return p
    own = SHARED_DIR.parent
    if _is_suite_dir_name(own.name):
        canon = own.name[:-5] if own.name.endswith("-main") else own.name
        if canon == key and (own / "TBOX" / f"{key}_TBOX.ttl").is_file():
            return own
    dep = SHARED_DIR / "deps" / key
    if (dep / "TBOX" / f"{key}_TBOX.ttl").is_file():
        return dep
    return PUBLICATION_ROOT / key


def tbox_file(name: str) -> Path:
    key = name.upper()
    return package_dir(key) / "TBOX" / f"{key}_TBOX.ttl"


def shacl_file(name: str) -> Path:
    key = name.upper()
    return package_dir(key) / "SHACL" / f"{key}_SHACL-Shapes.ttl"


def construct_dir(name: str) -> Path:
    return package_dir(name) / "SPARQL" / "construct"


def series_sparql_dir(name: str) -> Path:
    return package_dir(name) / "SPARQL" / "series"


# Canonical sibling artefacts (Option 1)
OCP_TBOX = tbox_file("OCP")
OCCP_TBOX = tbox_file("OCCP")
OULD_TBOX = tbox_file("OULD")
AMO_TBOX = tbox_file("AMO")

OCP_SHACL = shacl_file("OCP")
OCCP_SHACL = shacl_file("OCCP")
OULD_SHACL = shacl_file("OULD")
AMO_SHACL = shacl_file("AMO")

OCP_CONSTRUCT_DIR = construct_dir("OCP")
OCCP_CONSTRUCT_DIR = construct_dir("OCCP")
OULD_CONSTRUCT_DIR = construct_dir("OULD")
AMO_CONSTRUCT_DIR = construct_dir("AMO")

OCCP_MINIMAL_CONSTRUCT_RQ = OCCP_CONSTRUCT_DIR / "10_phase_realization_flags.rq"


def required_ocp_tbox() -> Path:
    return require_file(OCP_TBOX, "OCP TBox")


def required_occp_tbox() -> Path:
    return require_file(OCCP_TBOX, "OCCP TBox")


def required_ould_tbox() -> Path:
    return require_file(OULD_TBOX, "OULD TBox")


def required_amo_tbox() -> Path:
    return require_file(AMO_TBOX, "AMO TBox")


def iter_required_suite_tboxes() -> tuple[Path, ...]:
    return (
        required_ocp_tbox(),
        required_occp_tbox(),
        required_ould_tbox(),
        required_amo_tbox(),
    )


def iter_cma1_shacl() -> tuple[Path, ...]:
    """CMA1: OCP + OCCP + OULD only (no area model / AMO shapes)."""
    return (
        require_file(OCP_SHACL, "OCP SHACL"),
        require_file(OCCP_SHACL, "OCCP SHACL"),
        require_file(OULD_SHACL, "OULD SHACL"),
    )


def iter_cma2_shacl() -> tuple[Path, ...]:
    """CMA2: CMA1 shapes plus AMO."""
    return iter_cma1_shacl() + (require_file(AMO_SHACL, "AMO SHACL"),)


def iter_required_suite_shacl() -> tuple[Path, ...]:
    return iter_cma2_shacl()


def format_loaded_paths(paths: list[Path], *, label: str = "loaded") -> str:
    lines = [f"{label}:"]
    root = PUBLICATION_ROOT.resolve()
    for p in paths:
        try:
            rel = p.resolve().relative_to(root)
            lines.append(f"  {rel.as_posix()}")
        except ValueError:
            try:
                rel = p.relative_to(PUBLICATION_ROOT)
                lines.append(f"  {rel.as_posix()}")
            except ValueError:
                lines.append(f"  {p}")
    return "\n".join(lines)


__all__ = [
    "AMO_CONSTRUCT_DIR",
    "AMO_SHACL",
    "AMO_TBOX",
    "MissingRequiredArtifact",
    "OCCP_CONSTRUCT_DIR",
    "OCCP_MINIMAL_CONSTRUCT_RQ",
    "OCCP_SHACL",
    "OCCP_TBOX",
    "OCP_CONSTRUCT_DIR",
    "OCP_SHACL",
    "OCP_TBOX",
    "OULD_CONSTRUCT_DIR",
    "OULD_SHACL",
    "OULD_TBOX",
    "PACKAGE_NAMES",
    "SUITE_NAMES",
    "PUBLICATION_ROOT",
    "SHARED_DIR",
    "construct_dir",
    "ensure_import_path",
    "format_loaded_paths",
    "iter_cma1_shacl",
    "iter_cma2_shacl",
    "iter_required_suite_shacl",
    "iter_required_suite_tboxes",
    "package_dir",
    "require_file",
    "required_amo_tbox",
    "required_occp_tbox",
    "required_ocp_tbox",
    "required_ould_tbox",
    "series_sparql_dir",
    "shacl_file",
    "tbox_file",
]
