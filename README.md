<div align="center">

# 🏹 TowerFall Ascension — Friendly Fire Toggle CMD

**A tiny, reversible patch that adds a co-op friendly-fire console toggle to TowerFall Ascension and the Dark World DLC.**

![Game version](https://img.shields.io/badge/tested-v1.3.3.3-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20PC-0078D6)
![Quest](https://img.shields.io/badge/Quest-tested-success)
![Dark World](https://img.shields.io/badge/Dark%20World-tested-success)
![Mod loader](https://img.shields.io/badge/mod%20loader-not%20required-informational)
![Release status](https://img.shields.io/badge/release-v1.0%20RC1-orange)

**[Download](#-download) · [Quick start](#-quick-start) · [Commands](#-in-game-command) · [Compatibility](#-compatibility) · [Restore](#-uninstall--restore) · [License](#-license--attribution)**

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
> **Enable Dev Mode in TowerFall's in-game Options first.** The command is entered in the **game console**, not in Windows Command Prompt. As with all executable patches, **close TowerFall before installing or restoring**.

## 📦 Download

**[Download RC1 from the official release](https://github.com/LoneWolfGmer/TowerFall-Ascension-FF-Toggle-CMD/releases/tag/v1.0-rc1)** (Windows x64).

This ZIP contains the standalone Windows patcher, a Python alternative, instructions, source code, and checksums. **Python is not required for the Windows patcher.** Download the named ZIP rather than GitHub's automatically generated source-code archive.

ZIP SHA-256:

```text
35c4a4f36702772777af5e88ad7e25bb752313a39f4ed6f5a9ad7325ee630143
```

## 🚀 Quick start

### What you need

- A **64-bit Windows PC** copy of **TowerFall Ascension v1.3.3.3** (with Dark World if you want to use the DLC mode).
- The **[RC1 ZIP](https://github.com/LoneWolfGmer/TowerFall-Ascension-FF-Toggle-CMD/releases/tag/v1.0-rc1)** above.
- Your own legitimate installation of the game. **The game itself is not distributed here.**

### 1. Find the game folder

If you use Steam: **Library → TowerFall Ascension → Properties → Installed Files → Browse**. Other Windows storefronts: open the folder containing `TowerFall.exe`.

### 2. Extract the ZIP into the game folder

Right-click the downloaded ZIP and choose **Extract All**. Select the folder containing `TowerFall.exe` as the destination. Windows may default to creating an additional folder named after the ZIP; make sure the extracted `FriendlyFirePatcher` folder is directly inside the game folder:

```text
TowerFall/
├── TowerFall.exe
└── FriendlyFirePatcher/
    ├── TowerFallFriendlyFire.exe
    ├── TowerFallFriendlyFire.py
    ├── README.txt
    ├── SHA256SUMS.txt
    └── source/
```

Alternatively, place `TowerFallFriendlyFire.exe` directly beside `TowerFall.exe`. Do not run the patcher from inside the ZIP.

### 3. Close TowerFall and install the toggle

1. **Close TowerFall completely.**
2. Open the extracted `FriendlyFirePatcher` folder.
3. Double-click **`TowerFallFriendlyFire.exe`**.
4. Select **1 (Install toggle)** and press Enter.
5. Wait for the installation and verification message. Select **4 (Exit)** when finished.

| Menu option | Action |
|:--|:--|
| **1** | Install the friendly-fire toggle |
| **2** | Restore the original game executable |
| **3** | Check installation status |
| **4** | Exit the patcher |

The patcher checks the supported game hash, creates and verifies `TowerFall.exe.ff-original` beside the game executable, and verifies the patched output. **If it reports an unsupported executable, it will not modify it.**

### 4. Enable Dev Mode

1. Launch **TowerFall Ascension**.
2. Go to the game's **Options** menu.
3. **Enable Dev Mode** and save the setting.
4. Start a **Quest** or **Dark World** co-op level and wait until you can control your character.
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

**Type `ffix` again to switch it back.** The command must be used after entering a playable Quest or Dark World co-op level, not from the main menu, level selection screen, or between rounds. If `ffix` produces no response, enter a playable co-op level and try again. It may not appear in the console's `help` list because it replaces an existing internal command.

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
> **Version number alone is not enough.** This version of the patcher is deliberately **checksum-locked** to the exact inspected `TowerFall.exe` build. A PC copy using different executable bytes will be safely rejected even if its menu displays the same game version. Please [open an issue](../../issues) to discuss additional builds rather than bypassing the check.

### Executable identification (original, unmodified)

| Property | Value |
|:--|:--|
| File name | `TowerFall.exe` |
| File size | `1,864,704 bytes` |
| SHA-256 | `c1cec3b29b815e1cfc2755e1b471c6bbe37c915e466779e4b5d756c9b873a55d` |

The patcher also verifies the expected patched executable SHA-256 internally. These checks protect against patching the wrong build.

## ↩️ Uninstall / restore

1. **Close TowerFall completely.**
2. Run `TowerFallFriendlyFire.exe` again from the extracted folder.
3. Select **2 (Restore original)** and press Enter.
4. Confirm the original was restored and verified; select **3 (Check status)** if desired.

This restores the verified original `TowerFall.exe` from `TowerFall.exe.ff-original`. The backup is retained as an additional safeguard.

If the backup is missing or corrupt, the patcher refuses to guess. Steam users can restore original game files through **Verify integrity of game files**. That may also remove the patch. After successful restoration, you can delete the patcher folder if you no longer need it.

## 🐍 Optional Python method

If you prefer to use Python 3, the ZIP includes the equivalent script. It is also available as [TowerFallFriendlyFire.py](TowerFallFriendlyFire.py).

1. Install Python 3 if necessary and ensure the `python` command is available.
2. Keep the script in `FriendlyFirePatcher` (directly inside the game folder) or next to `TowerFall.exe`.
3. Close TowerFall. In File Explorer, open the folder containing the script.
4. Click the address bar (or press `Ctrl+L`), replace its path with `cmd`, and press Enter.

Run the appropriate command:

```cmd
python TowerFallFriendlyFire.py --apply
python TowerFallFriendlyFire.py --restore
python TowerFallFriendlyFire.py
```

Run only the command corresponding to the action you want. The final command checks the installation status without modifying the game.

## 🛠️ Source and release status

**v1.0 RC1** adds a custom icon and Windows version information to the player-tested Preview 2 patcher. A static comparison verified that all original executable sections remained byte-for-byte identical; only the resource section and associated headers changed. Preview 2 installation, restoration, reinstallation and in-game toggling were player-tested. RC1 still awaits its own Windows runtime retest.

The ZIP includes the Go source, Python alternative, icon assets, Windows resource-building script, and SHA-256 checksums. See its `README.txt` for the build instructions.

The Windows patcher is unsigned and intentionally modifies a local game executable. An owner scan reported a single Trapmine machine-learning detection (`Malicious.high.ml.score`). That is consistent with a possible false positive but is not proof of safety. The RC1 ZIP was statically audited and its file checksums verified. Keep antivirus protection enabled and do not ignore unexpected warnings or detections.

## 🔒 Safety & limitations

- The patch edits your local **`TowerFall.exe`**; it does **not** inject code into a running game.
- It repurposes the built-in developer-only **`test`** command, so that original test command is no longer available while patched.
- The patch is **not** a universal patcher for every build. Unsupported hashes are rejected without modifying the executable.
- It creates an original backup and validates it before patching; it does not modify save data.
- **Friendly fire resets on game restart.** Enable it each time you want it off.
- Other executable-altering mods may be incompatible; avoid stacking patches without checking.
- This is a **community-made, unofficial project**, not affiliated with or endorsed by TowerFall's developers.

## 📜 License & attribution

This project is distributed under the [LoneWolfGmer Personal-Use Freeware License](LICENSE.txt). It is **free for personal, noncommercial use**, with source code available for inspection. It is not an open-source license.

Please share the official project or release link rather than uploading copies elsewhere. Redistribution, modification, commercial use, and removal or misrepresentation of creator attribution require permission, subject to applicable law and GitHub's Terms of Service. See the full license for details.

Project maintainer and creator attribution: **LoneWolfGmer**. TowerFall Ascension and Dark World are owned by their respective rights holders; this is an unofficial utility.

## 🤝 Help test other versions

Have a different Windows PC build or storefront copy? [Open a compatibility report](../../issues) with your **in-game version**, **storefront**, **original executable SHA-256**, and whether the patcher accepted it. **Do not upload copyrighted game executables.**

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
