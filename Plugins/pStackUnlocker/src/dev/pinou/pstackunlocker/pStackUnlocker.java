package dev.pinou.pstackunlocker;

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityPickupItemEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.EnumSet;
import java.util.Set;

public class pStackUnlocker extends JavaPlugin implements Listener {
    private int maxStack;
    private final Set<Material> targets = EnumSet.of(
        Material.ENDER_PEARL, Material.SNOWBALL, Material.EGG,
        Material.POTION, Material.SPLASH_POTION, Material.LINGERING_POTION,
        Material.TOTEM_OF_UNDYING, Material.ENCHANTED_BOOK, Material.SADDLE,
        Material.BUCKET, Material.WATER_BUCKET, Material.LAVA_BUCKET,
        Material.HONEY_BOTTLE, Material.CAKE, Material.ARMOR_STAND, Material.MINECART
    );

    @Override
    public void onEnable() {
        saveDefaultConfig();
        maxStack = Math.max(1, Math.min(99, getConfig().getInt("max-stack-size", 64)));
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pStackUnlocker] Loaded! Max stack size: " + maxStack);
    }

    private void patch(ItemStack item) {
        if (item == null || !targets.contains(item.getType())) return;
        ItemMeta meta = item.getItemMeta();
        Compat.setMaxStackSizeSafe(meta, maxStack);
        item.setItemMeta(meta);
    }

    @EventHandler
    public void onPickup(EntityPickupItemEvent e) {
        if (e.getEntity() instanceof Player) {
            patch(e.getItem().getItemStack());
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (a.length > 0) {
            try {
                maxStack = Math.max(1, Math.min(99, Integer.parseInt(a[0])));
                getConfig().set("max-stack-size", maxStack);
                saveConfig();
                for (Player p : Bukkit.getOnlinePlayers()) {
                    for (ItemStack it : p.getInventory().getContents()) patch(it);
                }
                s.sendMessage(ChatColor.GREEN + "[pStackUnlocker] Max stack size set to " + maxStack);
                return true;
            } catch (NumberFormatException ignored) {}
        }
        s.sendMessage(ChatColor.AQUA + "[pStackUnlocker] Current max stack: " + maxStack + " | Usage: /pstackunlocker <1-99>");
        return true;
    }
}
