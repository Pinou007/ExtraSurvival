package dev.pinou.pmineablespawner;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.block.CreatureSpawner;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.EntityType;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.BlockBreakEvent;
import org.bukkit.event.block.BlockPlaceEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.BlockStateMeta;
import org.bukkit.plugin.java.JavaPlugin;

public class pMineableSpawner extends JavaPlugin implements Listener {
    private boolean requireSilk;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        requireSilk = getConfig().getBoolean("require-silk-touch", false);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMineableSpawner] Loaded! require-silk-touch=" + requireSilk);
    }

    @EventHandler(ignoreCancelled = true)
    public void onBreak(BlockBreakEvent e) {
        if (e.getBlock().getType() != Material.SPAWNER) return;
        ItemStack hand = e.getPlayer().getInventory().getItemInMainHand();
        if (!hand.getType().name().endsWith("_PICKAXE")) return;
        if (requireSilk && hand.getEnchantmentLevel(Enchantment.SILK_TOUCH) <= 0) return;

        CreatureSpawner cs = (CreatureSpawner) e.getBlock().getState();
        EntityType mob = cs.getSpawnedType();
        e.setExpToDrop(0);

        ItemStack drop = new ItemStack(Material.SPAWNER);
        if (drop.getItemMeta() instanceof BlockStateMeta bsm && bsm.getBlockState() instanceof CreatureSpawner itemCs) {
            itemCs.setSpawnedType(mob);
            bsm.setBlockState(itemCs);
            drop.setItemMeta(bsm);
        }
        e.getBlock().getWorld().dropItemNaturally(e.getBlock().getLocation(), drop);
    }

    @EventHandler(ignoreCancelled = true)
    public void onPlace(BlockPlaceEvent e) {
        if (e.getBlockPlaced().getType() != Material.SPAWNER) return;
        if (e.getItemInHand().getItemMeta() instanceof BlockStateMeta bsm && bsm.getBlockState() instanceof CreatureSpawner itemCs) {
            if (e.getBlockPlaced().getState() instanceof CreatureSpawner placed) {
                placed.setSpawnedType(itemCs.getSpawnedType());
                placed.update();
            }
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (a.length > 0 && a[0].equalsIgnoreCase("silk")) requireSilk = true;
        else if (a.length > 0 && a[0].equalsIgnoreCase("any")) requireSilk = false;
        else requireSilk = !requireSilk;
        getConfig().set("require-silk-touch", requireSilk);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMineableSpawner] Mode: " + (requireSilk ? "SILK TOUCH REQUIRED" : "ANY PICKAXE"));
        return true;
    }
}
