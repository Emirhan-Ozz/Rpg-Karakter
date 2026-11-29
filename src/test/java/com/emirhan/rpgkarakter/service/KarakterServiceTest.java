package com.emirhan.rpgkarakter.service;

import com.emirhan.rpgkarakter.model.Karakter;
import com.emirhan.rpgkarakter.model.KarakterSinifi;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class KarakterServiceTest {

    private final KarakterService service = new KarakterService(null);

    @Test
    void birinciSeviyeSavasciTemelDegerleriAlir() {
        Karakter k = new Karakter("Test", KarakterSinifi.SAVASCI, 1);
        service.statlariHesapla(k);

        assertEquals(120, k.getCan());
        assertEquals(14, k.getSaldiri());
        assertEquals(12, k.getSavunma());
        assertEquals(120 / 2 + 14 * 3 + 12 * 2, k.getGucPuani());
    }

    @Test
    void besinciSeviyeBuyucuSeviyeArtisiniAlir() {
        Karakter k = new Karakter("Test", KarakterSinifi.BUYUCU, 5);
        service.statlariHesapla(k);

        assertEquals(70 + 4 * 8, k.getCan());
        assertEquals(20 + 4 * 5, k.getSaldiri());
        assertEquals(5 + 4 * 1, k.getSavunma());
    }
}
