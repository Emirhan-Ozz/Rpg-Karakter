package com.emirhan.rpgkarakter.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

import java.util.List;
import java.util.Map;

@RestControllerAdvice
public class GlobalHataYonetici {

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<Map<String, Object>> dogrulamaHatasi(MethodArgumentNotValidException e) {
        List<String> mesajlar = e.getBindingResult().getFieldErrors().stream()
                .map(h -> h.getDefaultMessage())
                .toList();
        return ResponseEntity.badRequest().body(Map.of("hata", "Geçersiz veri", "detaylar", mesajlar));
    }

    @ExceptionHandler(KarakterBulunamadiException.class)
    public ResponseEntity<Map<String, Object>> bulunamadi(KarakterBulunamadiException e) {
        return ResponseEntity.status(HttpStatus.NOT_FOUND).body(Map.of("hata", e.getMessage()));
    }

    @ExceptionHandler(KarakterZatenVarException.class)
    public ResponseEntity<Map<String, Object>> zatenVar(KarakterZatenVarException e) {
        return ResponseEntity.status(HttpStatus.CONFLICT).body(Map.of("hata", e.getMessage()));
    }
}
