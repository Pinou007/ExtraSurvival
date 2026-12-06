package dev.pinou.pmobheads;

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.EntityType;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.SkullMeta;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.EnumMap;
import java.util.Map;
import java.util.concurrent.ThreadLocalRandom;

public class pMobHeads extends JavaPlugin implements Listener {
    private boolean enabledFeature;
    private final Map<EntityType, Material> vanillaHeads = new EnumMap<>(EntityType.class);
    private final Map<EntityType, String> mhfHeads = new EnumMap<>(EntityType.class);

    @Override
    public void onEnable() {
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        vanillaHeads.put(EntityType.ZOMBIE, Material.ZOMBIE_HEAD);
        vanillaHeads.put(EntityType.SKELETON, Material.SKELETON_SKULL);
        vanillaHeads.put(EntityType.WITHER_SKELETON, Material.WITHER_SKELETON_SKULL);
        vanillaHeads.put(EntityType.CREEPER, Material.CREEPER_HEAD);
        vanillaHeads.put(EntityType.PIGLIN, Material.PIGLIN_HEAD);
        vanillaHeads.put(EntityType.ENDER_DRAGON, Material.DRAGON_HEAD);

        mhfHeads.put(EntityType.BLAZE, "MHF_Blaze");
        mhfHeads.put(EntityType.CAVE_SPIDER, "MHF_CaveSpider");
        mhfHeads.put(EntityType.CHICKEN, "MHF_Chicken");
        mhfHeads.put(EntityType.COW, "MHF_Cow");
        mhfHeads.put(EntityType.ENDERMAN, "MHF_Enderman");
        mhfHeads.put(EntityType.GHAST, "MHF_Ghast");
        mhfHeads.put(EntityType.IRON_GOLEM, "MHF_Golem");
        mhfHeads.put(EntityType.MAGMA_CUBE, "MHF_LavaSlime");
        mhfHeads.put(EntityType.MOOSHROOM, "MHF_MushroomCow");
        mhfHeads.put(EntityType.OCELOT, "MHF_Ocelot");
        mhfHeads.put(EntityType.PIG, "MHF_Pig");
        mhfHeads.put(EntityType.SHEEP, "MHF_Sheep");
        mhfHeads.put(EntityType.SLIME, "MHF_Slime");
        mhfHeads.put(EntityType.SPIDER, "MHF_Spider");
        mhfHeads.put(EntityType.SQUID, "MHF_Squid");
        mhfHeads.put(EntityType.VILLAGER, "MHF_Villager");
        mhfHeads.put(EntityType.ZOMBIFIED_PIGLIN, "MHF_PigZombie");
        mhfHeads.put(EntityType.GUARDIAN, "MHF_Guardian");
        mhfHeads.put(EntityType.WITCH, "MHF_Witch");
        mhfHeads.put(EntityType.WITHER, "MHF_Wither");

        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMobHeads] Loaded!");
    }

    @EventHandler
    public void onMobDeath(EntityDeathEvent e) {
        if (!enabledFeature) return;
        LivingEntity ent = e.getEntity();
        Player killer = ent.getKiller();
        if (killer == null) return;

        EntityType type = ent.getType();
        double base = getConfig().getDouble("base-chance", 0.10);
        double bonus = getConfig().getDouble("looting-bonus", 0.03);
        if (type == EntityType.ENDER_DRAGON || type == EntityType.WITHER) base = 1.0;

        int looting = killer.getInventory().getItemInMainHand().getEnchantmentLevel(Enchantment.LOOTING);
        if (ThreadLocalRandom.current().nextDouble() > base + looting * bonus) return;

        if (vanillaHeads.containsKey(type)) {
            e.getDrops().add(new ItemStack(vanillaHeads.get(type)));
        } else if (mhfHeads.containsKey(type)) {
            ItemStack head = new ItemStack(Material.PLAYER_HEAD);
            SkullMeta meta = (SkullMeta) head.getItemMeta();
            if (meta != null) {
                meta.setOwner(mhfHeads.get(type));
                head.setItemMeta(meta);
            }
            e.getDrops().add(head);
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (a.length > 0 && a[0].equalsIgnoreCase("reload")) {
            reloadConfig();
            enabledFeature = getConfig().getBoolean("enabled", true);
            s.sendMessage(ChatColor.GREEN + "[pMobHeads] Reloaded.");
            return true;
        }
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMobHeads] Enabled: " + enabledFeature);
        return true;
    }
}
