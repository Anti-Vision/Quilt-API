package dev.antivision.qapi.core;

/**
 * Entry point and shared identity for Quilt API.
 *
 * <p>This class deliberately has no Minecraft or loader-specific dependencies
 * yet. Loader integration will be introduced in a dedicated module once the
 * supported Quilt and Fabric toolchains are pinned and tested.</p>
 */
public final class Qapi {
    public static final String MOD_ID = "qapi";
    public static final String NAME = "Quilt API";

    private Qapi() {
    }
}
