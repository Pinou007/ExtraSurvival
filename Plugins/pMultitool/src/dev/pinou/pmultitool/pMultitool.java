package dev.pinou.pmultitool;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Tag;
import org.bukkit.block.Block;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.player.PlayerAnimationEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.List;

public class pMultitool extends JavaPlugin implements Listener {
    private NamespacedKey tierKey;

    @Override
    public void onEnable() {
        tierKey = new NamespacedKey(this, "multitool_tier");
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMultitool] Loaded!");
    }

    private void swapTool(Player p, ItemStack hand, String tier, String kind) {
        Material target = Material.matchMaterial(tier.toUpperCase() + "_" + kind);
        if (target != null && hand.getType() != target) {
            ItemStack swapped = hand.clone();
            swapped.setType(target);
            p.getInventory().setItemInMainHand(swapped);
        }
    }

    private String getTier(ItemStack hand) {
        if (hand == null || hand.getType() == Material.AIR || !hand.hasItemMeta()) return null;
        return hand.getItemMeta().getPersistentDataContainer().get(tierKey, PersistentDataType.STRING);
    }

    private String kindForBlock(Block b) {
        Material m = b.getType();
        if (Tag.MINEABLE_AXE.isTagged(m)) return "AXE";
        if (Tag.MINEABLE_SHOVEL.isTagged(m)) return "SHOVEL";
        if (Tag.MINEABLE_HOE.isTagged(m)) return "HOE";
        if (Tag.MINEABLE_PICKAXE.isTagged(m)) return "PICKAXE";
        return "PICKAXE"; // Fallback if block has no mineable tag
    }

    @EventHandler
    public void onMineClick(PlayerInteractEvent e) {
        if (e.getAction() != Action.LEFT_CLICK_BLOCK || e.getClickedBlock() == null) return;
        ItemStack hand = e.getPlayer().getInventory().getItemInMainHand();
        String tier = getTier(hand);
        if (tier != null) swapTool(e.getPlayer(), hand, tier, kindForBlock(e.getClickedBlock()));
    }

    @EventHandler
    public void onSwing(PlayerAnimationEvent e) {
        Player p = e.getPlayer();
        ItemStack hand = p.getInventory().getItemInMainHand();
        String tier = getTier(hand);
        if (tier == null) return;
        var res = p.getWorld().rayTraceEntities(p.getEyeLocation(), p.getEyeLocation().getDirection(), 5.0, ent -> ent != p && ent instanceof LivingEntity);
        if (res != null && res.getHitEntity() instanceof LivingEntity) {
            swapTool(p, hand, tier, "SWORD");
            return;
        }
        Block target = p.getTargetBlockExact(5);
        if (target != null && !target.getType().isAir()) {
            swapTool(p, hand, tier, kindForBlock(target));
        }
    }

    @EventHandler
    public void onHitEntity(EntityDamageByEntityEvent e) {
        if (e.getDamager() instanceof Player p) {
            ItemStack hand = p.getInventory().getItemInMainHand();
            String tier = getTier(hand);
            if (tier != null) swapTool(p, hand, tier, "SWORD");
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
        String pretty = tier.substring(0, 1) + tier.substring(1).toLowerCase();
        ItemStack item = new ItemStack(mat);
        ItemMeta meta = item.getItemMeta();
        if (meta != null) {
            meta.setDisplayName(ChatColor.AQUA + "" + ChatColor.BOLD + "\u2726 OmniTool [" + pretty + "] \u2726");
            meta.setLore(List.of(
                ChatColor.GRAY + "Auto-adapts to blocks & mobs",
                ChatColor.GOLD + "Pickaxe | Axe | Shovel | Hoe | Sword",
                ChatColor.GREEN + "Keeps durability & enchantments"
            ));
            meta.getPersistentDataContainer().set(tierKey, PersistentDataType.STRING, tier);
            item.setItemMeta(meta);
        }
        p.getInventory().addItem(item);
        p.sendMessage(ChatColor.GREEN + "[pMultitool] Given " + pretty + " OmniTool!");
        return true;
    }
}
