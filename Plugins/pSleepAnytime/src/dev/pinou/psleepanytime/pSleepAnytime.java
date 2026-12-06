package dev.pinou.psleepanytime;

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Tag;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.player.PlayerBedEnterEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class pSleepAnytime extends JavaPlugin implements Listener {
    private boolean enabledFeature;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pSleepAnytime] Loaded!");
    }

    @EventHandler
    public void onBedClick(PlayerInteractEvent e) {
        if (!enabledFeature || e.getAction() != Action.RIGHT_CLICK_BLOCK || e.getClickedBlock() == null) return;
        if (!Tag.BEDS.isTagged(e.getClickedBlock().getType())) return;
        if (e.getPlayer().isSneaking()) return;
        e.setCancelled(true);
        e.getPlayer().sleep(e.getClickedBlock().getLocation(), true);
        World w = e.getClickedBlock().getWorld();
        Bukkit.getScheduler().runTaskLater(this, () -> {
            if (e.getPlayer().isSleeping()) {
                w.setTime(w.getTime() < 12541 ? 13000L : 1000L);
                w.setStorm(false);
                w.setThundering(false);
                e.getPlayer().wakeup(false);
                e.getPlayer().sendMessage(ChatColor.AQUA + "[pSleepAnytime] Rested!");
            }
        }, 25L);
    }

    @EventHandler
    public void onBedEnter(PlayerBedEnterEvent e) {
        if (enabledFeature) e.setUseBed(org.bukkit.event.Event.Result.ALLOW);
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pSleepAnytime] Enabled: " + enabledFeature);
        return true;
    }
}
