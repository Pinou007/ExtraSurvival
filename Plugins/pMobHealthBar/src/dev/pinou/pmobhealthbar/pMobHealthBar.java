package dev.pinou.pmobhealthbar;

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeInstance;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

public class pMobHealthBar extends JavaPlugin implements Listener {
    private boolean enabledFeature;
    private final Map<UUID, Long> expireAt = new ConcurrentHashMap<>();

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        Bukkit.getScheduler().runTaskTimer(this, () -> {
            long now = System.currentTimeMillis();
            expireAt.entrySet().removeIf(entry -> {
                if (now < entry.getValue()) return false;
                var ent = Bukkit.getEntity(entry.getKey());
                if (ent instanceof LivingEntity le) {
                    le.setCustomName(null);
                    le.setCustomNameVisible(false);
                }
                return true;
            });
        }, 20L, 20L);
        getLogger().info("[pMobHealthBar] Loaded!");
    }

    @EventHandler
    public void onHit(EntityDamageByEntityEvent e) {
        if (!enabledFeature || !(e.getEntity() instanceof LivingEntity le) || le instanceof Player) return;
        if (le.getCustomName() != null && !expireAt.containsKey(le.getUniqueId())) return;

        Bukkit.getScheduler().runTaskLater(this, () -> {
            if (le.isDead()) return;
            Attribute maxAttr = Compat.resolveAttribute("max_health", "GENERIC_MAX_HEALTH");
            AttributeInstance inst = maxAttr != null ? le.getAttribute(maxAttr) : null;
            double maxHp = inst != null ? inst.getValue() : 20.0;
            double hp = Math.max(0.0, le.getHealth());
            int curHearts = (int) Math.ceil(hp / 2.0);
            int maxHearts = (int) Math.ceil(maxHp / 2.0);
            String label;
            if (maxHearts <= 10) {
                label = ChatColor.RED + "\u2764".repeat(Math.max(0, curHearts)) + ChatColor.DARK_GRAY + "\u2661".repeat(Math.max(0, maxHearts - curHearts));
            } else {
                int scaled = (int) Math.round((hp / maxHp) * 10.0);
                label = ChatColor.RED + "\u2764".repeat(Math.max(0, scaled)) + ChatColor.DARK_GRAY + "\u2661".repeat(Math.max(0, 10 - scaled))
                        + ChatColor.WHITE + " (" + curHearts + "/" + maxHearts + "\u2764)";
            }
            le.setCustomName(label);
            le.setCustomNameVisible(true);
            expireAt.put(le.getUniqueId(), System.currentTimeMillis() + getConfig().getLong("hide-after-ms", 5000L));
        }, 1L);
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMobHealthBar] Enabled: " + enabledFeature);
        return true;
    }
}
