package dev.antivision.qapi.core;

/**
 * Identifies the QAPI distribution.
 *
 * <p>Compatibility is provided by the generated Quilt metadata and the
 * flattened upstream Fabric API modules. This class has no loader or
 * Minecraft runtime dependencies.</p>
 */
public final class Qapi {
    public static final String MOD_ID = "qapi";
    public static final String NAME = "Quilt API";

    private Qapi() {
        // Utility class.
    }
}
