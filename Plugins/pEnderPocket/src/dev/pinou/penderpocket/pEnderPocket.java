package dev.pinou.penderpocket;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.plugin.java.JavaPlugin;

public class pEnderPocket extends JavaPlugin implements Listener {
    private NamespacedKey pocketKey;

    @Override
    public void onEnable() {
        pocketKey = new NamespacedKey(this, "ender_pocket");
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pEnderPocket] Loaded!");
    }

    @EventHandler
    public void onUse(PlayerInteractEvent e) {
        if (e.getAction() != Action.RIGHT_CLICK_AIR && e.getAction() != Action.RIGHT_CLICK_BLOCK) return;
        ItemStack hand = e.getItem();
        if (hand == null || !hand.hasItemMeta()) return;
        if (hand.getItemMeta().getPersistentDataContainer().has(pocketKey, PersistentDataType.BYTE)) {
            e.setCancelled(true);
            e.getPlayer().openInventory(e.getPlayer().getEnderChest());
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (!(s instanceof Player p)) return true;
        ItemStack item = new ItemStack(Material.ENDER_CHEST);
        ItemMeta meta = item.getItemMeta();
        if (meta != null) {
            meta.setDisplayName(ChatColor.LIGHT_PURPLE + "Ender Pocket");
            meta.getPersistentDataContainer().set(pocketKey, PersistentDataType.BYTE, (byte) 1);
            item.setItemMeta(meta);
        }
        p.getInventory().addItem(item);
        p.sendMessage(ChatColor.LIGHT_PURPLE + "[pEnderPocket] Right-click to open your Ender Chest anywhere!");
        return true;
    }
}
