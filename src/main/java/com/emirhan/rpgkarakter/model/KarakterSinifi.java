package com.emirhan.rpgkarakter.model;

public enum KarakterSinifi {

    SAVASCI("Savaşçı", "Yüksek can ve savunma, yakın dövüş ustası", 120, 14, 12, 15, 3, 3),
    BUYUCU("Büyücü",  "Düşük can, çok yüksek büyü saldırısı",       70,  20,  5,  8, 5, 1),
    OKCU("Okçu",      "Dengeli, uzaktan isabetli saldırı",          90,  16,  8, 10, 4, 2);

    private final String gorunenAd;
    private final String aciklama;
    private final int temelCan;
    private final int temelSaldiri;
    private final int temelSavunma;
    private final int seviyeBasinaCan;
    private final int seviyeBasinaSaldiri;
    private final int seviyeBasinaSavunma;

    KarakterSinifi(String gorunenAd, String aciklama, int temelCan, int temelSaldiri, int temelSavunma,
                   int seviyeBasinaCan, int seviyeBasinaSaldiri, int seviyeBasinaSavunma) {
        this.gorunenAd = gorunenAd;
        this.aciklama = aciklama;
        this.temelCan = temelCan;
        this.temelSaldiri = temelSaldiri;
        this.temelSavunma = temelSavunma;
        this.seviyeBasinaCan = seviyeBasinaCan;
        this.seviyeBasinaSaldiri = seviyeBasinaSaldiri;
        this.seviyeBasinaSavunma = seviyeBasinaSavunma;
    }

    public String getGorunenAd() { return gorunenAd; }
    public String getAciklama() { return aciklama; }
    public int getTemelCan() { return temelCan; }
    public int getTemelSaldiri() { return temelSaldiri; }
    public int getTemelSavunma() { return temelSavunma; }
    public int getSeviyeBasinaCan() { return seviyeBasinaCan; }
    public int getSeviyeBasinaSaldiri() { return seviyeBasinaSaldiri; }
    public int getSeviyeBasinaSavunma() { return seviyeBasinaSavunma; }
}
