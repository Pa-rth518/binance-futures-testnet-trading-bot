import logging
import logging.handlers
import sys
from pathlib import Path


LOG_FILE_NAME = "bot.log"


def _get_log_file_path() -> Path:
    """
    Resolve the log file path within the project-level logs directory.

    The expected project structure is:
        trading_bot/
          bot/
          logs/
    """
    # This file lives in trading_bot/bot/logging_config.py
    project_root = Path(__file__).resolve().parents[1]
    logs_dir = project_root / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    return logs_dir / LOG_FILE_NAME


def setup_logging() -> None:
    """
    Configure application-wide logging.

    - Logs to logs/bot.log
    - Log format includes timestamp, level, and message
    """
    log_file = _get_log_file_path()

    log_format = (
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Avoid re-configuring logging if it's already set up.
    if any(isinstance(h, logging.FileHandler) for h in logging.getLogger().handlers):
        return

    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            # Use stdout so PowerShell transcript capture stays clean.
            logging.StreamHandler(sys.stdout),
        ],
    )

