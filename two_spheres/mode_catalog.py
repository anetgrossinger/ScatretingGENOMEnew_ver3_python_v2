"""Backward-compatible mode-catalog wrapper.

Prefer importing from two_spheres.hybridization.  This file is kept so older
experiments that imported two_spheres.mode_catalog still get the same 3-D
(l,n,m,family) indexing behavior.
"""
from __future__ import annotations

from .hybridization import ModeIndex, SphereParticle, build_mode_catalog

ModeEntry = ModeIndex

__all__ = ["ModeEntry", "ModeIndex", "SphereParticle", "build_mode_catalog"]
