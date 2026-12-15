package dev.antivision.qapi.core;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class QapiTest {
    @Test
    void exposesStableProjectIdentity() {
        assertEquals("qapi", Qapi.MOD_ID);
        assertEquals("Quilt API", Qapi.NAME);
    }
}
