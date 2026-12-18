import argparse
from pathlib import Path


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="backup.py",
        description="BorgBackup wrapper with monitoring, reporting, and archive restore.",
    )

    parser.add_argument(
        "-bph",
        "--backupPostHandling",
        dest="backupPostHandling",
        metavar="BACKUP_NAME",
        help="Interactively list or export an archive as .tar for the given backup job.",
    )
    parser.add_argument(
        "-c",
        "--config-file",
        dest="config_file",
        type=Path,
        metavar="PATH",
        help="Path to a custom config.json file.",
    )
    parser.add_argument(
        "-ke",
        "--key-export",
        dest="key_export",
        action="store_true",
        help="Export repository keys to the export directory.",
    )
    parser.add_argument(
        "-l",
        "--list",
        dest="list_backups",
        action="store_true",
        help="List all configured backups and their last run time.",
    )
    parser.add_argument(
        "-rac",
        "--random_arc_string",
        dest="random_arc_string",
        action="store_true",
        help="Creates a short random hex string and adds it to the archivename.",
    )
    parser.add_argument(
        "-ri",
        "--repo-init",
        dest="repo_init",
        action="store_true",
        help="Initialize repositories where Repo_Initialized is false.",
    )
    parser.add_argument(
        "-si",
        "--single-import",
        dest="single_import",
        metavar="BACKUP_NAME",
        help="Run only a single named backup job.",
    )
    parser.add_argument(
        "--skip-pre-check",
        dest="skip_pre_check",
        action="store_true",
        help="Skip pre-backup repository checks.",
    )
    parser.add_argument(
        "--verify-data",
        dest="verify_data",
        action="store_true",
        help="Verify repository data integrity before backing up.",
    )

    return parser.parse_args(argv)
