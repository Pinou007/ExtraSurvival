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
                ? ChatColor.RED + "\u2764".repeat(Math.max(0, curH)) + ChatColor.DARK_GRAY + "\u2661".repeat(Math.max(0, maxH - curH))
                : ChatColor.RED + "\u2764".repeat(Math.max(0, (int) Math.round((hp / maxHp) * 10.0))) + ChatColor.WHITE + " (" + curH + "/" + maxH + "\u2764)";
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
                    m.setDisplayName(ChatColor.AQUA + "" + ChatColor.BOLD + "\u2726 OmniTool [" + pretty + "] \u2726");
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
