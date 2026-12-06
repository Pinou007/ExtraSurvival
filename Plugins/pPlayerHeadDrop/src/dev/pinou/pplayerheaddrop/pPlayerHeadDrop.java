package dev.pinou.pplayerheaddrop;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.SkullMeta;
import org.bukkit.plugin.java.JavaPlugin;

public class pPlayerHeadDrop extends JavaPlugin implements Listener {
    private boolean enabledFeature;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pPlayerHeadDrop] Loaded!");
    }

    @EventHandler
    public void onPlayerDeath(PlayerDeathEvent e) {
        if (!enabledFeature) return;
        Player victim = e.getEntity();
        if (getConfig().getBoolean("require-player-kill", true) && victim.getKiller() == null) return;
        ItemStack skull = new ItemStack(Material.PLAYER_HEAD);
        SkullMeta meta = (SkullMeta) skull.getItemMeta();
        if (meta != null) {
            meta.setOwningPlayer(victim);
            skull.setItemMeta(meta);
        }
        e.getDrops().add(skull);
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pPlayerHeadDrop] Enabled: " + enabledFeature);
        return true;
    }
}
