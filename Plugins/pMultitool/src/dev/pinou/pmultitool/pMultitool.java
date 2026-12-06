package dev.pinou.pmultitool;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Tag;
import org.bukkit.block.Block;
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

public class pMultitool extends JavaPlugin implements Listener {
    private NamespacedKey tierKey;

    @Override
    public void onEnable() {
        tierKey = new NamespacedKey(this, "multitool_tier");
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMultitool] Loaded!");
    }

    @EventHandler
    public void onMineClick(PlayerInteractEvent e) {
        if (e.getAction() != Action.LEFT_CLICK_BLOCK || e.getClickedBlock() == null) return;
        ItemStack hand = e.getPlayer().getInventory().getItemInMainHand();
        if (hand.getType() == Material.AIR || !hand.hasItemMeta()) return;
        String tier = hand.getItemMeta().getPersistentDataContainer().get(tierKey, PersistentDataType.STRING);
        if (tier == null) return;

        Block b = e.getClickedBlock();
        String kind = "PICKAXE";
        if (Tag.MINEABLE_AXE.isTagged(b.getType())) kind = "AXE";
        else if (Tag.MINEABLE_SHOVEL.isTagged(b.getType())) kind = "SHOVEL";
        else if (Tag.MINEABLE_HOE.isTagged(b.getType())) kind = "HOE";

        Material target = Material.matchMaterial(tier.toUpperCase() + "_" + kind);
        if (target != null && hand.getType() != target) {
            ItemStack swapped = hand.clone();
            swapped.setType(target);
            e.getPlayer().getInventory().setItemInMainHand(swapped);
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (!(s instanceof Player p)) return true;
        String tier = (a.length > 0 ? a[0].toUpperCase() : "DIAMOND");
        Material mat = Material.matchMaterial(tier + "_PICKAXE");
        if (mat == null) {
            p.sendMessage(ChatColor.RED + "Usage: /pmultitool <stone|iron|diamond|netherite>");
            return true;
        }
        ItemStack item = new ItemStack(mat);
        ItemMeta meta = item.getItemMeta();
        if (meta != null) {
            meta.setDisplayName(ChatColor.AQUA + tier.substring(0, 1) + tier.substring(1).toLowerCase() + " Multitool");
            meta.getPersistentDataContainer().set(tierKey, PersistentDataType.STRING, tier);
            item.setItemMeta(meta);
        }
        p.getInventory().addItem(item);
        p.sendMessage(ChatColor.GREEN + "[pMultitool] Given " + tier + " Multitool!");
        return true;
    }
}
