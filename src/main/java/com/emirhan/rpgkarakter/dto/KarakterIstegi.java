package com.emirhan.rpgkarakter.dto;

import com.emirhan.rpgkarakter.model.KarakterSinifi;
import jakarta.validation.constraints.*;

public record KarakterIstegi(

        @NotBlank(message = "Karakter adı boş olamaz")
        @Size(min = 2, max = 20, message = "Karakter adı 2-20 karakter olmalı")
        String ad,

        @NotNull(message = "Bir sınıf seçmelisiniz")
        KarakterSinifi sinif,

        @Min(value = 1, message = "Seviye en az 1 olabilir")
        @Max(value = 10, message = "Seviye en fazla 10 olabilir")
        int seviye
) {
}
