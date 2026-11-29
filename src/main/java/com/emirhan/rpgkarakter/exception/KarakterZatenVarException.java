package com.emirhan.rpgkarakter.exception;

public class KarakterZatenVarException extends RuntimeException {
    public KarakterZatenVarException(String ad) {
        super("'" + ad + "' adında bir karakter zaten var");
    }
}
