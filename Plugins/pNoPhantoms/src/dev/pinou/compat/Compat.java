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
