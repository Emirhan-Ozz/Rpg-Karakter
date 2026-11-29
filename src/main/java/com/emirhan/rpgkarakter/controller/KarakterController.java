package com.emirhan.rpgkarakter.controller;

import com.emirhan.rpgkarakter.dto.KarakterIstegi;
import com.emirhan.rpgkarakter.dto.SinifBilgisi;
import com.emirhan.rpgkarakter.model.Karakter;
import com.emirhan.rpgkarakter.model.KarakterSinifi;
import com.emirhan.rpgkarakter.service.KarakterService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.Arrays;
import java.util.List;

@RestController
@RequestMapping("/api")
public class KarakterController {

    private final KarakterService service;

    public KarakterController(KarakterService service) {
        this.service = service;
    }

    @GetMapping("/karakterler")
    public List<Karakter> listele(@RequestParam(required = false) KarakterSinifi sinif) {
        return service.listele(sinif);
    }

    @GetMapping("/karakterler/{id}")
    public Karakter getir(@PathVariable Long id) {
        return service.getir(id);
    }

    @PostMapping("/karakterler")
    @ResponseStatus(HttpStatus.CREATED)
    public Karakter olustur(@Valid @RequestBody KarakterIstegi istek) {
        return service.olustur(istek);
    }

    @DeleteMapping("/karakterler/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void sil(@PathVariable Long id) {
        service.sil(id);
    }

    @GetMapping("/siniflar")
    public List<SinifBilgisi> siniflar() {
        return Arrays.stream(KarakterSinifi.values()).map(SinifBilgisi::from).toList();
    }
}
