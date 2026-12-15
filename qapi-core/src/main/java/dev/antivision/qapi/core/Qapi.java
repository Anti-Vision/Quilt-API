package dev.antivision.qapi.core;

/**
 * Stable project identity for Quilt API.
 *
 * <p>The initial distribution uses Quilt mod metadata to load upstream
 * Fabric API as a nested mod. This class intentionally has no direct
 * Minecraft or loader implementation dependencies.</p>
 */
public final class Qapi {
    public static final String MOD_ID = "qapi";
    public static final String NAME = "Quilt API";

    private Qapi() {
    }
}
