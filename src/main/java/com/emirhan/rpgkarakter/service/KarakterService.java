package com.emirhan.rpgkarakter.service;

import com.emirhan.rpgkarakter.dto.KarakterIstegi;
import com.emirhan.rpgkarakter.exception.KarakterBulunamadiException;
import com.emirhan.rpgkarakter.exception.KarakterZatenVarException;
import com.emirhan.rpgkarakter.model.Karakter;
import com.emirhan.rpgkarakter.model.KarakterSinifi;
import com.emirhan.rpgkarakter.repository.KarakterRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class KarakterService {

    private final KarakterRepository repository;

    public KarakterService(KarakterRepository repository) {
        this.repository = repository;
    }

    @Transactional
    public Karakter olustur(KarakterIstegi istek) {
        String ad = istek.ad().trim();

        if (repository.existsByAdIgnoreCase(ad)) {
            throw new KarakterZatenVarException(ad);
        }

        Karakter karakter = new Karakter(ad, istek.sinif(), istek.seviye());

        statlariHesapla(karakter);

        return repository.save(karakter);
    }

    void statlariHesapla(Karakter k) {
        KarakterSinifi s = k.getSinif();
        int artis = k.getSeviye() - 1;

        int can = s.getTemelCan() + artis * s.getSeviyeBasinaCan();
        int saldiri = s.getTemelSaldiri() + artis * s.getSeviyeBasinaSaldiri();
        int savunma = s.getTemelSavunma() + artis * s.getSeviyeBasinaSavunma();
        int guc = can / 2 + saldiri * 3 + savunma * 2;

        k.statlariAta(can, saldiri, savunma, guc);
    }

    @Transactional(readOnly = true)
    public List<Karakter> listele(KarakterSinifi sinif) {
        if (sinif == null) {
            return repository.findAllByOrderByGucPuaniDesc();
        }
        return repository.findBySinifOrderByGucPuaniDesc(sinif);
    }

    @Transactional(readOnly = true)
    public Karakter getir(Long id) {
        return repository.findById(id)
                .orElseThrow(() -> new KarakterBulunamadiException(id));
    }

    @Transactional
    public void sil(Long id) {
        if (!repository.existsById(id)) {
            throw new KarakterBulunamadiException(id);
        }
        repository.deleteById(id);
    }
}
