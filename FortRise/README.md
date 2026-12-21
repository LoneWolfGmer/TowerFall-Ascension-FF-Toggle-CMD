# Friendly Fire Toggle for FortRise

Preview 0.2.0 targets FortRise 5.5.0. Friendly fire is off by default in Quest
and Dark World. From the main menu, open **Mods → Friendly Fire Toggle**
to change **Friendly Fire**. FortRise saves your choice and the mod applies
it to new co-op runs. While playing, use **Pause → Settings → Friendly Fire**
to change the current run on the spot, then back out and resume. That choice
stays with the run across level transitions. The main-menu setting is the
default for the next run.

## Install the preview on Windows

1. If the standalone patch is installed, restore the original `TowerFall.exe`
   before launching FortRise for this test.
2. Get [FortRise 5.5.0](https://github.com/FortRise/FortRise/releases/tag/5.5.0).
   Extract the `win-x64` ZIP inside your TowerFall folder, so
   `TowerFall.exe` sits next to the extracted `FortRise` folder.
3. If preview 0.1.0 is installed, remove its mod ZIP first. Leave the new ZIP
   intact and place it in `FortRise/Mods`. Launch `FortRise.exe`.
4. Open **Mods → Friendly Fire Toggle**. **Friendly Fire → Off** enables the
   built-in teammate protection for new runs.
5. In Quest or Dark World, open **Pause → Settings**. Change **Friendly Fire**
   and resume the same level.

Quit FortRise and remove the mod ZIP to uninstall.

## In-game acceptance

- In a new two-player Quest run with the default **Off**, try an ordinary
  teammate arrow. Switch to **On** from the pause settings, resume the same
  level, and try the same shot. Turn it back **Off** and repeat.
- Repeat in Dark World with the DLC. Check enemy damage and level transitions.
- Restart FortRise and confirm the setting is saved. Check Versus with
  both settings and confirm that its own friendly-fire behavior still applies.

The built-in variant determines what damage is prevented. Check explosions
and environmental hazards separately before relying on protection from them.

## Build from source

Use the .NET 10 SDK and an installed copy of FortRise 5.5.0 that has been
launched once to generate `TowerFall.Patch.dll`.

```powershell
dotnet build -c Release -p:FortRisePath="C:\Path\To\TowerFall\FortRise"
```

For manual packaging, place the built `FriendlyFireToggle.dll` from
`bin/Release/net10.0/` alongside `meta.json` and `LICENSE.txt` at the root
of the mod ZIP. FortRise and game DLLs come from the player's installation.

[Standalone project](https://github.com/LoneWolfGmer/TowerFall-Ascension-FF-Toggle-CMD)
