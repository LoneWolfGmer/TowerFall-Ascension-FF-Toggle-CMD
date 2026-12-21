using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection.Emit;
using System.Runtime.CompilerServices;
using FortRise;
using HarmonyLib;
using Microsoft.Extensions.Logging;
using Monocle;
using TowerFall;

namespace LoneWolfGmer.FriendlyFireToggle;

public sealed class FriendlyFireModule : Mod
{
    private static readonly ConditionalWeakTable<Session, SessionSetting> Overrides = new();

    public FriendlyFireModule(IModContent content, IModuleContext context, ILogger logger)
        : base(content, context, logger)
    {
        context.Events.Level.LevelEntered += ApplyFriendlyFireSetting;

        var pauseSettings = AccessTools.DeclaredMethod(typeof(PauseMenu), "Settings", Type.EmptyTypes);
        if (pauseSettings is null)
        {
            logger.LogWarning("Friendly Fire Toggle could not find the FortRise pause settings menu.");
            return;
        }

        try
        {
            context.Harmony.Patch(pauseSettings, transpiler: new HarmonyMethod(AddPauseToggle));
        }
        catch (Exception exception)
        {
            logger.LogWarning(exception, "Friendly Fire Toggle could not add the in-game setting.");
        }
    }

    public override ModuleSettings CreateSettings() => new FriendlyFireSettings();

    private void ApplyFriendlyFireSetting(object? sender, Level level)
    {
        var matchSettings = level.Session.MatchSettings;
        if (IsSupportedMode(matchSettings.Mode))
        {
            var friendlyFireEnabled = Overrides.TryGetValue(level.Session, out var sessionSetting)
                ? sessionSetting.Enabled
                : GetSettings<FriendlyFireSettings>()?.FriendlyFireEnabled ?? false;
            matchSettings.Variants.NoFriendlyFire.Value = !friendlyFireEnabled;
        }
    }

    private static bool IsSupportedMode(Modes mode) => mode is Modes.Quest or Modes.DarkWorld;

    private static IEnumerable<CodeInstruction> AddPauseToggle(IEnumerable<CodeInstruction> instructions)
    {
        var code = instructions.ToList();
        var containerConstructor = AccessTools.Constructor(typeof(TextContainer), [typeof(int)]);
        var index = code.FindIndex(instruction => instruction.opcode == OpCodes.Newobj &&
            Equals(instruction.operand, containerConstructor));
        if (index < 0)
        {
            throw new InvalidOperationException("The FortRise pause settings container was not found.");
        }

        // The new menu is on the stack. Pass a copy to AddToggle before FortRise lays it out.
        code.InsertRange(index + 1,
        [
            new CodeInstruction(OpCodes.Dup),
            new CodeInstruction(OpCodes.Call, AccessTools.DeclaredMethod(typeof(FriendlyFireModule), nameof(AddToggle))),
        ]);
        return code;
    }

    private static void AddToggle(TextContainer container)
    {
        if (Engine.Instance.Scene is not Level level || !IsSupportedMode(level.Session.MatchSettings.Mode))
        {
            return;
        }

        var session = level.Session;
        var noFriendlyFire = session.MatchSettings.Variants.NoFriendlyFire;
        var toggle = new TextContainer.Toggleable("Friendly Fire", !noFriendlyFire.Value);
        toggle.Change(enabled =>
        {
            Overrides.GetValue(session, static _ => new SessionSetting()).Enabled = enabled;
            noFriendlyFire.Value = !enabled;
        });
        container.Add(toggle);
    }

    private sealed class SessionSetting
    {
        public bool Enabled { get; set; }
    }
}

public sealed class FriendlyFireSettings : ModuleSettings
{
    public bool FriendlyFireEnabled { get; set; }

    public override void Create(ISettingsCreate settings)
    {
        settings.CreateOnOff("Friendly Fire", FriendlyFireEnabled, enabled => FriendlyFireEnabled = enabled);
    }
}
