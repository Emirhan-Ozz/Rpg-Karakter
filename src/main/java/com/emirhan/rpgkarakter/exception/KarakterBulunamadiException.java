package com.emirhan.rpgkarakter.exception;

public class KarakterBulunamadiException extends RuntimeException {
    public KarakterBulunamadiException(Long id) {
        super("ID'si " + id + " olan karakter bulunamadı");
    }
}
