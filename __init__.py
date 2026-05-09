"""Kanban Swimlanes plugin wrapper for Hermes plugin installs.

The dashboard runtime discovers the UI bundle and API routes from
``dashboard/manifest.json``. This top-level module exists so the plugin also
matches the general Hermes plugin contract documented in
https://hermes-agent.nousresearch.com/docs/guides/build-a-hermes-plugin and can
be installed from a standalone repository via ``hermes plugins install``.
"""

from __future__ import annotations

import logging
from pathlib import Path

logger = logging.getLogger(__name__)
_PLUGIN_DIR = Path(__file__).resolve().parent


def register(ctx) -> None:
    """Register bundled skills and validate the dashboard payload exists."""
    skills_dir = _PLUGIN_DIR / "skills"
    if skills_dir.is_dir():
        for child in sorted(skills_dir.iterdir()):
            skill_md = child / "SKILL.md"
            if child.is_dir() and skill_md.exists():
                ctx.register_skill(child.name, skill_md)

    dashboard_manifest = _PLUGIN_DIR / "dashboard" / "manifest.json"
    if not dashboard_manifest.exists():
        logger.warning("Kanban Swimlanes plugin missing dashboard/manifest.json: %s", dashboard_manifest)
