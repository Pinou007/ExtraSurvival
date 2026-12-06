package dev.pinou.pcraftrecipes;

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

public class pCraftRecipes extends JavaPlugin implements Listener {
    private final List<NamespacedKey> keys = new ArrayList<>();

    @Override
    public void onEnable() {
        saveDefaultConfig();
        Bukkit.getPluginManager().registerEvents(this, this);
        registerAll();
        for (Player p : Bukkit.getOnlinePlayers()) p.discoverRecipes(keys);
        getLogger().info("[pCraftRecipes] Loaded custom endgame recipes!");
    }

    @EventHandler
    public void onJoin(PlayerJoinEvent e) {
        e.getPlayer().discoverRecipes(keys);
    }

    private void add(String id, Material out, String r1, String r2, String r3, Object... ing) {
        if (!getConfig().getBoolean("recipes." + id, true)) return;
        NamespacedKey key = new NamespacedKey(this, id);
        Bukkit.removeRecipe(key);
        ShapedRecipe sr = new ShapedRecipe(key, new ItemStack(out));
        sr.shape(r1, r2, r3);
        for (int i = 0; i < ing.length; i += 2) {
            sr.setIngredient((Character) ing[i], (Material) ing[i + 1]);
        }
        Bukkit.addRecipe(sr);
        keys.add(key);
    }

    private void registerAll() {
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
        for (var e : discs.entrySet()) {
            Material m = Material.matchMaterial("MUSIC_DISC_" + e.getKey().toUpperCase());
            if (m != null) {
                add("music_disc_" + e.getKey(), m, "DGD", "NCN", "DGD",
                    'D', Material.DIAMOND, 'G', Material.GOLD_INGOT, 'N', Material.NOTE_BLOCK, 'C', e.getValue());
            }
        }
    }

    @Override
    public boolean onCommand(CommandSender s, Command c, String l, String[] a) {
        if (a.length > 0 && a[0].equalsIgnoreCase("list")) {
            s.sendMessage(ChatColor.GOLD + "=== pCraftRecipes (Unlocked in Crafting Book) ===");
            s.sendMessage(ChatColor.AQUA + "- Elytra, Trident, Totem of Undying, Enchanted Golden Apple");
            s.sendMessage(ChatColor.AQUA + "- Spawner, Budding Amethyst, Reinforced Deepslate, Saddle, Name Tag, Bell, Cobweb, 12 Music Discs");
            return true;
        }
        reloadConfig();
        registerAll();
        for (Player p : Bukkit.getOnlinePlayers()) p.discoverRecipes(keys);
        s.sendMessage(ChatColor.GREEN + "[pCraftRecipes] Recipes reloaded & unlocked!");
        return true;
    }
}
