package com.emirhan.rpgkarakter.model;

import jakarta.persistence.*;

import java.time.LocalDateTime;

@Entity
@Table(name = "KARAKTER")
public class Karakter {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, unique = true, length = 20)
    private String ad;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 10)
    private KarakterSinifi sinif;

    private int seviye;
    private int can;
    private int saldiri;
    private int savunma;
    private int gucPuani;

    private LocalDateTime olusturmaTarihi;

    protected Karakter() {
    }

    public Karakter(String ad, KarakterSinifi sinif, int seviye) {
        this.ad = ad;
        this.sinif = sinif;
        this.seviye = seviye;
    }

    @PrePersist
    void kaydetmedenOnce() {
        this.olusturmaTarihi = LocalDateTime.now().withNano(0);
    }

    public Long getId() { return id; }
    public String getAd() { return ad; }
    public KarakterSinifi getSinif() { return sinif; }
    public String getSinifAdi() { return sinif.getGorunenAd(); }
    public int getSeviye() { return seviye; }
    public int getCan() { return can; }
    public int getSaldiri() { return saldiri; }
    public int getSavunma() { return savunma; }
    public int getGucPuani() { return gucPuani; }
    public LocalDateTime getOlusturmaTarihi() { return olusturmaTarihi; }

    public void statlariAta(int can, int saldiri, int savunma, int gucPuani) {
        this.can = can;
        this.saldiri = saldiri;
        this.savunma = savunma;
        this.gucPuani = gucPuani;
    }
}
