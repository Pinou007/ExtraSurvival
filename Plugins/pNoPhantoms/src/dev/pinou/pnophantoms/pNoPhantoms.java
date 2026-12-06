package dev.pinou.pnophantoms;

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.EntityType;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.entity.CreatureSpawnEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class pNoPhantoms extends JavaPlugin implements Listener {
    private boolean enabledFeature;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        applyRules();
        getLogger().info("[pNoPhantoms] Loaded! Phantoms disabled=" + enabledFeature);
    }

    private void applyRules() {
        for (World w : Bukkit.getWorlds()) {
            Compat.setBoolGameRule(w, !enabledFeature, "spawn_phantoms", "doInsomnia");
        }
    }

    @EventHandler
    public void onPhantomSpawn(CreatureSpawnEvent e) {
        if (enabledFeature && e.getEntityType() == EntityType.PHANTOM) {
            e.setCancelled(true);
        }
    }

    @EventHandler
    public void onPhantomEggClick(PlayerInteractEvent e) {
        if (!enabledFeature) return;
        if ((e.getAction() == Action.RIGHT_CLICK_BLOCK || e.getAction() == Action.RIGHT_CLICK_AIR)
                && e.getItem() != null && e.getItem().getType() == Material.PHANTOM_SPAWN_EGG) {
            e.setCancelled(true);
            e.getPlayer().sendMessage(ChatColor.RED + "[pNoPhantoms] Phantoms are currently disabled!");
        }
    }

    @Override
    public boolean onCommand(CommandSender sender, Command cmd, String label, String[] args) {
        if (args.length > 0 && args[0].equalsIgnoreCase("enable")) {
            enabledFeature = false;
            getConfig().set("enabled", false);
            saveConfig();
            applyRules();
            sender.sendMessage(ChatColor.YELLOW + "[pNoPhantoms] Phantoms re-enabled.");
            return true;
        }
        if (args.length > 0 && args[0].equalsIgnoreCase("disable")) {
            enabledFeature = true;
            getConfig().set("enabled", true);
            saveConfig();
            applyRules();
            sender.sendMessage(ChatColor.GREEN + "[pNoPhantoms] Phantoms disabled.");
            return true;
        }
        sender.sendMessage(ChatColor.AQUA + "[pNoPhantoms] Status: " + (enabledFeature ? "DISABLED" : "ENABLED") + " | Use /pnophantoms <enable|disable>");
        return true;
    }
}
