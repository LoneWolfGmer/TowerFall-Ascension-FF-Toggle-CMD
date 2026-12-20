#!/usr/bin/env python3
"""Reversible, version-locked TowerFall Ascension developer-console patch.

Place this script beside TowerFall.exe. Close the game, then run:
  python TowerFallFriendlyFire.py --apply

Launch the game, enter a Quest or Dark World level, and type "ffix" into
the developer console. OFF = friendly fire disabled; ON = enabled.
"variants_current" remains available to check NO FRIENDLY FIRE.

To restore, close the game, then run:
  python TowerFallFriendlyFire.py --restore

Only the exact inspected executable is supported. The original is saved as
TowerFall.exe.ff-original (never overwritten). No game saves are edited.
The patch replaces only the developer "test" command, not normal gameplay.
The ffix patch was owner-tested in Quest and Dark World on v1.3.3.3.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile

ORIGINAL = "c1cec3b29b815e1cfc2755e1b471c6bbe37c915e466779e4b5d756c9b873a55d"
PATCHED = "69018572a7fa90a8f911ba1a027db6b8b4e8a91b51e435f8df9e55a783fd7f51"

# Change the UTF-16 command name from test to ffix.
# Replace the original 95-byte command handler with an equal-size handler:
# 1. Guard against non-level scenes and non-co-op modes.
# 2. Toggle session.MatchSettings.Variants.NoFriendlyFire.Value.
# 3. Log OFF if friendly fire is disabled; log ON if enabled.
# All metadata tokens, branch targets, stack depth and method size have
# been checked against the supplied executable. No code is injected into
# a running process; no external tools or packages are needed.
PATCHES = (
    (1576567, bytes.fromhex("7400650073007400"), bytes.fromhex("6600660069007800")),
    (
        814788,
        bytes.fromhex(
            "160a2b157e6c130004067e71130004069a14fe039c0617580a061a32e7"
            "7e9907000403161628230500066f4304000a6f9c0b00061f091873131100"
            "06257b0d0c000475c400000203171528230500066fed0b000673f71100066f"
            "f81100062a"
        ),
        bytes.fromhex(
            "283407000675a5000002252d02262a6fd60900067be90c0004257b0e0c000417"
            "3602262a7b110c00047b1a0c0004256f5111000616fe01250a6f5211000628b8"
            "0200066fc8020006062c0772fc8f00702b0572e48f00706f1a05000600002a"
        ),
    ),
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def ensure_game_closed() -> None:
    if os.name != "nt":
        return
    result = subprocess.run(
        ["tasklist.exe", "/FI", "IMAGENAME eq TowerFall.exe", "/FO", "CSV", "/NH"],
        capture_output=True, text=True, errors="replace", check=False,
    )
    if result.returncode != 0:
        raise RuntimeError("Cannot check running processes. Close TowerFall and try again.")
    for row in csv.reader(io.StringIO(result.stdout)):
        if row and row[0].strip().casefold() == "towerfall.exe":
            raise RuntimeError("TowerFall is running. Close the game, then run this script again.")


def build_patch(data: bytes) -> bytes:
    if digest(data) != ORIGINAL:
        raise RuntimeError("This is not the supported original executable.")
    result = bytearray(data)
    for offset, before, after in PATCHES:
        if len(before) != len(after) or result[offset:offset + len(before)] != before:
            raise RuntimeError("Patch bytes do not match the original. Nothing was changed.")
        result[offset:offset + len(before)] = after
    patched = bytes(result)
    if digest(patched) != PATCHED:
        raise RuntimeError("Patched output did not match the expected hash. Nothing was changed.")
    return patched


def ensure_backup(backup: Path, original: bytes) -> None:
    if backup.exists():
        if digest(backup.read_bytes()) != ORIGINAL:
            raise RuntimeError(f"Existing backup is not valid: {backup}. It was not overwritten.")
        return
    with backup.open("xb") as f:
        f.write(original)
        f.flush()
        os.fsync(f.fileno())
    if digest(backup.read_bytes()) != ORIGINAL:
        raise RuntimeError("Backup verification failed; game executable was not changed.")


def replace_verified(path: Path, data: bytes, expected_current: str, expected_new: str) -> None:
    if digest(data) != expected_new:
        raise RuntimeError("Output verification failed.")
    status = path.stat()
    if not stat.S_ISREG(status.st_mode):
        raise RuntimeError("Target is not a regular file.")
    fd, temp_name = tempfile.mkstemp(prefix=".towerfall-ff-", suffix=".tmp", dir=path.parent)
    temp = Path(temp_name)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(temp, stat.S_IMODE(status.st_mode))
        if digest(temp.read_bytes()) != expected_new:
            raise RuntimeError("Temporary output failed verification.")
        ensure_game_closed()
        if digest(path.read_bytes()) != expected_current:
            raise RuntimeError("Game executable changed during preparation; stopped.")
        os.replace(temp, path)
        if digest(path.read_bytes()) != expected_new:
            raise RuntimeError("Final hash verification failed. Use the verified original backup.")
    finally:
        temp.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--exe", type=Path, default=None,
                        help="Path to TowerFall.exe (defaults to the script folder or its parent).")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Install the ffix console command.")
    mode.add_argument("--restore", action="store_true", help="Restore the original executable.")
    args = parser.parse_args()
    try:
        target = args.exe
        if target is None:
            folder = Path(__file__).resolve().parent
            target = folder / "TowerFall.exe"
            if not os.path.lexists(target):
                target = folder.parent / "TowerFall.exe"
        exe = target.resolve(strict=True)
        if exe.name.casefold() != "towerfall.exe" or not exe.is_file():
            raise RuntimeError("Select the TowerFall.exe file.")
        backup = exe.with_name("TowerFall.exe.ff-original")
        current = exe.read_bytes()
        current_hash = digest(current)
        if current_hash not in (ORIGINAL, PATCHED):
            raise RuntimeError(f"Unsupported executable version ({current_hash}). No files changed.")

        if args.apply:
            ensure_game_closed()
            if current_hash == PATCHED:
                if not backup.is_file() or digest(backup.read_bytes()) != ORIGINAL:
                    raise RuntimeError("Patch already installed, but the original backup is missing or invalid.")
                print("Patch already installed. Launch TowerFall and use ffix in co-op.")
                return 0
            patched = build_patch(current)
            ensure_backup(backup, current)
            replace_verified(exe, patched, ORIGINAL, PATCHED)
            print(f"Original backed up: {backup}")
            print("Patch installed and verified. Launch TowerFall normally.")
            print("In Quest or Dark World, open the developer console and type ffix.")
            print("OFF = friendly fire disabled. ON = friendly fire enabled.")
        elif args.restore:
            ensure_game_closed()
            if current_hash == ORIGINAL:
                print("The original executable is already installed.")
                return 0
            if not backup.is_file():
                raise RuntimeError("Original backup is missing. Restore using Steam's Verify integrity of game files.")
            data = backup.read_bytes()
            if digest(data) != ORIGINAL:
                raise RuntimeError("Backup hash does not match. No files changed.")
            replace_verified(exe, data, PATCHED, ORIGINAL)
            print("Original TowerFall.exe restored and verified. Backup retained.")
        else:
            print("Original game" if current_hash == ORIGINAL else "Friendly-fire console patch installed")
            print(f"Target: {exe}")
            print("Use --apply to install, --restore to undo. Close the game first.")
        return 0
    except (OSError, RuntimeError) as e:
        print(f"Stopped: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
