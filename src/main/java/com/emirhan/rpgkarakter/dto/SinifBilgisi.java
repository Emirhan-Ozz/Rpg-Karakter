package com.emirhan.rpgkarakter.dto;

import com.emirhan.rpgkarakter.model.KarakterSinifi;

public record SinifBilgisi(String kod, String ad, String aciklama,
                           int temelCan, int temelSaldiri, int temelSavunma) {

    public static SinifBilgisi from(KarakterSinifi s) {
        return new SinifBilgisi(s.name(), s.getGorunenAd(), s.getAciklama(),
                s.getTemelCan(), s.getTemelSaldiri(), s.getTemelSavunma());
    }
}
