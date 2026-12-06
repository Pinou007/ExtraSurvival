package dev.pinou.pmobeggdrops;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.Animals;
import org.bukkit.entity.Boss;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.concurrent.ThreadLocalRandom;

public class pMobEggDrops extends JavaPlugin implements Listener {
    private boolean enabledFeature;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMobEggDrops] Loaded!");
    }

    @EventHandler
    public void onMobDeath(EntityDeathEvent e) {
        if (!enabledFeature || e.getEntity().getKiller() == null) return;
        Material egg = Material.matchMaterial(e.getEntityType().name() + "_SPAWN_EGG");
        if (egg == null) return;

        Player killer = e.getEntity().getKiller();
        double base = (e.getEntity() instanceof Animals)
                ? getConfig().getDouble("passive-chance", 0.12)
                : (e.getEntity() instanceof Boss ? getConfig().getDouble("rare-chance", 0.03) : getConfig().getDouble("hostile-chance", 0.06));
        double bonus = getConfig().getDouble("looting-bonus", 0.02);
        int looting = killer.getInventory().getItemInMainHand().getEnchantmentLevel(Enchantment.LOOTING);

        if (ThreadLocalRandom.current().nextDouble() <= base + looting * bonus) {
            e.getDrops().add(new ItemStack(egg));
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (a.length > 0 && a[0].equalsIgnoreCase("reload")) {
            reloadConfig();
            enabledFeature = getConfig().getBoolean("enabled", true);
            s.sendMessage(ChatColor.GREEN + "[pMobEggDrops] Reloaded.");
            return true;
        }
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMobEggDrops] Enabled: " + enabledFeature);
        return true;
    }
}
