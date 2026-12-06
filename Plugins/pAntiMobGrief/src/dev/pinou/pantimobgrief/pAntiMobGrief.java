package dev.pinou.pantimobgrief;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityChangeBlockEvent;
import org.bukkit.event.entity.EntityExplodeEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class pAntiMobGrief extends JavaPlugin implements Listener {
    private boolean enabledFeature;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pAntiMobGrief] Loaded!");
    }

    @EventHandler
    public void onEntityExplode(EntityExplodeEvent e) {
        if (enabledFeature && !(e.getEntity() instanceof Player)) {
            e.blockList().clear();
        }
    }

    @EventHandler
    public void onEntityChangeBlock(EntityChangeBlockEvent e) {
        if (enabledFeature && !(e.getEntity() instanceof Player)) {
            e.setCancelled(true);
        }
    }

    @Override
    public boolean onCommand(CommandSender sender, Command cmd, String label, String[] args) {
        if (args.length > 0 && args[0].equalsIgnoreCase("disable")) {
            enabledFeature = false;
        } else if (args.length > 0 && args[0].equalsIgnoreCase("enable")) {
            enabledFeature = true;
        } else {
            enabledFeature = !enabledFeature;
        }
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        sender.sendMessage(ChatColor.AQUA + "[pAntiMobGrief] Enabled: " + enabledFeature);
        return true;
    }
}
