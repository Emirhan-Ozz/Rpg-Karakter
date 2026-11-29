package com.emirhan.rpgkarakter.repository;

import com.emirhan.rpgkarakter.model.Karakter;
import com.emirhan.rpgkarakter.model.KarakterSinifi;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface KarakterRepository extends JpaRepository<Karakter, Long> {

    List<Karakter> findAllByOrderByGucPuaniDesc();

    List<Karakter> findBySinifOrderByGucPuaniDesc(KarakterSinifi sinif);

    boolean existsByAdIgnoreCase(String ad);
}
