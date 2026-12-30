import os
from pathlib import Path

PRIVATE_FILE_MODE = 0o600
PRIVATE_DIR_MODE = 0o700
PRIVATE_UMASK = 0o077


def restrict_umask() -> None:
    """Create new files as owner-only on POSIX. No-op on Windows."""
    if os.name == "posix":
        os.umask(PRIVATE_UMASK)


def restrict_file(path: Path) -> None:
    """Set a file to owner-read/write on POSIX. No-op on Windows."""
    if os.name == "posix" and path.exists() and not path.is_dir():
        path.chmod(PRIVATE_FILE_MODE)


def restrict_dir(path: Path) -> None:
    """Set a directory to owner-only on POSIX. No-op on Windows."""
    if os.name == "posix" and path.is_dir():
        path.chmod(PRIVATE_DIR_MODE)


def restrict_sqlite_files(database_path: Path) -> None:
    """Restrict a SQLite database and any journal/WAL sidecar files."""
    restrict_file(database_path)
    for suffix in ("-journal", "-wal", "-shm"):
        restrict_file(Path(str(database_path) + suffix))
