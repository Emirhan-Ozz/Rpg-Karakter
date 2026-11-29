# ⚔️ RPG Karakter Oluşturucu

Spring Boot ile geliştirilmiş, rol yapma oyunları için karakter oluşturan ve karakterleri
gömülü **H2 veritabanına** kaydeden bir web uygulaması.

Kullanıcı karakterin adını, sınıfını (Savaşçı, Büyücü, Okçu) ve seviyesini (1-10) seçer.
Can, saldırı, savunma ve güç puanı sunucuda, sınıfa ve seviyeye göre hesaplanır.

## Kullanılan teknolojiler
- Java 21 (Eclipse Temurin)
- Spring Boot 4.2.0 (Spring Web MVC, Spring Data JPA, Validation)
- H2 Database (dosya modu, `data/rpgdb.mv.db`)
- Maven (Maven Wrapper ile)
- HTML + CSS + JavaScript (fetch API)

## Çalıştırma
JDK 21 kurulu olmalıdır. Proje klasöründe:

```powershell
.\mvnw.cmd spring-boot:run
```

Ardından tarayıcıda:
- Arayüz: http://localhost:8080
- REST API: http://localhost:8080/api/karakterler
- H2 Console: http://localhost:8080/h2-console (JDBC URL: `jdbc:h2:file:./data/rpgdb`, kullanıcı: `sa`, şifre boş)

## Katmanlı mimari
```
Tarayıcı (index.html) → Controller → Service → Repository → H2
```

| Paket | Sınıf | Görev |
|---|---|---|
| `controller` | `KarakterController` | REST uç noktaları |
| `service` | `KarakterService` | İş kuralları ve stat hesaplama |
| `repository` | `KarakterRepository` | Veritabanı erişimi (Spring Data JPA) |
| `model` | `Karakter`, `KarakterSinifi` | Entity ve sınıf tanımları |
| `dto` | `KarakterIstegi`, `SinifBilgisi` | İstek/cevap nesneleri |
| `exception` | `GlobalHataYonetici` | Hataları JSON cevaba çevirme |

## REST API
| Metot | Adres | İşlev |
|---|---|---|
| GET | `/api/karakterler` | Tüm karakterler (güce göre sıralı) |
| GET | `/api/karakterler?sinif=OKCU` | Sınıfa göre filtre |
| GET | `/api/karakterler/{id}` | Tek karakter |
| POST | `/api/karakterler` | Yeni karakter: `{"ad":"Emirhan","sinif":"SAVASCI","seviye":7}` |
| DELETE | `/api/karakterler/{id}` | Karakter silme |
| GET | `/api/siniflar` | Sınıf listesi |

## Stat formülü
```
stat      = temel değer + (seviye - 1) × seviye başına artış
güç puanı = can / 2 + saldırı × 3 + savunma × 2
```
