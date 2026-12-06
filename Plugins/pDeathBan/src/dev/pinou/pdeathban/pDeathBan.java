package dev.pinou.pdeathban;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.configuration.file.YamlConfiguration;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.event.player.AsyncPlayerPreLoginEvent;
import org.bukkit.plugin.java.JavaPlugin;

import java.io.File;
import java.io.IOException;
import java.util.UUID;

public class pDeathBan extends JavaPlugin implements Listener {
    private boolean enabledFeature;
    private File bansFile;
    private YamlConfiguration bans;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        bansFile = new File(getDataFolder(), "bans.yml");
        bans = YamlConfiguration.loadConfiguration(bansFile);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pDeathBan] Loaded! Duration=" + getConfig().getLong("ban-minutes", 30) + " min (real-time)");
    }

    private void saveBans() {
        try { bans.save(bansFile); } catch (IOException ignored) {}
    }

    @EventHandler
    public void onDeath(PlayerDeathEvent e) {
        if (!enabledFeature) return;
        Player p = e.getEntity();
        long mins = getConfig().getLong("ban-minutes", 30L);
        long until = System.currentTimeMillis() + mins * 60_000L;
        bans.set(p.getUniqueId().toString(), until);
        saveBans();
        Bukkit.getScheduler().runTaskLater(this, () -> {
            if (p.isOnline()) p.kickPlayer(ChatColor.RED + "You died! Death ban active for " + mins + " minutes.");
        }, 2L);
    }

    @EventHandler
    public void onPreLogin(AsyncPlayerPreLoginEvent e) {
        if (!enabledFeature) return;
        String key = e.getUniqueId().toString();
        long until = bans.getLong(key, 0L);
        long rem = until - System.currentTimeMillis();
        if (rem > 0) {
            long mins = (rem / 60_000L) + 1;
            e.disallow(AsyncPlayerPreLoginEvent.Result.KICK_BANNED, ChatColor.RED + "Death ban active! Time remaining: ~" + mins + " min.");
        } else if (until > 0) {
            bans.set(key, null);
            saveBans();
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (a.length >= 2 && a[0].equalsIgnoreCase("unban")) {
            @SuppressWarnings("deprecation")
            var off = Bukkit.getOfflinePlayer(a[1]);
            bans.set(off.getUniqueId().toString(), null);
            saveBans();
            s.sendMessage(ChatColor.GREEN + "[pDeathBan] Unbanned " + a[1]);
            return true;
        }
        if (a.length >= 2 && a[0].equalsIgnoreCase("minutes")) {
            getConfig().set("ban-minutes", Long.parseLong(a[1]));
            saveConfig();
            s.sendMessage(ChatColor.GREEN + "[pDeathBan] Ban minutes set to " + a[1]);
            return true;
        }
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pDeathBan] Enabled: " + enabledFeature);
        return true;
    }
}
