package dev.pinou.pnolocatebar;

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.world.WorldLoadEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class pNoLocateBar extends JavaPlugin implements Listener {
    private boolean enabledFeature;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        applyAll();
        getLogger().info("[pNoLocateBar] Loaded!");
    }

    private void applyAll() {
        for (World w : Bukkit.getWorlds()) {
            Compat.setBoolGameRule(w, !enabledFeature, "locator_bar", "locatorBar");
        }
    }

    @EventHandler
    public void onWorldLoad(WorldLoadEvent e) {
        Compat.setBoolGameRule(e.getWorld(), !enabledFeature, "locator_bar", "locatorBar");
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        applyAll();
        s.sendMessage(ChatColor.AQUA + "[pNoLocateBar] Locator Bar disabled: " + enabledFeature);
        return true;
    }
}
