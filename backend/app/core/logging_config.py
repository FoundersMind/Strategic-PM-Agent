from __future__ import annotations

import logging


def configure_logging() -> None:
    """Apply a basic structured logging configuration suitable for APIs."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

