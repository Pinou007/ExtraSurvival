package dev.pinou.pantimobgrief;

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.EntityType;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.entity.CreatureSpawnEvent;
import org.bukkit.event.entity.EntityChangeBlockEvent;
import org.bukkit.event.entity.EntityExplodeEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class pAntiMobGrief extends JavaPlugin implements Listener {
    private boolean enabledFeature;
    private boolean disablePhantoms;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        disablePhantoms = getConfig().getBoolean("disable-phantoms", false);
        Bukkit.getPluginManager().registerEvents(this, this);
        applyRules();
        getLogger().info("[pAntiMobGrief] Loaded! disable-phantoms=" + disablePhantoms);
    }

    private void applyRules() {
        for (World w : Bukkit.getWorlds()) {
            Compat.setBoolGameRule(w, !disablePhantoms, "spawn_phantoms", "doInsomnia");
        }
    }

    @EventHandler
    public void onEntityExplode(EntityExplodeEvent e) {
        if (enabledFeature && !(e.getEntity() instanceof Player)) e.blockList().clear();
    }

    @EventHandler
    public void onEntityChangeBlock(EntityChangeBlockEvent e) {
        if (enabledFeature && !(e.getEntity() instanceof Player)) e.setCancelled(true);
    }

    @EventHandler
    public void onPhantomSpawn(CreatureSpawnEvent e) {
        if (disablePhantoms && e.getEntityType() == EntityType.PHANTOM) e.setCancelled(true);
    }

    @EventHandler
    public void onPhantomEggClick(PlayerInteractEvent e) {
        if (!disablePhantoms) return;
        if ((e.getAction() == Action.RIGHT_CLICK_AIR || e.getAction() == Action.RIGHT_CLICK_BLOCK)
                && e.getItem() != null && e.getItem().getType() == Material.PHANTOM_SPAWN_EGG) {
            e.setCancelled(true);
            e.getPlayer().sendMessage(ChatColor.RED + "[pAntiMobGrief] Phantoms are currently disabled!");
        }
    }

    @Override
    public boolean onCommand(CommandSender sender, Command cmd, String label, String[] args) {
        if (args.length > 0 && args[0].equalsIgnoreCase("phantoms")) {
            disablePhantoms = !disablePhantoms;
            getConfig().set("disable-phantoms", disablePhantoms);
            saveConfig();
            applyRules();
            sender.sendMessage(ChatColor.AQUA + "[pAntiMobGrief] Disable Phantoms: " + disablePhantoms);
            return true;
        }
        if (args.length > 0 && args[0].equalsIgnoreCase("disable")) enabledFeature = false;
        else if (args.length > 0 && args[0].equalsIgnoreCase("enable")) enabledFeature = true;
        else if (args.length > 0 && args[0].equalsIgnoreCase("settings")) {
            sender.sendMessage(ChatColor.GOLD + "=== pAntiMobGrief Settings ===");
            sender.sendMessage(ChatColor.GRAY + "- Mob Grief Protection: " + enabledFeature);
            sender.sendMessage(ChatColor.GRAY + "- Disable Phantoms: " + disablePhantoms + " (/pantimobgrief phantoms)");
            return true;
        } else enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        sender.sendMessage(ChatColor.AQUA + "[pAntiMobGrief] Mob Grief Protection: " + enabledFeature + " | Disable Phantoms: " + disablePhantoms);
        return true;
    }
}
