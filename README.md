<div align="center">

# 🏹 TowerFall Ascension — Friendly Fire Toggle CMD

**A tiny, reversible patch that adds a co-op friendly-fire console toggle to TowerFall Ascension and the Dark World DLC.**

![Game version](https://img.shields.io/badge/tested-v1.3.3.3-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20PC-0078D6)
![Quest](https://img.shields.io/badge/Quest-tested-success)
![Dark World](https://img.shields.io/badge/Dark%20World-tested-success)
![Mod loader](https://img.shields.io/badge/mod%20loader-not%20required-informational)
![Release status](https://img.shields.io/badge/status-private%20preview-orange)

**[Quick start](#-quick-start) · [Commands](#-in-game-command) · [Compatibility](#-compatibility) · [Restore](#-uninstall--restore)**

</div>

---

## 🎯 What does this do?

TowerFall Ascension includes a **No Friendly Fire** variant, but the normal co-op menus do not expose it. This patch repurposes the game's developer-console `test` command as **`ffix`**, letting players turn friendly fire **off or on during a co-op session** without installing a separate mod loader.

- ✅ Works in **Quest** and **Dark World DLC** co-op (player-tested).
- ✅ Toggle friendly fire after entering a playable Quest or Dark World co-op level using `ffix` in the developer console.
- ✅ The setting stays in effect when changing levels within the same running game session.
- ✅ Quitting and reopening the game restores its default friendly-fire behavior.
- ✅ The installer saves and verifies a backup of your original game executable.
- ✅ Includes a restore command; no saves or progress files are changed.

> [!IMPORTANT]
> **Enable the developer console in TowerFall's in-game Options first.** The command is entered in the **game console**, not in Windows Command Prompt. As with all executable patches, **close TowerFall before installing or restoring**.

## 🚀 Quick start

### What you need

- A **Windows PC** copy of **TowerFall Ascension** (with **Dark World** if you want to use the DLC mode).
- **Python 3** installed and available as `python` in Command Prompt.
- This repository's **[TowerFallFriendlyFire.py](TowerFallFriendlyFire.py)** patch script.
- Your own legitimate installation of the game. **The game itself is not distributed here.**

### 1. Find the game folder

If you use Steam: **Library → TowerFall Ascension → Properties → Installed Files → Browse**. Other Windows storefronts: open the folder containing `TowerFall.exe`.

### 2. Put the script beside `TowerFall.exe`

Your folder should look like:

```text
TowerFall/
├── TowerFall.exe
└── TowerFallFriendlyFire.py
```

### 3. Close TowerFall and apply the patch

To open **Command Prompt** directly in the game folder:

1. Open the folder containing `TowerFall.exe` in File Explorer.
2. Click the address bar at the top (or press `Ctrl+L`).
3. Replace the folder path with `cmd` and press **Enter**.
4. Command Prompt opens in that folder automatically.

Run the following command:

```cmd
python TowerFallFriendlyFire.py --apply
```

The script checks whether the executable matches the inspected build, creates `TowerFall.exe.ff-original` as a backup, and verifies the patched output. **If it reports an unsupported executable, it will not modify the game.**

### 4. Enable developer console

1. Launch **TowerFall Ascension**.
2. Go to the game's **Options** menu.
3. **Enable the developer console** and save the setting.
4. Start a **Quest** or **Dark World** co-op level.
5. Open the console using **`~` (tilde)** on a typical US keyboard; the key may differ for other keyboard layouts.

### 5. Toggle friendly fire

Type the following **inside TowerFall's developer console** (no slash required):

```text
ffix
```

The console reports the resulting friendly-fire status:

| Reported status | Meaning |
|:--|:--|
| **OFF** | Friendly fire **disabled** — co-op teammates are protected by the game's built-in No Friendly Fire behavior. |
| **ON** | Friendly fire **enabled** — normal behavior restored. |

**Type `ffix` again to switch it back.** The command must be used after entering a playable Quest or Dark World co-op level, not from the main menu or level selection screen. If `ffix` produces no response, enter a playable co-op level and try again. It may not appear in the console's `help` list because it replaces an existing internal command.

## 🕹️ Tested behavior

| Test | Result |
|:--|:--|
| Quest co-op | ✅ Works |
| Dark World DLC co-op | ✅ Works |
| Toggle with `ffix` | ✅ Works |
| Changes levels within a session | ✅ Setting persists |
| Fully quits and relaunches game | ↩️ Returns to default |
| Separate mod loader | ✅ Not needed |
| Environment hazards / explosions | ⚠️ Do **not** assume these become harmless |

This is a **friendly-fire toggle**, not a global invincibility cheat. We have **not** claimed immunity from environmental hazards or that every possible co-op interaction is blocked.

## 💻 Compatibility

| Item | Information |
|:--|:--|
| Game | **TowerFall Ascension** |
| Confirmed in-game version | **v1.3.3.3** |
| Confirmed OS | **Windows PC** |
| Confirmed modes | **Quest and Dark World DLC** |
| Storefront | Tested using a Windows PC game installation; not tied to Steam APIs |
| Other PC versions/storefronts | May work **if their `TowerFall.exe` matches the supported bytes**. Not yet separately verified. |
| macOS / Linux / consoles | Not covered by this Windows executable patch |

> [!NOTE]
> **Version number alone is not enough.** This version of the patch script is deliberately **checksum-locked** to the exact inspected `TowerFall.exe` build. A PC copy using different executable bytes will be safely rejected even if its menu displays the same game version. Please [open an issue](../../issues) to discuss additional builds rather than bypassing the check.

### Executable identification (original, unmodified)

| Property | Value |
|:--|:--|
| File name | `TowerFall.exe` |
| File size | `1,864,704 bytes` |
| SHA-256 | `c1cec3b29b815e1cfc2755e1b471c6bbe37c915e466779e4b5d756c9b873a55d` |

The script also verifies the expected patched executable SHA-256 internally. These checks protect against patching the wrong build.

## ↩️ Uninstall / restore

1. **Close TowerFall completely.**
2. Open the folder containing the script and game in File Explorer. Click its address bar (or press `Ctrl+L`), replace the path with `cmd`, and press **Enter** to open Command Prompt in that folder.
3. Run:

```cmd
python TowerFallFriendlyFire.py --restore
```

This restores the verified original `TowerFall.exe` from `TowerFall.exe.ff-original`. The backup is retained as an additional safeguard.

If the backup is missing or corrupt, the script refuses to guess. Steam users can restore original game files through **Verify integrity of game files**. That may also remove the patch.

## 🔒 Safety & limitations

- The patch edits your local **`TowerFall.exe`**; it does **not** inject code into a running game.
- It repurposes the built-in developer-only **`test`** command, so that original test command is no longer available while patched.
- The patch is **not** a universal patcher for every build. Unsupported hashes are rejected without modifying the executable.
- It creates an original backup and validates it before patching; it does not modify save data.
- **Friendly fire resets on game restart.** Enable it each time you want it off.
- Other executable-altering mods may be incompatible; avoid stacking patches without checking.
- This is a **community-made, unofficial project**, not affiliated with or endorsed by TowerFall's developers.

## 🤝 Help test other versions

Have a different Windows PC build or storefront copy? [Open a compatibility report](../../issues) with your **in-game version**, **storefront**, **original executable SHA-256**, and whether the script accepted it. **Do not upload copyrighted game executables.**

To get the SHA-256 on Windows:

```powershell
Get-FileHash ".\TowerFall.exe" -Algorithm SHA256
```

Please report any unexpected behavior in [Issues](../../issues) before modifying code manually.

---

<div align="center">

**Enjoy co-op without accidentally shooting your teammates. 🏹**

*Made by players, for players. Keep the original game files safe.*

</div>
