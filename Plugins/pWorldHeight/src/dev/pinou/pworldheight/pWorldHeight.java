package dev.pinou.pworldheight;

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

public class pWorldHeight extends JavaPlugin implements Listener {
    private double reach;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        reach = getConfig().getDouble("block-reach", 10.0);
        Bukkit.getPluginManager().registerEvents(this, this);
        for (Player p : Bukkit.getOnlinePlayers()) apply(p);
        getLogger().info("[pWorldHeight] Loaded! Reach=" + reach + " (Pair with ExtraWorldHeight datapack for Y=-2032..2031)");
    }

    private void apply(Player p) {
        Compat.setAttributeBase(p, "block_interaction_range", "PLAYER_BLOCK_INTERACTION_RANGE", reach);
    }

    @EventHandler
    public void onJoin(PlayerJoinEvent e) {
        apply(e.getPlayer());
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (a.length > 0) {
            try {
                reach = Double.parseDouble(a[0]);
                getConfig().set("block-reach", reach);
                saveConfig();
                for (Player p : Bukkit.getOnlinePlayers()) apply(p);
                s.sendMessage(ChatColor.GREEN + "[pWorldHeight] Block reach set to " + reach);
                return true;
            } catch (NumberFormatException ignored) {}
        }
        s.sendMessage(ChatColor.AQUA + "[pWorldHeight] Current reach: " + reach + " | Usage: /pworldheight <blocks>");
        return true;
    }
}
