package com.immortalstorage.immortalstorage.client;

import com.immortalstorage.immortalstorage.dimension.ImmortalStorageDimensions;
import com.immortalstorage.immortalstorage.player.ImmortalStoragePlayerData;
import com.immortalstorage.immortalstorage.player.PersistentPlayerIdentity;
import net.minecraft.client.Minecraft;
import net.minecraft.core.particles.ParticleTypes;
import net.neoforged.neoforge.client.event.ClientTickEvent;

import java.util.UUID;

/** Local, bounded effects. Neither the realm's terrain nor the server tick rate drives the animation. */
public final class ClientRealmBoundary {
    private static UUID viewer;
    private static int previousStage;
    private static boolean trial;
    private static int age;
    private static int pulse;
    private static double originX, originY, originZ;

    private ClientRealmBoundary() {}

    public static void tick(ClientTickEvent.Post event) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.level == null) {
            reset(null);
            return;
        }
        if (mc.isPaused()) return;
        UUID id = PersistentPlayerIdentity.id(mc.player);
        if (!id.equals(viewer)) reset(id);
        ImmortalStoragePlayerData data = ImmortalStoragePlayerData.get(mc.player);
        int stage = data.getStage();
        if (trial && !data.isTribulationActive() && previousStage >= 6 && stage == previousStage + 1) {
            pulse = 60;
            originX = mc.player.getX();
            originY = mc.player.getY();
            originZ = mc.player.getZ();
        }
        previousStage = stage;
        trial = data.isTribulationActive();
        if (pulse > 0) {
            if (mc.player.distanceToSqr(originX, originY, originZ) > 1024.0) pulse = 0;
            else expansion(mc, stage, 60 - pulse--);
        }
        if (stage < 6 || !ImmortalStorageDimensions.isPersonalRealmFor(mc.level.dimension(), id)) return;
        double min = -16.0 * Math.max(1, data.getRealmRadiusChunks());
        double max = 16.0 - min;
        // Personal levels have a private border. Vanilla synchronizes the primary
        // dimension's border on travel, so mirror the owner's synced radius here.
        var border = mc.level.getWorldBorder();
        double size = stage < 9 ? max - min : 59_999_968.0;
        if (border.getCenterX() != 8 || border.getCenterZ() != 8) border.setCenter(8, 8);
        if (border.getSize() != size) border.setSize(size);
        if (border.getWarningBlocks() != 3) border.setWarningBlocks(3);
        if (stage >= 9 || ++age % 5 != 0) return;
        for (int axis = 0; axis < 2; axis++) {
            boolean alongX = axis == 0;
            double normal = alongX ? mc.player.getZ() : mc.player.getX();
            double tangent = alongX ? mc.player.getX() : mc.player.getZ();
            if (normal - min < 18) wall(mc, alongX, min + 0.12, tangent, min, max);
            if (max - normal < 18) wall(mc, alongX, max - 0.12, tangent, min, max);
        }
    }

    private static void reset(UUID id) {
        viewer = id;
        previousStage = pulse = age = 0;
        trial = false;
    }

    private static void wall(Minecraft mc, boolean alongX, double plane, double center, double min, double max) {
        double y = Math.floor(mc.player.getY());
        for (int step = -10; step <= 10; step++) {
            double t = Math.floor(center) + step;
            if (t < min || t > max) continue;
            double x = alongX ? t : plane;
            double z = alongX ? plane : t;
            mc.level.addParticle(ParticleTypes.END_ROD, x, y + 0.18, z, 0, 0.006, 0);
            if (step % 2 == 0) {
                double offset = ((age / 4 + step + 12) % 8) * 0.36;
                mc.level.addParticle(ParticleTypes.GLOW, x, y + 0.6 + offset, z, 0, 0.04, 0);
            }
            if ((int)t % 4 == 0) {
                for (int height = 1; height <= 4; height++) {
                    mc.level.addParticle(ParticleTypes.ELECTRIC_SPARK, x, y + height, z, 0, 0.02, 0);
                }
            }
        }
    }

    private static void expansion(Minecraft mc, int stage, int tick) {
        // Three successive waves mark the four sides of the newly opened square.
        int frame = tick % 20;
        double f = (frame + 1) / 20.0;
        double radius = (1.0 - Math.pow(1.0 - f, 2)) * (5 + 4 * (tick / 20));
        if (tick % 2 != 0) return;
        for (int i = 0; i < 5; i++) {
            double edge = radius * (2.0 * (i + 0.5 * ((tick / 2) % 2)) / 5 - 1);
            for (int sign = -1; sign <= 1; sign += 2) {
                double h = originY + 0.25 + f * (stage >= 9 ? 3.0 : 1.3);
                mc.level.addParticle(ParticleTypes.ELECTRIC_SPARK, originX + sign * radius, h, originZ + edge, 0, 0.018, 0);
                mc.level.addParticle(ParticleTypes.GLOW, originX + edge, h, originZ + sign * radius, 0, 0.035, 0);
            }
        }
    }
}
