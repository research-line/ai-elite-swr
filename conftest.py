"""Root pytest configuration for CWD-independent temporary directories."""

from __future__ import annotations

import pytest


def pytest_configure(config: pytest.Config) -> None:
    """Anchor pytest basetemp to the repository root when not explicitly provided."""
    if config.option.basetemp is None:
        config.option.basetemp = str(config.rootpath / ".pytest_temp")
