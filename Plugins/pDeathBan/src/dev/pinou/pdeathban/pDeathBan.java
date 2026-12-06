package dev.pinou.pdeathban;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.GameMode;
import org.bukkit.Location;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.configuration.file.YamlConfiguration;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.event.player.AsyncPlayerPreLoginEvent;
import org.bukkit.event.player.PlayerMoveEvent;
import org.bukkit.event.player.PlayerRespawnEvent;
import org.bukkit.plugin.java.JavaPlugin;

import java.io.File;
import java.io.IOException;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

public class pDeathBan extends JavaPlugin implements Listener {
    private boolean enabledFeature;
    private File bansFile;
    private YamlConfiguration bans;
    private final Map<UUID, Location> deathLocks = new ConcurrentHashMap<>();

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        bansFile = new File(getDataFolder(), "bans.yml");
        bans = YamlConfiguration.loadConfiguration(bansFile);
        Bukkit.getPluginManager().registerEvents(this, this);

        Bukkit.getScheduler().runTaskTimer(this, () -> {
            if (!enabledFeature) return;
            long now = System.currentTimeMillis();
            for (Player p : Bukkit.getOnlinePlayers()) {
                long until = bans.getLong(p.getUniqueId().toString(), 0L);
                if (until <= 0) continue;
                long rem = until - now;
                if (rem <= 0) {
                    bans.set(p.getUniqueId().toString(), null);
                    saveBans();
                    deathLocks.remove(p.getUniqueId());
                    p.setGameMode(GameMode.SURVIVAL);
                    p.sendTitle("", "", 0, 1, 0);
                    p.sendMessage(ChatColor.GREEN + "[pDeathBan] Your death lockout has expired. Welcome back!");
                } else {
                    if (p.getGameMode() != GameMode.SPECTATOR) p.setGameMode(GameMode.SPECTATOR);
                    Location lock = deathLocks.get(p.getUniqueId());
                    if (lock != null && (!p.getWorld().equals(lock.getWorld()) || p.getLocation().distanceSquared(lock) > 0.25)) {
                        p.teleport(lock);
                    }
                    long secs = (rem / 1000L);
                    long m = secs / 60L;
                    long s = secs % 60L;
                    p.sendTitle(ChatColor.RED + "" + ChatColor.BOLD + "YOU DIED",
                                ChatColor.GRAY + "Respawn in " + ChatColor.GOLD + String.format("%02d:%02d", m, s),
                                0, 25, 5);
                }
            }
        }, 20L, 20L);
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
        Location loc = p.getLocation().getBlock().getLocation().add(0.5, 0.0, 0.5);
        deathLocks.put(p.getUniqueId(), loc);
        if (getConfig().getString("mode", "spectator").equalsIgnoreCase("kick")) {
            Bukkit.getScheduler().runTaskLater(this, () -> {
                if (p.isOnline()) p.kickPlayer(ChatColor.RED + "You died! Death ban active for " + mins + " minutes.");
            }, 2L);
        }
    }

    @EventHandler
    public void onRespawn(PlayerRespawnEvent e) {
        if (!enabledFeature) return;
        Location lock = deathLocks.get(e.getPlayer().getUniqueId());
        if (lock != null) {
            e.setRespawnLocation(lock);
            Bukkit.getScheduler().runTaskLater(this, () -> e.getPlayer().setGameMode(GameMode.SPECTATOR), 1L);
        }
    }

    @EventHandler
    public void onMove(PlayerMoveEvent e) {
        if (!enabledFeature) return;
        Location lock = deathLocks.get(e.getPlayer().getUniqueId());
        if (lock != null && e.getTo() != null && (!e.getTo().getWorld().equals(lock.getWorld()) || e.getTo().distanceSquared(lock) > 0.25)) {
            e.setTo(lock);
        }
    }

    @EventHandler
    public void onPreLogin(AsyncPlayerPreLoginEvent e) {
        if (!enabledFeature || !getConfig().getString("mode", "spectator").equalsIgnoreCase("kick")) return;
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
            deathLocks.remove(off.getUniqueId());
            saveBans();
            if (off.isOnline() && off.getPlayer() != null) off.getPlayer().setGameMode(GameMode.SURVIVAL);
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
