import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPIGOT_API = ROOT / "_lib" / "spigot-api-shaded.jar"
DATAPACKS_ROOT = ROOT.parent / "Datapacks"


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.lstrip("\n").rstrip() + "\n", encoding="utf-8")


# Shared helper class bundled in plugins for 1.16 - 26.2+ API compatibility
COMPAT_HELPER = """
package dev.pinou.compat;

import org.bukkit.*;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeInstance;
import org.bukkit.entity.Player;

import java.lang.reflect.Method;

public final class Compat {
    private Compat() {}

    public static Attribute resolveAttribute(String modernName, String legacyName) {
        try {
            Attribute a = Registry.ATTRIBUTE.get(NamespacedKey.minecraft(modernName));
            if (a != null) return a;
        } catch (Throwable ignored) {}
        try {
            return Attribute.valueOf(legacyName);
        } catch (Throwable ignored) {}
        return null;
    }

    public static void setAttributeBase(Player p, String modernName, String legacyName, double val) {
        Attribute attr = resolveAttribute(modernName, legacyName);
        if (attr == null) return;
        AttributeInstance inst = p.getAttribute(attr);
        if (inst != null) inst.setBaseValue(val);
    }

    @SuppressWarnings({"unchecked", "rawtypes"})
    public static void setBoolGameRule(World w, boolean val, String... names) {
        for (String name : names) {
            try {
                GameRule gr = GameRule.getByName(name);
                if (gr != null && gr.getType() == Boolean.class) {
                    w.setGameRule(gr, val);
                    return;
                }
            } catch (Throwable ignored) {}
        }
    }

    public static void setMaxStackSizeSafe(org.bukkit.inventory.meta.ItemMeta meta, int size) {
        if (meta == null) return;
        try {
            Method m = meta.getClass().getMethod("setMaxStackSize", Integer.class);
            m.invoke(meta, Math.max(1, Math.min(99, size)));
        } catch (Throwable ignored) {}
    }
}
"""


def java_p_no_phantoms(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.EntityType;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.entity.CreatureSpawnEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        applyRules();
        getLogger().info("[pNoPhantoms] Loaded! Phantoms disabled=" + enabledFeature);
    }}

    private void applyRules() {{
        for (World w : Bukkit.getWorlds()) {{
            Compat.setBoolGameRule(w, !enabledFeature, "spawn_phantoms", "doInsomnia");
        }}
    }}

    @EventHandler
    public void onPhantomSpawn(CreatureSpawnEvent e) {{
        if (enabledFeature && e.getEntityType() == EntityType.PHANTOM) {{
            e.setCancelled(true);
        }}
    }}

    @EventHandler
    public void onPhantomEggClick(PlayerInteractEvent e) {{
        if (!enabledFeature) return;
        if ((e.getAction() == Action.RIGHT_CLICK_BLOCK || e.getAction() == Action.RIGHT_CLICK_AIR)
                && e.getItem() != null && e.getItem().getType() == Material.PHANTOM_SPAWN_EGG) {{
            e.setCancelled(true);
            e.getPlayer().sendMessage(ChatColor.RED + "[pNoPhantoms] Phantoms are currently disabled!");
        }}
    }}

    @Override
    public boolean onCommand(CommandSender sender, Command cmd, String label, String[] args) {{
        if (args.length > 0 && args[0].equalsIgnoreCase("enable")) {{
            enabledFeature = false;
            getConfig().set("enabled", false);
            saveConfig();
            applyRules();
            sender.sendMessage(ChatColor.YELLOW + "[pNoPhantoms] Phantoms re-enabled.");
            return true;
        }}
        if (args.length > 0 && args[0].equalsIgnoreCase("disable")) {{
            enabledFeature = true;
            getConfig().set("enabled", true);
            saveConfig();
            applyRules();
            sender.sendMessage(ChatColor.GREEN + "[pNoPhantoms] Phantoms disabled.");
            return true;
        }}
        sender.sendMessage(ChatColor.AQUA + "[pNoPhantoms] Status: " + (enabledFeature ? "DISABLED" : "ENABLED") + " | Use /pnophantoms <enable|disable>");
        return true;
    }}
}}
"""


def java_p_anti_mob_grief(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.EntityType;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.entity.CreatureSpawnEvent;
import org.bukkit.event.entity.EntityChangeBlockEvent;
import org.bukkit.event.entity.EntityExplodeEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;
    private boolean disablePhantoms;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        disablePhantoms = getConfig().getBoolean("disable-phantoms", false);
        Bukkit.getPluginManager().registerEvents(this, this);
        applyRules();
        getLogger().info("[pAntiMobGrief] Loaded! disable-phantoms=" + disablePhantoms);
    }}

    private void applyRules() {{
        for (World w : Bukkit.getWorlds()) {{
            Compat.setBoolGameRule(w, !disablePhantoms, "spawn_phantoms", "doInsomnia");
        }}
    }}

    @EventHandler
    public void onEntityExplode(EntityExplodeEvent e) {{
        if (enabledFeature && !(e.getEntity() instanceof Player)) e.blockList().clear();
    }}

    @EventHandler
    public void onEntityChangeBlock(EntityChangeBlockEvent e) {{
        if (enabledFeature && !(e.getEntity() instanceof Player)) e.setCancelled(true);
    }}

    @EventHandler
    public void onPhantomSpawn(CreatureSpawnEvent e) {{
        if (disablePhantoms && e.getEntityType() == EntityType.PHANTOM) e.setCancelled(true);
    }}

    @EventHandler
    public void onPhantomEggClick(PlayerInteractEvent e) {{
        if (!disablePhantoms) return;
        if ((e.getAction() == Action.RIGHT_CLICK_AIR || e.getAction() == Action.RIGHT_CLICK_BLOCK)
                && e.getItem() != null && e.getItem().getType() == Material.PHANTOM_SPAWN_EGG) {{
            e.setCancelled(true);
            e.getPlayer().sendMessage(ChatColor.RED + "[pAntiMobGrief] Phantoms are currently disabled!");
        }}
    }}

    @Override
    public boolean onCommand(CommandSender sender, Command cmd, String label, String[] args) {{
        if (args.length > 0 && args[0].equalsIgnoreCase("phantoms")) {{
            disablePhantoms = !disablePhantoms;
            getConfig().set("disable-phantoms", disablePhantoms);
            saveConfig();
            applyRules();
            sender.sendMessage(ChatColor.AQUA + "[pAntiMobGrief] Disable Phantoms: " + disablePhantoms);
            return true;
        }}
        if (args.length > 0 && args[0].equalsIgnoreCase("disable")) enabledFeature = false;
        else if (args.length > 0 && args[0].equalsIgnoreCase("enable")) enabledFeature = true;
        else if (args.length > 0 && args[0].equalsIgnoreCase("settings")) {{
            sender.sendMessage(ChatColor.GOLD + "=== pAntiMobGrief Settings ===");
            sender.sendMessage(ChatColor.GRAY + "- Mob Grief Protection: " + enabledFeature);
            sender.sendMessage(ChatColor.GRAY + "- Disable Phantoms: " + disablePhantoms + " (/pantimobgrief phantoms)");
            return true;
        }} else enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        sender.sendMessage(ChatColor.AQUA + "[pAntiMobGrief] Mob Grief Protection: " + enabledFeature + " | Disable Phantoms: " + disablePhantoms);
        return true;
    }}
}}
"""


def java_p_mob_heads(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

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

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;
    private final Map<EntityType, Material> vanillaHeads = new EnumMap<>(EntityType.class);
    private final Map<EntityType, String> mhfHeads = new EnumMap<>(EntityType.class);

    @Override
    public void onEnable() {{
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
    }}

    @EventHandler
    public void onMobDeath(EntityDeathEvent e) {{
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

        if (vanillaHeads.containsKey(type)) {{
            e.getDrops().add(new ItemStack(vanillaHeads.get(type)));
        }} else if (mhfHeads.containsKey(type)) {{
            ItemStack head = new ItemStack(Material.PLAYER_HEAD);
            SkullMeta meta = (SkullMeta) head.getItemMeta();
            if (meta != null) {{
                meta.setOwner(mhfHeads.get(type));
                head.setItemMeta(meta);
            }}
            e.getDrops().add(head);
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (a.length > 0 && a[0].equalsIgnoreCase("reload")) {{
            reloadConfig();
            enabledFeature = getConfig().getBoolean("enabled", true);
            s.sendMessage(ChatColor.GREEN + "[pMobHeads] Reloaded.");
            return true;
        }}
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMobHeads] Enabled: " + enabledFeature);
        return true;
    }}
}}
"""


def java_p_mob_egg_drops(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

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

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMobEggDrops] Loaded!");
    }}

    @EventHandler
    public void onMobDeath(EntityDeathEvent e) {{
        if (!enabledFeature || e.getEntity().getKiller() == null) return;
        Material egg = Material.matchMaterial(e.getEntityType().name() + "_SPAWN_EGG");
        if (egg == null) return;

        Player killer = e.getEntity().getKiller();
        double base = (e.getEntity() instanceof Animals)
                ? getConfig().getDouble("passive-chance", 0.12)
                : (e.getEntity() instanceof Boss ? getConfig().getDouble("rare-chance", 0.03) : getConfig().getDouble("hostile-chance", 0.06));
        double bonus = getConfig().getDouble("looting-bonus", 0.02);
        int looting = killer.getInventory().getItemInMainHand().getEnchantmentLevel(Enchantment.LOOTING);

        if (ThreadLocalRandom.current().nextDouble() <= base + looting * bonus) {{
            e.getDrops().add(new ItemStack(egg));
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (a.length > 0 && a[0].equalsIgnoreCase("reload")) {{
            reloadConfig();
            enabledFeature = getConfig().getBoolean("enabled", true);
            s.sendMessage(ChatColor.GREEN + "[pMobEggDrops] Reloaded.");
            return true;
        }}
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMobEggDrops] Enabled: " + enabledFeature);
        return true;
    }}
}}
"""


def java_p_old_pvp(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        for (Player p : Bukkit.getOnlinePlayers()) apply(p);
        getLogger().info("[pOldPvP] Loaded!");
    }}

    private void apply(Player p) {{
        Compat.setAttributeBase(p, "attack_speed", "GENERIC_ATTACK_SPEED", enabledFeature ? 1024.0 : 4.0);
    }}

    @EventHandler
    public void onJoin(PlayerJoinEvent e) {{
        apply(e.getPlayer());
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        for (Player p : Bukkit.getOnlinePlayers()) apply(p);
        s.sendMessage(ChatColor.AQUA + "[pOldPvP] 1.8 Spam-Click PvP: " + (enabledFeature ? "ENABLED" : "DISABLED"));
        return true;
    }}
}}
"""


def java_p_world_height(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class {cls} extends JavaPlugin implements Listener {{
    private double reach;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        reach = getConfig().getDouble("block-reach", 10.0);
        Bukkit.getPluginManager().registerEvents(this, this);
        for (Player p : Bukkit.getOnlinePlayers()) apply(p);
        getLogger().info("[pWorldHeight] Loaded! Reach=" + reach + " (Pair with ExtraWorldHeight datapack for Y=-2032..2031)");
    }}

    private void apply(Player p) {{
        Compat.setAttributeBase(p, "block_interaction_range", "PLAYER_BLOCK_INTERACTION_RANGE", reach);
    }}

    @EventHandler
    public void onJoin(PlayerJoinEvent e) {{
        apply(e.getPlayer());
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (a.length > 0) {{
            try {{
                reach = Double.parseDouble(a[0]);
                getConfig().set("block-reach", reach);
                saveConfig();
                for (Player p : Bukkit.getOnlinePlayers()) apply(p);
                s.sendMessage(ChatColor.GREEN + "[pWorldHeight] Block reach set to " + reach);
                return true;
            }} catch (NumberFormatException ignored) {{}}
        }}
        s.sendMessage(ChatColor.AQUA + "[pWorldHeight] Current reach: " + reach + " | Usage: /pworldheight <blocks>");
        return true;
    }}
}}
"""


def java_p_stack_unlocker(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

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

public class {cls} extends JavaPlugin implements Listener {{
    private int maxStack;
    private final Set<Material> targets = EnumSet.of(
        Material.ENDER_PEARL, Material.SNOWBALL, Material.EGG,
        Material.POTION, Material.SPLASH_POTION, Material.LINGERING_POTION,
        Material.TOTEM_OF_UNDYING, Material.ENCHANTED_BOOK, Material.SADDLE,
        Material.BUCKET, Material.WATER_BUCKET, Material.LAVA_BUCKET,
        Material.HONEY_BOTTLE, Material.CAKE, Material.ARMOR_STAND, Material.MINECART
    );

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        maxStack = Math.max(1, Math.min(99, getConfig().getInt("max-stack-size", 64)));
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pStackUnlocker] Loaded! Max stack size: " + maxStack);
    }}

    private void patch(ItemStack item) {{
        if (item == null || !targets.contains(item.getType())) return;
        ItemMeta meta = item.getItemMeta();
        Compat.setMaxStackSizeSafe(meta, maxStack);
        item.setItemMeta(meta);
    }}

    @EventHandler
    public void onPickup(EntityPickupItemEvent e) {{
        if (e.getEntity() instanceof Player) {{
            patch(e.getItem().getItemStack());
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (a.length > 0) {{
            try {{
                maxStack = Math.max(1, Math.min(99, Integer.parseInt(a[0])));
                getConfig().set("max-stack-size", maxStack);
                saveConfig();
                for (Player p : Bukkit.getOnlinePlayers()) {{
                    for (ItemStack it : p.getInventory().getContents()) patch(it);
                }}
                s.sendMessage(ChatColor.GREEN + "[pStackUnlocker] Max stack size set to " + maxStack);
                return true;
            }} catch (NumberFormatException ignored) {{}}
        }}
        s.sendMessage(ChatColor.AQUA + "[pStackUnlocker] Current max stack: " + maxStack + " | Usage: /pstackunlocker <1-99>");
        return true;
    }}
}}
"""


def java_p_mob_health_bar(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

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

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;
    private final Map<UUID, Long> expireAt = new ConcurrentHashMap<>();

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        Bukkit.getScheduler().runTaskTimer(this, () -> {{
            long now = System.currentTimeMillis();
            expireAt.entrySet().removeIf(entry -> {{
                if (now < entry.getValue()) return false;
                var ent = Bukkit.getEntity(entry.getKey());
                if (ent instanceof LivingEntity le) {{
                    le.setCustomName(null);
                    le.setCustomNameVisible(false);
                }}
                return true;
            }});
        }}, 20L, 20L);
        getLogger().info("[pMobHealthBar] Loaded!");
    }}

    @EventHandler
    public void onHit(EntityDamageByEntityEvent e) {{
        if (!enabledFeature || !(e.getEntity() instanceof LivingEntity le) || le instanceof Player) return;
        if (le.getCustomName() != null && !expireAt.containsKey(le.getUniqueId())) return;

        Bukkit.getScheduler().runTaskLater(this, () -> {{
            if (le.isDead()) return;
            Attribute maxAttr = Compat.resolveAttribute("max_health", "GENERIC_MAX_HEALTH");
            AttributeInstance inst = maxAttr != null ? le.getAttribute(maxAttr) : null;
            double maxHp = inst != null ? inst.getValue() : 20.0;
            double hp = Math.max(0.0, le.getHealth());
            int curHearts = (int) Math.ceil(hp / 2.0);
            int maxHearts = (int) Math.ceil(maxHp / 2.0);
            String label;
            if (maxHearts <= 10) {{
                label = ChatColor.RED + "\\u2764".repeat(Math.max(0, curHearts)) + ChatColor.DARK_GRAY + "\\u2661".repeat(Math.max(0, maxHearts - curHearts));
            }} else {{
                int scaled = (int) Math.round((hp / maxHp) * 10.0);
                label = ChatColor.RED + "\\u2764".repeat(Math.max(0, scaled)) + ChatColor.DARK_GRAY + "\\u2661".repeat(Math.max(0, 10 - scaled))
                        + ChatColor.WHITE + " (" + curHearts + "/" + maxHearts + "\\u2764)";
            }}
            le.setCustomName(label);
            le.setCustomNameVisible(true);
            expireAt.put(le.getUniqueId(), System.currentTimeMillis() + getConfig().getLong("hide-after-ms", 5000L));
        }}, 1L);
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMobHealthBar] Enabled: " + enabledFeature);
        return true;
    }}
}}
"""


def java_p_multitool(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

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

public class {cls} extends JavaPlugin implements Listener {{
    private NamespacedKey tierKey;

    @Override
    public void onEnable() {{
        tierKey = new NamespacedKey(this, "multitool_tier");
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMultitool] Loaded!");
    }}

    private void swapTool(Player p, ItemStack hand, String tier, String kind) {{
        Material target = Material.matchMaterial(tier.toUpperCase() + "_" + kind);
        if (target != null && hand.getType() != target) {{
            ItemStack swapped = hand.clone();
            swapped.setType(target);
            p.getInventory().setItemInMainHand(swapped);
        }}
    }}

    private String getTier(ItemStack hand) {{
        if (hand == null || hand.getType() == Material.AIR || !hand.hasItemMeta()) return null;
        return hand.getItemMeta().getPersistentDataContainer().get(tierKey, PersistentDataType.STRING);
    }}

    private String kindForBlock(Block b) {{
        Material m = b.getType();
        if (Tag.MINEABLE_AXE.isTagged(m)) return "AXE";
        if (Tag.MINEABLE_SHOVEL.isTagged(m)) return "SHOVEL";
        if (Tag.MINEABLE_HOE.isTagged(m)) return "HOE";
        if (Tag.MINEABLE_PICKAXE.isTagged(m)) return "PICKAXE";
        return "PICKAXE"; // Fallback if block has no mineable tag
    }}

    @EventHandler
    public void onMineClick(PlayerInteractEvent e) {{
        if (e.getAction() != Action.LEFT_CLICK_BLOCK || e.getClickedBlock() == null) return;
        ItemStack hand = e.getPlayer().getInventory().getItemInMainHand();
        String tier = getTier(hand);
        if (tier != null) swapTool(e.getPlayer(), hand, tier, kindForBlock(e.getClickedBlock()));
    }}

    @EventHandler
    public void onSwing(PlayerAnimationEvent e) {{
        Player p = e.getPlayer();
        ItemStack hand = p.getInventory().getItemInMainHand();
        String tier = getTier(hand);
        if (tier == null) return;
        var res = p.getWorld().rayTraceEntities(p.getEyeLocation(), p.getEyeLocation().getDirection(), 5.0, ent -> ent != p && ent instanceof LivingEntity);
        if (res != null && res.getHitEntity() instanceof LivingEntity) {{
            swapTool(p, hand, tier, "SWORD");
            return;
        }}
        Block target = p.getTargetBlockExact(5);
        if (target != null && !target.getType().isAir()) {{
            swapTool(p, hand, tier, kindForBlock(target));
        }}
    }}

    @EventHandler
    public void onHitEntity(EntityDamageByEntityEvent e) {{
        if (e.getDamager() instanceof Player p) {{
            ItemStack hand = p.getInventory().getItemInMainHand();
            String tier = getTier(hand);
            if (tier != null) swapTool(p, hand, tier, "SWORD");
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (!(s instanceof Player p)) return true;
        String tier = (a.length > 0 ? a[0].toUpperCase() : "DIAMOND");
        Material mat = Material.matchMaterial(tier + "_PICKAXE");
        if (mat == null) {{
            p.sendMessage(ChatColor.RED + "Usage: /pmultitool <stone|iron|diamond|netherite>");
            return true;
        }}
        String pretty = tier.substring(0, 1) + tier.substring(1).toLowerCase();
        ItemStack item = new ItemStack(mat);
        ItemMeta meta = item.getItemMeta();
        if (meta != null) {{
            meta.setDisplayName(ChatColor.AQUA + "" + ChatColor.BOLD + "\\u2726 OmniTool [" + pretty + "] \\u2726");
            meta.setLore(List.of(
                ChatColor.GRAY + "Auto-adapts to blocks & mobs",
                ChatColor.GOLD + "Pickaxe | Axe | Shovel | Hoe | Sword",
                ChatColor.GREEN + "Keeps durability & enchantments"
            ));
            meta.getPersistentDataContainer().set(tierKey, PersistentDataType.STRING, tier);
            item.setItemMeta(meta);
        }}
        p.getInventory().addItem(item);
        p.sendMessage(ChatColor.GREEN + "[pMultitool] Given " + pretty + " OmniTool!");
        return true;
    }}
}}
"""


def java_p_ender_pocket(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.inventory.ItemFlag;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.plugin.java.JavaPlugin;

import java.lang.reflect.Method;
import java.util.List;

public class {cls} extends JavaPlugin implements Listener {{
    private NamespacedKey pocketKey;

    @Override
    public void onEnable() {{
        pocketKey = new NamespacedKey(this, "ender_pocket");
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pEnderPocket] Loaded!");
    }}

    @EventHandler
    public void onUse(PlayerInteractEvent e) {{
        if (e.getAction() != Action.RIGHT_CLICK_AIR && e.getAction() != Action.RIGHT_CLICK_BLOCK) return;
        ItemStack hand = e.getItem();
        if (hand == null || !hand.hasItemMeta()) return;
        if (hand.getItemMeta().getPersistentDataContainer().has(pocketKey, PersistentDataType.BYTE)) {{
            e.setCancelled(true);
            e.getPlayer().openInventory(e.getPlayer().getEnderChest());
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (!(s instanceof Player p)) return true;
        // Use PAPER (non-placeable!) styled as Ender Chest via item_model when on 1.21.2+
        ItemStack item = new ItemStack(Material.PAPER);
        ItemMeta meta = item.getItemMeta();
        if (meta != null) {{
            meta.setDisplayName(ChatColor.LIGHT_PURPLE + "" + ChatColor.BOLD + "Ender Pocket");
            meta.setLore(List.of(
                ChatColor.GRAY + "Right-click anywhere (Overworld, Nether, End)",
                ChatColor.GREEN + "Cannot be placed as a block"
            ));
            meta.addEnchant(Enchantment.UNBREAKING, 1, true);
            meta.addItemFlags(ItemFlag.HIDE_ENCHANTS);
            try {{
                Method m = meta.getClass().getMethod("setItemModel", NamespacedKey.class);
                m.invoke(meta, NamespacedKey.minecraft("ender_chest"));
            }} catch (Throwable ignored) {{}}
            meta.getPersistentDataContainer().set(pocketKey, PersistentDataType.BYTE, (byte) 1);
            item.setItemMeta(meta);
        }}
        p.getInventory().addItem(item);
        p.sendMessage(ChatColor.LIGHT_PURPLE + "[pEnderPocket] Right-click anywhere to open your Ender Chest!");
        return true;
    }}
}}
"""


def java_p_player_head_drop(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.SkullMeta;
import org.bukkit.plugin.java.JavaPlugin;

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pPlayerHeadDrop] Loaded!");
    }}

    @EventHandler
    public void onPlayerDeath(PlayerDeathEvent e) {{
        if (!enabledFeature) return;
        Player victim = e.getEntity();
        if (getConfig().getBoolean("require-player-kill", true) && victim.getKiller() == null) return;
        ItemStack skull = new ItemStack(Material.PLAYER_HEAD);
        SkullMeta meta = (SkullMeta) skull.getItemMeta();
        if (meta != null) {{
            meta.setOwningPlayer(victim);
            skull.setItemMeta(meta);
        }}
        e.getDrops().add(skull);
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pPlayerHeadDrop] Enabled: " + enabledFeature);
        return true;
    }}
}}
"""


def java_p_death_ban(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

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

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;
    private File bansFile;
    private YamlConfiguration bans;
    private final Map<UUID, Location> deathLocks = new ConcurrentHashMap<>();

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        bansFile = new File(getDataFolder(), "bans.yml");
        bans = YamlConfiguration.loadConfiguration(bansFile);
        Bukkit.getPluginManager().registerEvents(this, this);

        Bukkit.getScheduler().runTaskTimer(this, () -> {{
            if (!enabledFeature) return;
            long now = System.currentTimeMillis();
            for (Player p : Bukkit.getOnlinePlayers()) {{
                long until = bans.getLong(p.getUniqueId().toString(), 0L);
                if (until <= 0) continue;
                long rem = until - now;
                if (rem <= 0) {{
                    bans.set(p.getUniqueId().toString(), null);
                    saveBans();
                    deathLocks.remove(p.getUniqueId());
                    p.setGameMode(GameMode.SURVIVAL);
                    p.sendTitle("", "", 0, 1, 0);
                    p.sendMessage(ChatColor.GREEN + "[pDeathBan] Your death lockout has expired. Welcome back!");
                }} else {{
                    if (p.getGameMode() != GameMode.SPECTATOR) p.setGameMode(GameMode.SPECTATOR);
                    Location lock = deathLocks.get(p.getUniqueId());
                    if (lock != null && (!p.getWorld().equals(lock.getWorld()) || p.getLocation().distanceSquared(lock) > 0.25)) {{
                        p.teleport(lock);
                    }}
                    long secs = (rem / 1000L);
                    long m = secs / 60L;
                    long s = secs % 60L;
                    p.sendTitle(ChatColor.RED + "" + ChatColor.BOLD + "YOU DIED",
                                ChatColor.GRAY + "Respawn in " + ChatColor.GOLD + String.format("%02d:%02d", m, s),
                                0, 25, 5);
                }}
            }}
        }}, 20L, 20L);
        getLogger().info("[pDeathBan] Loaded! Duration=" + getConfig().getLong("ban-minutes", 30) + " min (real-time)");
    }}

    private void saveBans() {{
        try {{ bans.save(bansFile); }} catch (IOException ignored) {{}}
    }}

    @EventHandler
    public void onDeath(PlayerDeathEvent e) {{
        if (!enabledFeature) return;
        Player p = e.getEntity();
        long mins = getConfig().getLong("ban-minutes", 30L);
        long until = System.currentTimeMillis() + mins * 60_000L;
        bans.set(p.getUniqueId().toString(), until);
        saveBans();
        Location loc = p.getLocation().getBlock().getLocation().add(0.5, 0.0, 0.5);
        deathLocks.put(p.getUniqueId(), loc);
        if (getConfig().getString("mode", "spectator").equalsIgnoreCase("kick")) {{
            Bukkit.getScheduler().runTaskLater(this, () -> {{
                if (p.isOnline()) p.kickPlayer(ChatColor.RED + "You died! Death ban active for " + mins + " minutes.");
            }}, 2L);
        }}
    }}

    @EventHandler
    public void onRespawn(PlayerRespawnEvent e) {{
        if (!enabledFeature) return;
        Location lock = deathLocks.get(e.getPlayer().getUniqueId());
        if (lock != null) {{
            e.setRespawnLocation(lock);
            Bukkit.getScheduler().runTaskLater(this, () -> e.getPlayer().setGameMode(GameMode.SPECTATOR), 1L);
        }}
    }}

    @EventHandler
    public void onMove(PlayerMoveEvent e) {{
        if (!enabledFeature) return;
        Location lock = deathLocks.get(e.getPlayer().getUniqueId());
        if (lock != null && e.getTo() != null && (!e.getTo().getWorld().equals(lock.getWorld()) || e.getTo().distanceSquared(lock) > 0.25)) {{
            e.setTo(lock);
        }}
    }}

    @EventHandler
    public void onPreLogin(AsyncPlayerPreLoginEvent e) {{
        if (!enabledFeature || !getConfig().getString("mode", "spectator").equalsIgnoreCase("kick")) return;
        String key = e.getUniqueId().toString();
        long until = bans.getLong(key, 0L);
        long rem = until - System.currentTimeMillis();
        if (rem > 0) {{
            long mins = (rem / 60_000L) + 1;
            e.disallow(AsyncPlayerPreLoginEvent.Result.KICK_BANNED, ChatColor.RED + "Death ban active! Time remaining: ~" + mins + " min.");
        }} else if (until > 0) {{
            bans.set(key, null);
            saveBans();
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (a.length >= 2 && a[0].equalsIgnoreCase("unban")) {{
            @SuppressWarnings("deprecation")
            var off = Bukkit.getOfflinePlayer(a[1]);
            bans.set(off.getUniqueId().toString(), null);
            deathLocks.remove(off.getUniqueId());
            saveBans();
            if (off.isOnline() && off.getPlayer() != null) off.getPlayer().setGameMode(GameMode.SURVIVAL);
            s.sendMessage(ChatColor.GREEN + "[pDeathBan] Unbanned " + a[1]);
            return true;
        }}
        if (a.length >= 2 && a[0].equalsIgnoreCase("minutes")) {{
            getConfig().set("ban-minutes", Long.parseLong(a[1]));
            saveConfig();
            s.sendMessage(ChatColor.GREEN + "[pDeathBan] Ban minutes set to " + a[1]);
            return true;
        }}
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pDeathBan] Enabled: " + enabledFeature);
        return true;
    }}
}}
"""


def java_p_mineable_spawner(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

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

public class {cls} extends JavaPlugin implements Listener {{
    private boolean requireSilk;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        requireSilk = getConfig().getBoolean("require-silk-touch", false);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pMineableSpawner] Loaded! require-silk-touch=" + requireSilk);
    }}

    @EventHandler(ignoreCancelled = true)
    public void onBreak(BlockBreakEvent e) {{
        if (e.getBlock().getType() != Material.SPAWNER) return;
        ItemStack hand = e.getPlayer().getInventory().getItemInMainHand();
        if (!hand.getType().name().endsWith("_PICKAXE")) return;
        if (requireSilk && hand.getEnchantmentLevel(Enchantment.SILK_TOUCH) <= 0) return;

        CreatureSpawner cs = (CreatureSpawner) e.getBlock().getState();
        EntityType mob = cs.getSpawnedType();
        e.setExpToDrop(0);

        ItemStack drop = new ItemStack(Material.SPAWNER);
        if (drop.getItemMeta() instanceof BlockStateMeta bsm && bsm.getBlockState() instanceof CreatureSpawner itemCs) {{
            itemCs.setSpawnedType(mob);
            bsm.setBlockState(itemCs);
            drop.setItemMeta(bsm);
        }}
        e.getBlock().getWorld().dropItemNaturally(e.getBlock().getLocation(), drop);
    }}

    @EventHandler(ignoreCancelled = true)
    public void onPlace(BlockPlaceEvent e) {{
        if (e.getBlockPlaced().getType() != Material.SPAWNER) return;
        if (e.getItemInHand().getItemMeta() instanceof BlockStateMeta bsm && bsm.getBlockState() instanceof CreatureSpawner itemCs) {{
            if (e.getBlockPlaced().getState() instanceof CreatureSpawner placed) {{
                placed.setSpawnedType(itemCs.getSpawnedType());
                placed.update();
            }}
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (a.length > 0 && a[0].equalsIgnoreCase("silk")) requireSilk = true;
        else if (a.length > 0 && a[0].equalsIgnoreCase("any")) requireSilk = false;
        else requireSilk = !requireSilk;
        getConfig().set("require-silk-touch", requireSilk);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pMineableSpawner] Mode: " + (requireSilk ? "SILK TOUCH REQUIRED" : "ANY PICKAXE"));
        return true;
    }}
}}
"""


def java_p_sleep_anytime(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Tag;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.player.PlayerBedEnterEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        getLogger().info("[pSleepAnytime] Loaded!");
    }}

    @EventHandler
    public void onBedClick(PlayerInteractEvent e) {{
        if (!enabledFeature || e.getAction() != Action.RIGHT_CLICK_BLOCK || e.getClickedBlock() == null) return;
        if (!Tag.BEDS.isTagged(e.getClickedBlock().getType())) return;
        if (e.getPlayer().isSneaking()) return;
        e.setCancelled(true);
        e.getPlayer().sleep(e.getClickedBlock().getLocation(), true);
        World w = e.getClickedBlock().getWorld();
        Bukkit.getScheduler().runTaskLater(this, () -> {{
            if (e.getPlayer().isSleeping()) {{
                w.setFullTime(w.getFullTime() + 24000L);
                w.setStorm(false);
                w.setThundering(false);
                e.getPlayer().wakeup(false);
                e.getPlayer().sendMessage(ChatColor.AQUA + "[pSleepAnytime] Slept! 1 full day passed (+24000 ticks).");
            }}
        }}, 25L);
    }}

    @EventHandler
    public void onBedEnter(PlayerBedEnterEvent e) {{
        if (enabledFeature) e.setUseBed(org.bukkit.event.Event.Result.ALLOW);
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        s.sendMessage(ChatColor.AQUA + "[pSleepAnytime] Enabled: " + enabledFeature);
        return true;
    }}
}}
"""


def java_p_no_locate_bar(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import dev.pinou.compat.Compat;
import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.World;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.world.WorldLoadEvent;
import org.bukkit.plugin.java.JavaPlugin;

public class {cls} extends JavaPlugin implements Listener {{
    private boolean enabledFeature;

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        enabledFeature = getConfig().getBoolean("enabled", true);
        Bukkit.getPluginManager().registerEvents(this, this);
        applyAll();
        getLogger().info("[pNoLocateBar] Loaded!");
    }}

    private void applyAll() {{
        for (World w : Bukkit.getWorlds()) {{
            Compat.setBoolGameRule(w, !enabledFeature, "locator_bar", "locatorBar");
        }}
    }}

    @EventHandler
    public void onWorldLoad(WorldLoadEvent e) {{
        Compat.setBoolGameRule(e.getWorld(), !enabledFeature, "locator_bar", "locatorBar");
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        enabledFeature = !enabledFeature;
        getConfig().set("enabled", enabledFeature);
        saveConfig();
        applyAll();
        s.sendMessage(ChatColor.AQUA + "[pNoLocateBar] Locator Bar disabled: " + enabledFeature);
        return true;
    }}
}}
"""


def java_p_craft_recipes(pkg: str, cls: str) -> str:
    return f"""
package {pkg};

import org.bukkit.Bukkit;
import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.ShapedRecipe;
import org.bukkit.plugin.java.JavaPlugin;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

public class {cls} extends JavaPlugin implements Listener {{
    private final List<NamespacedKey> keys = new ArrayList<>();

    @Override
    public void onEnable() {{
        saveDefaultConfig();
        Bukkit.getPluginManager().registerEvents(this, this);
        registerAll();
        for (Player p : Bukkit.getOnlinePlayers()) p.discoverRecipes(keys);
        getLogger().info("[pCraftRecipes] Loaded custom endgame recipes!");
    }}

    @EventHandler
    public void onJoin(PlayerJoinEvent e) {{
        e.getPlayer().discoverRecipes(keys);
    }}

    private void add(String id, Material out, String r1, String r2, String r3, Object... ing) {{
        if (!getConfig().getBoolean("recipes." + id, true)) return;
        NamespacedKey key = new NamespacedKey(this, id);
        Bukkit.removeRecipe(key);
        ShapedRecipe sr = new ShapedRecipe(key, new ItemStack(out));
        sr.shape(r1, r2, r3);
        for (int i = 0; i < ing.length; i += 2) {{
            sr.setIngredient((Character) ing[i], (Material) ing[i + 1]);
        }}
        Bukkit.addRecipe(sr);
        keys.add(key);
    }}

    private void registerAll() {{
        keys.clear();
        add("elytra", Material.ELYTRA, "PSP", "ENE", "MLM",
            'P', Material.PHANTOM_MEMBRANE, 'S', Material.SHULKER_SHELL, 'E', Material.END_ROD,
            'N', Material.NETHER_STAR, 'M', Material.DIAMOND_BLOCK, 'L', Material.LEATHER);
        add("trident", Material.TRIDENT, "PPP", "DHD", " P ",
            'P', Material.PRISMARINE_SHARD, 'D', Material.DIAMOND_SWORD, 'H', Material.HEART_OF_THE_SEA);
        add("totem_of_undying", Material.TOTEM_OF_UNDYING, "GEG", "ENE", " G ",
            'G', Material.GOLD_BLOCK, 'E', Material.EMERALD_BLOCK, 'N', Material.NETHER_STAR);
        add("enchanted_golden_apple", Material.ENCHANTED_GOLDEN_APPLE, "GGG", "GAG", "GGG",
            'G', Material.GOLD_BLOCK, 'A', Material.APPLE);
        add("saddle", Material.SADDLE, "LLL", "I I", "S S",
            'L', Material.LEATHER, 'I', Material.IRON_INGOT, 'S', Material.STRING);
        add("name_tag", Material.NAME_TAG, "  I", " S ", "P  ",
            'I', Material.IRON_INGOT, 'S', Material.STRING, 'P', Material.PAPER);
        add("bell", Material.BELL, "SSS", "GGG", "G G",
            'S', Material.STICK, 'G', Material.GOLD_INGOT);
        add("budding_amethyst", Material.BUDDING_AMETHYST, "DAD", "ANA", "DAD",
            'D', Material.DIAMOND, 'A', Material.AMETHYST_BLOCK, 'N', Material.AMETHYST_SHARD);
        add("spawner", Material.SPAWNER, "ICI", "CNC", "ICI",
            'I', Material.IRON_BARS, 'C', Material.CRYING_OBSIDIAN, 'N', Material.NETHER_STAR);
        add("cobweb", Material.COBWEB, "S S", " L ", "S S",
            'S', Material.STRING, 'L', Material.SLIME_BALL);
        add("reinforced_deepslate", Material.REINFORCED_DEEPSLATE, "DND", "NSN", "DND",
            'D', Material.DEEPSLATE, 'N', Material.NETHERITE_SCRAP, 'S', Material.SCULK_CATALYST);

        Map<String, Material> discs = Map.ofEntries(
            Map.entry("13", Material.GLOWSTONE), Map.entry("cat", Material.EMERALD),
            Map.entry("blocks", Material.REDSTONE_BLOCK), Map.entry("chirp", Material.BLAZE_POWDER),
            Map.entry("far", Material.ENDER_PEARL), Map.entry("mall", Material.SLIME_BLOCK),
            Map.entry("mellohi", Material.GHAST_TEAR), Map.entry("stal", Material.OBSIDIAN),
            Map.entry("strad", Material.QUARTZ_BLOCK), Map.entry("ward", Material.SPIDER_EYE),
            Map.entry("11", Material.CHARCOAL), Map.entry("wait", Material.LAPIS_BLOCK)
        );
        for (var e : discs.entrySet()) {{
            Material m = Material.matchMaterial("MUSIC_DISC_" + e.getKey().toUpperCase());
            if (m != null) {{
                add("music_disc_" + e.getKey(), m, "DGD", "NCN", "DGD",
                    'D', Material.DIAMOND, 'G', Material.GOLD_INGOT, 'N', Material.NOTE_BLOCK, 'C', e.getValue());
            }}
        }}
    }}

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {{
        if (a.length > 0 && a[0].equalsIgnoreCase("list")) {{
            s.sendMessage(ChatColor.GOLD + "=== pCraftRecipes (Unlocked in Crafting Book) ===");
            s.sendMessage(ChatColor.AQUA + "- Elytra, Trident, Totem of Undying, Enchanted Golden Apple");
            s.sendMessage(ChatColor.AQUA + "- Spawner, Budding Amethyst, Reinforced Deepslate, Saddle, Name Tag, Bell, Cobweb, 12 Music Discs");
            return true;
        }}
        reloadConfig();
        registerAll();
        for (Player p : Bukkit.getOnlinePlayers()) p.discoverRecipes(keys);
        s.sendMessage(ChatColor.GREEN + "[pCraftRecipes] Recipes reloaded & unlocked!");
        return true;
    }}
}}
"""


PLUGINS = [
    ("pNoPhantoms", "ExtraNoPhantoms", "pnophantoms", java_p_no_phantoms, "enabled: true\n"),
    ("pAntiMobGrief", "ExtraAntiMobGrief", "pantimobgrief", java_p_anti_mob_grief, "enabled: true\ndisable-phantoms: false\n"),
    ("pMobHeads", "ExtraMobHeads", "pmobheads", java_p_mob_heads, "enabled: true\nbase-chance: 0.10\nlooting-bonus: 0.03\n"),
    ("pMobEggDrops", "ExtraMobEggDrops", "pmobeggdrops", java_p_mob_egg_drops, "enabled: true\npassive-chance: 0.12\nhostile-chance: 0.06\nrare-chance: 0.03\nlooting-bonus: 0.02\n"),
    ("pOldPvP", "ExtraOldPvP", "poldpvp", java_p_old_pvp, "enabled: true\n"),
    ("pWorldHeight", "ExtraWorldHeight", "pworldheight", java_p_world_height, "block-reach: 10.0\n"),
    ("pStackUnlocker", "ExtraStackUnlocker", "pstackunlocker", java_p_stack_unlocker, "max-stack-size: 64\n"),
    ("pMobHealthBar", "ExtraMobHealthBar", "pmobhealthbar", java_p_mob_health_bar, "enabled: true\nhide-after-ms: 5000\n"),
    ("pMultitool", "ExtraMultitool", "pmultitool", java_p_multitool, "enabled: true\n"),
    ("pEnderPocket", "ExtraEnderPocket", "penderpocket", java_p_ender_pocket, "enabled: true\n"),
    ("pPlayerHeadDrop", "ExtraPlayerHeadDrop", "pplayerheaddrop", java_p_player_head_drop, "enabled: true\nrequire-player-kill: true\n"),
    ("pDeathBan", "ExtraDeathBan", "pdeathban", java_p_death_ban, "enabled: true\nmode: spectator\nban-minutes: 30\n"),
    ("pMineableSpawner", "ExtraMineableSpawner", "pmineablespawner", java_p_mineable_spawner, "require-silk-touch: false\n"),
    ("pSleepAnytime", "ExtraSleepAnytime", "psleepanytime", java_p_sleep_anytime, "enabled: true\n"),
    ("pNoLocateBar", "ExtraNoLocateBar", "pnolocatebar", java_p_no_locate_bar, "enabled: true\n"),
    ("pCraftRecipes", "ExtraCraftRecipes", "pcraftrecipes", java_p_craft_recipes, "recipes:\n  elytra: true\n  trident: true\n  totem_of_undying: true\n  enchanted_golden_apple: true\n  saddle: true\n  name_tag: true\n  bell: true\n  budding_amethyst: true\n  spawner: true\n  cobweb: true\n  reinforced_deepslate: true\n"),
]


def compile_and_package(name: str, dp_name: str, cmd_name: str, code_fn, default_cfg: str):
    p_dir = ROOT / name
    src_dir = p_dir / "src"
    cls_dir = p_dir / "_classes"
    builds = p_dir / "builds"
    for d in (src_dir, cls_dir, builds):
        if d.exists():
            shutil.rmtree(d)

    pkg = f"dev.pinou.{name.lower()}"
    cls = name
    write_text(src_dir / "dev" / "pinou" / "compat" / "Compat.java", COMPAT_HELPER)
    write_text(src_dir / "dev" / "pinou" / name.lower() / f"{cls}.java", code_fn(pkg, cls))

    # Copy icon from Datapacks/<dp_name>/icon.png
    icon_src = DATAPACKS_ROOT / dp_name / "icon.png"
    if icon_src.exists():
        p_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(icon_src, p_dir / "icon.png")

    cls_dir.mkdir(parents=True, exist_ok=True)
    java_files = [str(f) for f in src_dir.rglob("*.java")]
    res = subprocess.run(
        ["javac", "--release", "17", "-cp", str(SPIGOT_API), "-d", str(cls_dir), *java_files],
        capture_output=True, text=True,
    )
    if res.returncode != 0:
        print(f"COMPILE ERROR in {name}:\n{res.stderr}")
        sys.exit(1)

    write_text(cls_dir / "plugin.yml", f"""
name: {name}
version: 1.0.0
main: {pkg}.{cls}
api-version: '1.16'
author: Pinou007
commands:
  {cmd_name}:
    description: Configure or toggle {name}
    permission: {cmd_name}.admin
""")
    write_text(cls_dir / "config.yml", default_cfg)

    builds.mkdir(parents=True, exist_ok=True)
    jar_out = builds / f"{name}.jar"
    with zipfile.ZipFile(jar_out, "w", zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(cls_dir.rglob("*")):
            if fp.is_file():
                zf.write(fp, fp.relative_to(cls_dir))
    shutil.rmtree(cls_dir)
    print(f"Compiled {jar_out.name}")


def compile_hypersurvival_plugin():
    """Compile unified pHyperSurvival.jar delegating cleanly or bundling all listeners."""
    name = "pHyperSurvival"
    p_dir = ROOT / name
    src_dir = p_dir / "src"
    cls_dir = p_dir / "_classes"
    builds = p_dir / "builds"
    for d in (src_dir, cls_dir, builds):
        if d.exists():
            shutil.rmtree(d)

    icon_src = DATAPACKS_ROOT / "ExtraHyperSurvival" / "icon.png"
    if icon_src.exists():
        p_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(icon_src, p_dir / "icon.png")

    write_text(src_dir / "dev" / "pinou" / "compat" / "Compat.java", COMPAT_HELPER)
    # Build unified main class bundling all listeners & recipes
    main_code = """
package dev.pinou.phypersurvival;

import dev.pinou.compat.Compat;
import org.bukkit.*;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeInstance;
import org.bukkit.block.Block;
import org.bukkit.block.CreatureSpawner;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.configuration.file.YamlConfiguration;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.*;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.block.BlockBreakEvent;
import org.bukkit.event.block.BlockPlaceEvent;
import org.bukkit.event.entity.*;
import org.bukkit.event.player.*;
import org.bukkit.event.world.WorldLoadEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.ShapedRecipe;
import org.bukkit.inventory.meta.BlockStateMeta;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.inventory.meta.SkullMeta;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.plugin.java.JavaPlugin;

import java.io.File;
import java.io.IOException;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ThreadLocalRandom;

public class pHyperSurvival extends JavaPlugin implements Listener {
    private NamespacedKey tierKey, pocketKey;
    private final Map<UUID, Long> hpExpire = new ConcurrentHashMap<>();
    private File bansFile;
    private YamlConfiguration bans;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        tierKey = new NamespacedKey(this, "multitool_tier");
        pocketKey = new NamespacedKey(this, "ender_pocket");
        bansFile = new File(getDataFolder(), "bans.yml");
        bans = YamlConfiguration.loadConfiguration(bansFile);

        Bukkit.getPluginManager().registerEvents(this, this);
        applyWorlds();
        for (Player p : Bukkit.getOnlinePlayers()) applyPlayer(p);
        registerRecipes();

        Bukkit.getScheduler().runTaskTimer(this, () -> {
            long now = System.currentTimeMillis();
            hpExpire.entrySet().removeIf(entry -> {
                if (now < entry.getValue()) return false;
                var ent = Bukkit.getEntity(entry.getKey());
                if (ent instanceof LivingEntity le) {
                    le.setCustomName(null);
                    le.setCustomNameVisible(false);
                }
                return true;
            });
        }, 20L, 20L);
        getLogger().info("[pHyperSurvival] Loaded all HyperSurvival modules!");
    }

    private void applyWorlds() {
        for (World w : Bukkit.getWorlds()) {
            if (getConfig().getBoolean("modules.no-phantoms", true))
                Compat.setBoolGameRule(w, false, "spawn_phantoms", "doInsomnia");
            if (getConfig().getBoolean("modules.no-locate-bar", true))
                Compat.setBoolGameRule(w, false, "locator_bar", "locatorBar");
        }
    }

    private void applyPlayer(Player p) {
        if (getConfig().getBoolean("modules.old-pvp", true))
            Compat.setAttributeBase(p, "attack_speed", "GENERIC_ATTACK_SPEED", 1024.0);
        if (getConfig().getBoolean("modules.world-height-reach", true))
            Compat.setAttributeBase(p, "block_interaction_range", "PLAYER_BLOCK_INTERACTION_RANGE", getConfig().getDouble("block-reach", 10.0));
    }

    @EventHandler public void onWorldLoad(WorldLoadEvent e) { applyWorlds(); }
    @EventHandler public void onJoin(PlayerJoinEvent e) { applyPlayer(e.getPlayer()); }

    @EventHandler
    public void onPhantomSpawn(CreatureSpawnEvent e) {
        if (getConfig().getBoolean("modules.no-phantoms", true) && e.getEntityType() == EntityType.PHANTOM) e.setCancelled(true);
    }

    @EventHandler public void onExplode(EntityExplodeEvent e) {
        if (getConfig().getBoolean("modules.anti-mob-grief", true) && !(e.getEntity() instanceof Player)) e.blockList().clear();
    }

    @EventHandler public void onChangeBlock(EntityChangeBlockEvent e) {
        if (getConfig().getBoolean("modules.anti-mob-grief", true) && !(e.getEntity() instanceof Player)) e.setCancelled(true);
    }

    @EventHandler
    public void onEntityDeath(EntityDeathEvent e) {
        LivingEntity ent = e.getEntity();
        Player killer = ent.getKiller();
        if (killer == null) return;
        int looting = killer.getInventory().getItemInMainHand().getEnchantmentLevel(Enchantment.LOOTING);

        if (getConfig().getBoolean("modules.mob-heads", true)) {
            Material headMat = switch (ent.getType()) {
                case ZOMBIE -> Material.ZOMBIE_HEAD;
                case SKELETON -> Material.SKELETON_SKULL;
                case WITHER_SKELETON -> Material.WITHER_SKELETON_SKULL;
                case CREEPER -> Material.CREEPER_HEAD;
                case PIGLIN -> Material.PIGLIN_HEAD;
                case ENDER_DRAGON -> Material.DRAGON_HEAD;
                default -> null;
            };
            double hc = (ent.getType() == EntityType.ENDER_DRAGON) ? 1.0 : 0.10 + looting * 0.03;
            if (headMat != null && ThreadLocalRandom.current().nextDouble() <= hc) e.getDrops().add(new ItemStack(headMat));
        }
        if (getConfig().getBoolean("modules.mob-egg-drops", true)) {
            Material egg = Material.matchMaterial(ent.getType().name() + "_SPAWN_EGG");
            if (egg != null) {
                double ec = (ent instanceof Animals ? 0.12 : (ent instanceof Boss ? 0.03 : 0.06)) + looting * 0.02;
                if (ThreadLocalRandom.current().nextDouble() <= ec) e.getDrops().add(new ItemStack(egg));
            }
        }
    }

    @EventHandler
    public void onPlayerDeath(PlayerDeathEvent e) {
        Player victim = e.getEntity();
        if (getConfig().getBoolean("modules.player-head-drop", true) && victim.getKiller() != null) {
            ItemStack skull = new ItemStack(Material.PLAYER_HEAD);
            if (skull.getItemMeta() instanceof SkullMeta sm) { sm.setOwningPlayer(victim); skull.setItemMeta(sm); }
            e.getDrops().add(skull);
        }
        if (getConfig().getBoolean("modules.death-ban", true)) {
            long mins = getConfig().getLong("death-ban-minutes", 30L);
            bans.set(victim.getUniqueId().toString(), System.currentTimeMillis() + mins * 60_000L);
            try { bans.save(bansFile); } catch (IOException ignored) {}
            Bukkit.getScheduler().runTaskLater(this, () -> { if (victim.isOnline()) victim.kickPlayer(ChatColor.RED + "Death ban: " + mins + " min."); }, 2L);
        }
    }

    @EventHandler
    public void onPreLogin(AsyncPlayerPreLoginEvent e) {
        if (!getConfig().getBoolean("modules.death-ban", true)) return;
        long until = bans.getLong(e.getUniqueId().toString(), 0L);
        long rem = until - System.currentTimeMillis();
        if (rem > 0) e.disallow(AsyncPlayerPreLoginEvent.Result.KICK_BANNED, ChatColor.RED + "Death ban active! ~" + ((rem / 60_000L) + 1) + " min remaining.");
    }

    @EventHandler
    public void onHit(EntityDamageByEntityEvent e) {
        if (e.getDamager() instanceof Player p && getConfig().getBoolean("modules.multitool", true)) {
            ItemStack hand = p.getInventory().getItemInMainHand();
            if (hand.hasItemMeta()) {
                String tier = hand.getItemMeta().getPersistentDataContainer().get(tierKey, PersistentDataType.STRING);
                if (tier != null) {
                    Material swMat = Material.matchMaterial(tier.toUpperCase() + "_SWORD");
                    if (swMat != null && hand.getType() != swMat) { ItemStack sw = hand.clone(); sw.setType(swMat); p.getInventory().setItemInMainHand(sw); }
                }
            }
        }
        if (!getConfig().getBoolean("modules.mob-health-bar", true) || !(e.getEntity() instanceof LivingEntity le) || le instanceof Player) return;
        if (le.getCustomName() != null && !hpExpire.containsKey(le.getUniqueId())) return;
        Bukkit.getScheduler().runTaskLater(this, () -> {
            if (le.isDead()) return;
            Attribute a = Compat.resolveAttribute("max_health", "GENERIC_MAX_HEALTH");
            double maxHp = (a != null && le.getAttribute(a) != null) ? le.getAttribute(a).getValue() : 20.0;
            double hp = Math.max(0.0, le.getHealth());
            int curH = (int) Math.ceil(hp / 2.0);
            int maxH = (int) Math.ceil(maxHp / 2.0);
            String label = (maxH <= 10)
                ? ChatColor.RED + "\\u2764".repeat(Math.max(0, curH)) + ChatColor.DARK_GRAY + "\\u2661".repeat(Math.max(0, maxH - curH))
                : ChatColor.RED + "\\u2764".repeat(Math.max(0, (int) Math.round((hp / maxHp) * 10.0))) + ChatColor.WHITE + " (" + curH + "/" + maxH + "\\u2764)";
            le.setCustomName(label);
            le.setCustomNameVisible(true);
            hpExpire.put(le.getUniqueId(), System.currentTimeMillis() + 5000L);
        }, 1L);
    }

    @EventHandler
    public void onInteract(PlayerInteractEvent e) {
        Player p = e.getPlayer();
        if ((e.getAction() == Action.RIGHT_CLICK_AIR || e.getAction() == Action.RIGHT_CLICK_BLOCK) && e.getItem() != null) {
            if (getConfig().getBoolean("modules.no-phantoms", true) && e.getItem().getType() == Material.PHANTOM_SPAWN_EGG) {
                e.setCancelled(true);
                p.sendMessage(ChatColor.RED + "[pHyperSurvival] Phantoms are currently disabled!");
                return;
            }
            if (getConfig().getBoolean("modules.ender-pocket", true) && e.getItem().hasItemMeta() && e.getItem().getItemMeta().getPersistentDataContainer().has(pocketKey, PersistentDataType.BYTE)) {
                e.setCancelled(true);
                p.openInventory(p.getEnderChest());
                return;
            }
        }
        if (e.getAction() == Action.RIGHT_CLICK_BLOCK && e.getClickedBlock() != null && Tag.BEDS.isTagged(e.getClickedBlock().getType()) && getConfig().getBoolean("modules.sleep-anytime", true) && !p.isSneaking()) {
            e.setCancelled(true);
            p.sleep(e.getClickedBlock().getLocation(), true);
            World w = e.getClickedBlock().getWorld();
            Bukkit.getScheduler().runTaskLater(this, () -> { if (p.isSleeping()) { w.setFullTime(w.getFullTime() + 24000L); w.setStorm(false); p.wakeup(false); } }, 25L);
        }
        if (e.getAction() == Action.LEFT_CLICK_BLOCK && e.getClickedBlock() != null && getConfig().getBoolean("modules.multitool", true)) {
            ItemStack hand = p.getInventory().getItemInMainHand();
            if (hand.hasItemMeta()) {
                String tier = hand.getItemMeta().getPersistentDataContainer().get(tierKey, PersistentDataType.STRING);
                if (tier != null) {
                    Material bt = e.getClickedBlock().getType();
                    String kind = Tag.MINEABLE_AXE.isTagged(bt) ? "AXE" : (Tag.MINEABLE_SHOVEL.isTagged(bt) ? "SHOVEL" : (Tag.MINEABLE_HOE.isTagged(bt) ? "HOE" : "PICKAXE"));
                    Material target = Material.matchMaterial(tier.toUpperCase() + "_" + kind);
                    if (target != null && hand.getType() != target) { ItemStack sw = hand.clone(); sw.setType(target); p.getInventory().setItemInMainHand(sw); }
                }
            }
        }
    }

    @EventHandler(ignoreCancelled = true)
    public void onBreak(BlockBreakEvent e) {
        if (!getConfig().getBoolean("modules.mineable-spawner", true) || e.getBlock().getType() != Material.SPAWNER) return;
        ItemStack hand = e.getPlayer().getInventory().getItemInMainHand();
        if (!hand.getType().name().endsWith("_PICKAXE")) return;
        if (getConfig().getBoolean("spawner-require-silk", false) && hand.getEnchantmentLevel(Enchantment.SILK_TOUCH) <= 0) return;
        EntityType mob = ((CreatureSpawner) e.getBlock().getState()).getSpawnedType();
        e.setExpToDrop(0);
        ItemStack drop = new ItemStack(Material.SPAWNER);
        if (drop.getItemMeta() instanceof BlockStateMeta bsm && bsm.getBlockState() instanceof CreatureSpawner cs) { cs.setSpawnedType(mob); bsm.setBlockState(cs); drop.setItemMeta(bsm); }
        e.getBlock().getWorld().dropItemNaturally(e.getBlock().getLocation(), drop);
    }

    @EventHandler(ignoreCancelled = true)
    public void onPlace(BlockPlaceEvent e) {
        if (e.getBlockPlaced().getType() != Material.SPAWNER) return;
        if (e.getItemInHand().getItemMeta() instanceof BlockStateMeta bsm && bsm.getBlockState() instanceof CreatureSpawner cs && e.getBlockPlaced().getState() instanceof CreatureSpawner pcs) {
            pcs.setSpawnedType(cs.getSpawnedType()); pcs.update();
        }
    }

    @EventHandler
    public void onPickup(EntityPickupItemEvent e) {
        if (!(e.getEntity() instanceof Player) || !getConfig().getBoolean("modules.stack-unlocker", true)) return;
        ItemStack it = e.getItem().getItemStack();
        if (it.getType().getMaxStackSize() < 64 && it.getType().getMaxDurability() == 0) {
            ItemMeta m = it.getItemMeta();
            Compat.setMaxStackSizeSafe(m, getConfig().getInt("max-stack-size", 64));
            it.setItemMeta(m);
        }
    }

    private void registerRecipes() {
        if (!getConfig().getBoolean("modules.craft-recipes", true)) return;
        NamespacedKey ek = new NamespacedKey(this, "elytra");
        Bukkit.removeRecipe(ek);
        ShapedRecipe sr = new ShapedRecipe(ek, new ItemStack(Material.ELYTRA));
        sr.shape("PSP", "ENE", "MLM");
        sr.setIngredient('P', Material.PHANTOM_MEMBRANE); sr.setIngredient('S', Material.SHULKER_SHELL);
        sr.setIngredient('E', Material.END_ROD); sr.setIngredient('N', Material.NETHER_STAR);
        sr.setIngredient('M', Material.DIAMOND_BLOCK); sr.setIngredient('L', Material.LEATHER);
        Bukkit.addRecipe(sr);
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (s instanceof Player p && a.length > 0 && a[0].equalsIgnoreCase("enderpocket")) {
            ItemStack item = new ItemStack(Material.PAPER);
            ItemMeta m = item.getItemMeta();
            if (m != null) {
                m.setDisplayName(ChatColor.LIGHT_PURPLE + "" + ChatColor.BOLD + "Ender Pocket");
                m.setLore(List.of(ChatColor.GRAY + "Right-click anywhere", ChatColor.GREEN + "Cannot be placed as a block"));
                try { m.getClass().getMethod("setItemModel", NamespacedKey.class).invoke(m, NamespacedKey.minecraft("ender_chest")); } catch (Throwable ignored) {}
                m.getPersistentDataContainer().set(pocketKey, PersistentDataType.BYTE, (byte) 1);
                item.setItemMeta(m);
            }
            p.getInventory().addItem(item);
            return true;
        }
        if (s instanceof Player p && a.length > 0 && a[0].equalsIgnoreCase("multitool")) {
            String tier = a.length > 1 ? a[1].toUpperCase() : "DIAMOND";
            Material mat = Material.matchMaterial(tier + "_PICKAXE");
            if (mat != null) {
                String pretty = tier.substring(0, 1) + tier.substring(1).toLowerCase();
                ItemStack item = new ItemStack(mat);
                ItemMeta m = item.getItemMeta();
                if (m != null) {
                    m.setDisplayName(ChatColor.AQUA + "" + ChatColor.BOLD + "\\u2726 OmniTool [" + pretty + "] \\u2726");
                    m.setLore(List.of(ChatColor.GRAY + "Auto-adapts to blocks & mobs", ChatColor.GOLD + "Pickaxe | Axe | Shovel | Hoe | Sword"));
                    m.getPersistentDataContainer().set(tierKey, PersistentDataType.STRING, tier);
                    item.setItemMeta(m);
                }
                p.getInventory().addItem(item);
            }
            return true;
        }
        reloadConfig(); applyWorlds();
        s.sendMessage(ChatColor.AQUA + "[pHyperSurvival] Reloaded! Commands: /phypersurvival <enderpocket|multitool [tier]|reload>");
        return true;
    }
}
"""
    write_text(src_dir / "dev" / "pinou" / "phypersurvival" / "pHyperSurvival.java", main_code)
    cls_dir.mkdir(parents=True, exist_ok=True)
    java_files = [str(f) for f in src_dir.rglob("*.java")]
    res = subprocess.run(["javac", "--release", "17", "-cp", str(SPIGOT_API), "-d", str(cls_dir), *java_files], capture_output=True, text=True)
    if res.returncode != 0:
        print(f"COMPILE ERROR in pHyperSurvival:\n{res.stderr}")
        sys.exit(1)

    write_text(cls_dir / "plugin.yml", """
name: pHyperSurvival
version: 1.0.0
main: dev.pinou.phypersurvival.pHyperSurvival
api-version: '1.16'
author: Pinou007
commands:
  phypersurvival:
    description: Configure or use pHyperSurvival
    permission: phypersurvival.admin
""")
    write_text(cls_dir / "config.yml", """
modules:
  no-phantoms: true
  anti-mob-grief: true
  mob-heads: true
  mob-egg-drops: true
  old-pvp: true
  world-height-reach: true
  stack-unlocker: true
  mob-health-bar: true
  multitool: true
  ender-pocket: true
  player-head-drop: true
  death-ban: true
  mineable-spawner: true
  sleep-anytime: true
  no-locate-bar: true
  craft-recipes: true
block-reach: 10.0
max-stack-size: 64
death-ban-minutes: 30
spawner-require-silk: false
""")
    builds.mkdir(parents=True, exist_ok=True)
    jar_out = builds / "pHyperSurvival.jar"
    with zipfile.ZipFile(jar_out, "w", zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(cls_dir.rglob("*")):
            if fp.is_file():
                zf.write(fp, fp.relative_to(cls_dir))
    shutil.rmtree(cls_dir)
    print("Compiled pHyperSurvival.jar")


def main():
    # Remove old unprefixed plugin folders if any
    for name, dp_name, cmd_name, code_fn, default_cfg in PLUGINS:
        compile_and_package(name, dp_name, cmd_name, code_fn, default_cfg)
    compile_hypersurvival_plugin()


if __name__ == "__main__":
    main()
