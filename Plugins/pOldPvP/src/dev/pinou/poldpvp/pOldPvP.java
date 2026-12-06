package dev.pinou.poldpvp;

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class pOldPvP extends JavaPlugin implements Listener {
    private boolean enabledFeature;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        for (Player p : Bukkit.getOnlinePlayers()) apply(p);
        getLogger().info("[pOldPvP] Loaded!");
    }

    private void apply(Player p) {
        Compat.setAttributeBase(p, "attack_speed", "GENERIC_ATTACK_SPEED", enabledFeature ? 1024.0 : 4.0);
    }

    @EventHandler
    public void onJoin(PlayerJoinEvent e) {
        apply(e.getPlayer());
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        for (Player p : Bukkit.getOnlinePlayers()) apply(p);
        s.sendMessage(ChatColor.AQUA + "[pOldPvP] 1.8 Spam-Click PvP: " + (enabledFeature ? "ENABLED" : "DISABLED"));
        return true;
    }
}
