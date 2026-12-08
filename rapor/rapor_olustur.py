# -*- coding: utf-8 -*-
"""
Rapor PDF'ini üretir.
Çalıştırma:  python rapor/rapor_olustur.py
Çıktı:       20252425222_EmirhanÖz.pdf (proje klasörünün kökünde)
Ekran görüntüleri: rapor/ekran_goruntuleri/ klasörüne konur.
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Preformatted, Image, KeepTogether,
)

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GORSEL_KLASORU = os.path.join(KOK, "rapor", "ekran_goruntuleri")
CIKTI = os.path.join(KOK, "20252425222_EmirhanÖz.pdf")

# ---------- Yazı tipleri (Türkçe karakterler için Arial) ----------
F = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Arial", os.path.join(F, "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(F, "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", os.path.join(F, "ariali.ttf")))
pdfmetrics.registerFont(TTFont("Consolas", os.path.join(F, "consola.ttf")))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold",
                   italic="Arial-Italic", boldItalic="Arial-Bold")

EKSIKLER = []
ANA = colors.HexColor("#2E5E3E")      # koyu yeşil (Spring rengi)
ACIK = colors.HexColor("#E8F1EA")
TABLO_BASLIK = colors.HexColor("#1F7A4D")   # tablo başlık yeşili
TABLO_ZEMIN = colors.HexColor("#F2F8F4")    # tablo satır zemini
TABLO_CIZGI = colors.HexColor("#CFE5D7")    # satır ayırıcı çizgi
VURGU = "#14532D"                           # önemli kısımlar için koyu yeşil

stil = {
    "kapak_baslik": ParagraphStyle("kb", fontName="Arial-Bold", fontSize=24,
                                   leading=30, alignment=TA_CENTER, textColor=ANA),
    "kapak_alt": ParagraphStyle("ka", fontName="Arial", fontSize=14,
                                leading=20, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", fontName="Arial-Bold", fontSize=16, leading=21,
                         textColor=ANA, spaceBefore=6, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="Arial-Bold", fontSize=12.5, leading=17,
                         textColor=ANA, spaceBefore=10, spaceAfter=6),
    "metin": ParagraphStyle("m", fontName="Arial", fontSize=10.5, leading=15.5,
                            alignment=TA_JUSTIFY, spaceAfter=6),
    "madde": ParagraphStyle("md", fontName="Arial", fontSize=10.5, leading=15,
                            leftIndent=14, bulletIndent=4, spaceAfter=3),
    "kod": ParagraphStyle("k", fontName="Consolas", fontSize=9, leading=12,
                          backColor=colors.HexColor("#F4F4F4"),
                          borderColor=colors.HexColor("#DDDDDD"), borderWidth=0.5,
                          borderPadding=6, leftIndent=6, rightIndent=6,
                          spaceBefore=4, spaceAfter=10),
    "tablo": ParagraphStyle("t", fontName="Arial", fontSize=9.5, leading=13),
    "tablo_b": ParagraphStyle("tb", fontName="Arial-Bold", fontSize=9.5,
                              leading=13, textColor=colors.white),
    "aciklama": ParagraphStyle("a", fontName="Arial-Italic", fontSize=9,
                               leading=12, alignment=TA_CENTER,
                               textColor=colors.HexColor("#555555"), spaceAfter=10),
}


# ---------- Yardımcılar ----------
def vurgula(metin):
    """<b> ile yazılan önemli kısımları koyu yeşil renkte gösterir."""
    return (metin.replace("<b>", f"<b><font color='{VURGU}'>")
                 .replace("</b>", "</font></b>"))


def P(metin, s="metin"):
    if s in ("metin", "madde"):
        metin = vurgula(metin)
    return Paragraph(metin, stil[s])


def maddeler(liste):
    return [Paragraph(vurgula(m), stil["madde"], bulletText="•") for m in liste]


def kod(metin):
    return Preformatted(metin.strip("\n"), stil["kod"])


def tablo(satirlar, genislikler):
    veri = [[Paragraph(h, stil["tablo_b"]) for h in satirlar[0]]]
    for s in satirlar[1:]:
        # İlk sütun satırın anahtarıdır: koyu yeşil ve kalın yazılır.
        veri.append([Paragraph(vurgula(f"<b>{h}</b>") if j == 0 and h else vurgula(h),
                               stil["tablo"]) for j, h in enumerate(s)])
    t = Table(veri, colWidths=genislikler, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TABLO_BASLIK),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, TABLO_ZEMIN]),
        # Dikey çizgi yok; sadece satırlar arasında ince yeşil ayırıcılar
        ("LINEBELOW", (0, 1), (-1, -2), 0.5, TABLO_CIZGI),
        ("LINEBELOW", (0, 0), (-1, 0), 2, ANA),
        ("LINEBELOW", (0, -1), (-1, -1), 1.5, TABLO_BASLIK),
        ("LINEBEFORE", (0, 1), (0, -1), 3, TABLO_BASLIK),   # sol kenarda yeşil şerit
        ("LINEAFTER", (-1, 1), (-1, -1), 3, TABLO_BASLIK),  # sağ kenarda yeşil şerit
        ("ROUNDEDCORNERS", [5, 5, 0, 0]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 7),
    ]))
    return t


def ekran(dosya, aciklama, genislik=16 * cm):
    """Ekran görüntüsü ekler. Dosya yoksa uyarı kutusu koyar."""
    yol = os.path.join(GORSEL_KLASORU, dosya)
    if not os.path.exists(yol):
        EKSIKLER.append(dosya)
        return [P(f"<font color='red'>[EKSİK GÖRSEL: {dosya}]</font>"),
                P(aciklama, "aciklama")]
    img = Image(yol)
    oran = img.imageHeight / img.imageWidth
    img.drawWidth = genislik
    img.drawHeight = genislik * oran
    if img.drawHeight > 20 * cm:
        img.drawHeight = 20 * cm
        img.drawWidth = 20 * cm / oran
    return [KeepTogether([img, Spacer(1, 4), P(aciklama, "aciklama")])]


def sayfa_altligi(canvas, doc):
    canvas.saveState()
    canvas.setFont("Arial-Bold", 11)
    canvas.setFillColor(colors.black)
    canvas.drawCentredString(A4[0] / 2, 1.2 * cm, str(doc.page))
    canvas.restoreState()


# ---------- Kapak ----------
def kapak():
    return [
        Spacer(1, 6 * cm),
        P("Spring Boot ile Uygulama Geliştirme", "kapak_baslik"),
        Spacer(1, 0.6 * cm),
        P("Proje: RPG Karakter Oluşturucu", "kapak_alt"),
        Spacer(1, 3 * cm),
        P("<b>Öğrenci No:</b> 20252425222", "kapak_alt"),
        P("<b>Ad Soyad:</b> Emirhan Öz", "kapak_alt"),
        PageBreak(),
    ]


# ---------- Mimari şeması ----------
def mimari_semasi():
    from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
    d = Drawing(17 * cm, 4.2 * cm)
    kutular = [
        ("Tarayıcı", "index.html (JS fetch)", colors.HexColor("#555555")),
        ("Controller", "KarakterController", ANA),
        ("Service", "KarakterService", ANA),
        ("Repository", "KarakterRepository", ANA),
        ("H2 Veritabanı", "data/rpgdb.mv.db", colors.HexColor("#2B5C8A")),
    ]
    w, h, bosluk = 2.75 * cm, 1.7 * cm, 0.8 * cm
    y = 1.6 * cm
    for i, (bas, alt, renk) in enumerate(kutular):
        x = i * (w + bosluk)
        d.add(Rect(x, y, w, h, rx=6, ry=6, fillColor=renk, strokeColor=renk))
        d.add(String(x + w / 2, y + h - 0.65 * cm, bas, fontName="Arial-Bold",
                     fontSize=10, fillColor=colors.white, textAnchor="middle"))
        d.add(String(x + w / 2, y + 0.45 * cm, alt, fontName="Arial", fontSize=7,
                     fillColor=colors.white, textAnchor="middle"))
        if i < len(kutular) - 1:
            x1, x2, ym = x + w + 0.08 * cm, x + w + bosluk - 0.08 * cm, y + h / 2
            d.add(Line(x1, ym + 0.15 * cm, x2, ym + 0.15 * cm, strokeColor=colors.black))
            d.add(Polygon([x2, ym + 0.15 * cm, x2 - 5, ym + 0.15 * cm + 3, x2 - 5, ym + 0.15 * cm - 3],
                          fillColor=colors.black, strokeColor=colors.black))
            d.add(Line(x1, ym - 0.15 * cm, x2, ym - 0.15 * cm, strokeColor=colors.grey))
            d.add(Polygon([x1, ym - 0.15 * cm, x1 + 5, ym - 0.15 * cm + 3, x1 + 5, ym - 0.15 * cm - 3],
                          fillColor=colors.grey, strokeColor=colors.grey))
    etiketler = ["HTTP/JSON", "KarakterIstegi", "Karakter", "SQL"]
    for i, e in enumerate(etiketler):
        x = i * (w + bosluk) + w + bosluk / 2
        d.add(String(x, y - 0.45 * cm, e, fontName="Arial", fontSize=6.5,
                     fillColor=colors.HexColor("#444444"), textAnchor="middle"))
    d.add(String(0, 0.3 * cm, "Siyah ok: istek yönü   ·   Gri ok: cevap yönü",
                 fontName="Arial-Italic", fontSize=7.5, fillColor=colors.grey))
    return d


# ---------- 1. Soru ----------
def soru1():
    s = [P("1. Temel Kavramlar: Spring ve Spring Boot", "h1")]

    s.append(P("1.1 Spring nedir?", "h2"))
    s.append(P(
        "Spring, Java ile kurumsal uygulama geliştirmek için kullanılan açık kaynaklı bir "
        "uygulama çatısı (framework). İlk sürümünü 2003'te Rod Johnson yayımlamış. O "
        "dönemde Java EE'nin (özellikle EJB'nin) oldukça ağır ve karmaşık bir yapısı vardı; "
        "Spring de buna daha sade ve test etmesi kolay bir alternatif olarak ortaya çıkmış."))
    s.append(P(
        "Spring'in kalbinde <b>IoC (Inversion of Control - Kontrolün Tersine Çevrilmesi)</b> "
        "konteyneri var. Normalde bir sınıf ihtiyaç duyduğu nesneleri <i>new</i> ile kendisi "
        "oluşturur. Spring'de ise bu nesneleri (bean) Spring'in kendisi oluşturup yönetiyor ve "
        "ihtiyacı olan sınıflara <b>Dependency Injection (Bağımlılık Enjeksiyonu)</b> ile "
        "veriyor. Bu sayede sınıflar birbirine gevşek bağlı (loosely coupled) kalıyor; bir "
        "parçayı değiştirmek ya da test etmek çok daha kolaylaşıyor."))
    s.append(P("Spring'in en çok kullanılan modülleri şunlar:"))
    s += maddeler([
        "<b>Spring Core:</b> IoC konteyneri ve bağımlılık enjeksiyonu.",
        "<b>Spring MVC:</b> Web uygulamaları ve REST servisleri yazmak için.",
        "<b>Spring Data / JPA:</b> Veritabanı işlemlerini kolaylaştırmak için.",
        "<b>Spring Security:</b> Kimlik doğrulama ve yetkilendirme için.",
        "<b>Spring AOP:</b> Loglama, işlem (transaction) yönetimi gibi her yere dağılan "
        "işleri asıl koddan ayırmak için.",
    ])
    s.append(P(
        "Spring çok güçlü ve esnek, ama klasik bir Spring projesinde birçok şeyi elle yapmak "
        "gerekiyor: XML ya da Java tabanlı yapılandırma dosyaları yazmak, kütüphanelerin "
        "birbiriyle uyumlu sürümlerini tek tek bulmak, uygulamayı WAR dosyası olarak paketleyip "
        "ayrıca kurulmuş bir Tomcat sunucusuna yüklemek gibi. Bu yüzden basit bir projeye "
        "başlamak bile zaman alıyor."))

    s.append(P("1.2 Spring Boot nedir?", "h2"))
    s.append(P(
        "Spring Boot, 2014'te yayımlanan ve Spring'in <b>üzerine kurulmuş</b> bir proje. "
        "Spring'in yerini almıyor; Spring'i hızlıca ve çok az yapılandırmayla kullanmamızı "
        "sağlıyor. Temel fikri <b>\"convention over configuration\"</b>, yani \"yapılandırma "
        "yerine varsayılan kurallar\": Ben özel bir şey istemediğim sürece Spring Boot mantıklı "
        "varsayılan ayarları kendisi yapıyor."))
    s.append(P("Spring Boot'un öne çıkan özellikleri:"))
    s += maddeler([
        "<b>Otomatik yapılandırma (Auto-configuration):</b> Projeye eklediğim kütüphanelere "
        "bakıp gereken ayarları kendisi yapıyor. Örneğin projede H2 varsa veritabanı "
        "bağlantısını kendisi kuruyor.",
        "<b>Starter bağımlılıkları:</b> <i>spring-boot-starter-web</i> gibi tek bir "
        "bağımlılık, birbiriyle uyumlu sürümlerdeki onlarca kütüphaneyi birlikte getiriyor.",
        "<b>Gömülü sunucu:</b> Tomcat (veya Jetty/Undertow) uygulamanın içinde geliyor; "
        "ayrıca sunucu kurmama gerek kalmıyor.",
        "<b>Çalıştırılabilir JAR:</b> Uygulama tek bir <i>java -jar uygulama.jar</i> "
        "komutuyla çalışıyor.",
        "<b>Merkezi ayar dosyası:</b> Port, veritabanı adresi gibi ayarları "
        "<i>application.properties</i> dosyasında birkaç satırla yapabiliyorum.",
        "<b>Spring Initializr:</b> start.spring.io sitesinden birkaç tıklamayla hazır bir "
        "proje iskeleti oluşturabiliyorum.",
        "<b>Actuator:</b> Uygulamanın sağlık durumu ve metrikleri için hazır uç noktalar sunuyor.",
    ])

    s.append(P("1.3 Karşılaştırma ve temel farklar", "h2"))
    s.append(tablo([
        ["Özellik", "Spring (klasik)", "Spring Boot"],
        ["Ne olduğu", "Java için kapsamlı bir uygulama çatısı",
         "Spring'i hızlı kullanmayı sağlayan, onun üzerine kurulu bir araç"],
        ["Yapılandırma", "XML veya Java config ile büyük ölçüde elle yapılır",
         "Otomatik yapılandırma; sadece farklı olan ayarlar yazılır"],
        ["Bağımlılık yönetimi", "Her kütüphane ve uyumlu sürümü tek tek eklenir",
         "Starter paketleri uyumlu sürümleri birlikte getirir"],
        ["Sunucu", "Harici Tomcat kurulur, WAR dosyası yüklenir (deploy)",
         "Gömülü Tomcat; uygulama kendi sunucusuyla çalışır"],
        ["Çalıştırma", "Sunucuya deploy edilerek", "java -jar ile veya IDE'den tek tıkla"],
        ["Başlangıç hızı", "Proje kurulumu uzun sürer", "Dakikalar içinde çalışan proje"],
        ["Kontrol / esneklik", "Her detay geliştiricinin kontrolünde",
         "Varsayılanlar hazır gelir, istenirse değiştirilebilir"],
        ["Uygun olduğu yer", "Özel ihtiyaçlı, ince ayar gerektiren büyük projeler",
         "Mikroservisler, REST API'ler, hızlı başlanması gereken projeler"],
    ], [3.4 * cm, 6.3 * cm, 6.3 * cm]))
    s.append(Spacer(1, 10))

    s.append(P(
        "Farkı somut olarak görmek için şu örnek iyi bir başlangıç: Spring Boot'ta bir web "
        "uygulamasını başlatmak için aşağıdaki sınıf yetiyor. <i>@SpringBootApplication</i> "
        "anotasyonu yapılandırmayı, bileşen taramasını (component scan) ve otomatik "
        "yapılandırmayı tek seferde açıyor; <i>SpringApplication.run</i> da gömülü Tomcat'i "
        "başlatıyor."))
    s.append(kod("""
@SpringBootApplication
public class RpgKarakterApplication {
    public static void main(String[] args) {
        SpringApplication.run(RpgKarakterApplication.class, args);
    }
}
"""))
    s.append(P(
        "Klasik Spring'de aynı sonuca ulaşmak için bunlara ek olarak bir <i>DispatcherServlet</i> "
        "tanımı (web.xml ya da WebApplicationInitializer), ayrı bir yapılandırma sınıfı "
        "(@Configuration, @EnableWebMvc, @ComponentScan), uyumlu sürümlerde Spring MVC ve "
        "Jackson bağımlılıkları ve harici bir Tomcat kurulumu gerekirdi."))

    s.append(P("1.4 Sonuç", "h2"))
    s.append(P(
        "Bence Spring ile Spring Boot'u birbirinin rakibi gibi görmek yanlış olur. Spring, "
        "uygulamanın temelini oluşturan çatı (IoC, DI, MVC, Data, Security). Spring Boot ise bu "
        "çatıyı hazır ayarlar, starter paketleri ve gömülü sunucuyla kullanıma hazır hâle "
        "getiriyor. Kısacası: <b>Spring \"ne\" kullanacağımızı, Spring Boot ise onu \"nasıl "
        "hızlıca\" kullanacağımızı belirliyor.</b> Bu projede ben de Spring Boot kullandım; "
        "arka planda ise Spring'in IoC konteyneri, Spring MVC ve Spring Data JPA modülleri "
        "çalıştı."))
    return s


# ---------- 2. Soru ----------
def soru2():
    s = [PageBreak(), P("2. Kurulum ve Ortam Yapılandırması", "h1")]
    s.append(P(
        "Projede yalnızca ücretsiz ve açık kaynaklı araçlar kullandım. Kurulumu kendi "
        "bilgisayarımda, Windows 10 Education (64 bit) üzerinde yaptım. Kullandığım araçlar "
        "ve sürümleri şöyle:"))
    s.append(tablo([
        ["Araç", "Sürüm", "Görevi"],
        ["Eclipse Temurin (OpenJDK)", "21.0.13.1 LTS", "Java derleyicisi ve çalışma ortamı"],
        ["IntelliJ IDEA Community Edition", "2025.2.6.5", "Ücretsiz Java geliştirme ortamı (IDE)"],
        ["Spring Initializr (start.spring.io)", "Web", "Proje iskeletini oluşturma"],
        ["Spring Boot", "4.2.0", "Uygulama çatısı"],
        ["Apache Maven (Maven Wrapper ile)", "3.10.2 / wrapper 3.3.4", "Bağımlılık yönetimi ve derleme"],
        ["H2 Database", "2.5.252", "Gömülü veritabanı"],
        ["Git", "2.55", "Sürüm kontrolü, GitHub'a yükleme"],
    ], [5.6 * cm, 3.6 * cm, 6.8 * cm]))

    s.append(P("2.1 Neden Eclipse Temurin (OpenJDK)?", "h2"))
    s.append(P(
        "Java'yı indirmeden önce hangi siteden almam gerektiğini araştırdım. java.com son "
        "kullanıcılar için sadece çalışma ortamını (JRE) veriyor; kod derlemek için gereken JDK "
        "orada yok. Oracle JDK, Oracle'ın kendi lisansıyla dağıtılıyor ve bu lisansın koşulları "
        "yıllar içinde birkaç kez değişmiş. OpenJDK'nın resmi sitesi (jdk.java.net) ise kurulum "
        "programı olmadan sadece zip dosyası veriyor ve LTS sürümlerinin güncellemelerini "
        "barındırmıyor. Bu yüzden <b>Eclipse Temurin'i seçtim</b>: Eclipse Foundation tarafından aynı "
        "OpenJDK kaynak kodundan derleniyor, Java'nın uyumluluk testlerinden (TCK) geçmiş, "
        "tamamen ücretsiz ve PATH/JAVA_HOME ayarlarını yapan bir .msi kurulum programı var. "
        "Sürüm olarak da uzun süre desteklenen <b>(LTS) Java 21</b>'i tercih ettim."))

    s.append(P("2.2 JDK kurulumu", "h2"))
    s.append(P(
        "<b>Adım 1:</b> https://adoptium.net/temurin/releases/?version=21&amp;os=windows&amp;arch=x64 "
        "adresinden JDK 21'in Windows x64 <i>.msi</i> dosyasını indirdim."))
    s += ekran("01_temurin_indirme.png", "Şekil 2.1 - Adoptium Temurin indirme sayfası")
    s.append(P(
        "<b>Adım 2:</b> Kurulum sihirbazındaki <b>Custom Setup</b> ekranında <i>Set or override "
        "JAVA_HOME variable</i> seçeneğinin varsayılan olarak <b>kapalı</b> geldiğini fark ettim "
        "(kırmızı çarpı). Bu seçeneği \"Will be installed on local hard drive\" yaparak açtım. "
        "<i>Modify PATH variable</i> zaten açıktı."))
    s += ekran("02_kurulum_java_home_kapali.png",
               "Şekil 2.2 - Custom Setup: JAVA_HOME seçeneği varsayılan olarak kapalı", 12 * cm)
    s.append(P(
        "Kurulumdan sonra kurulum programını tekrar açıp <i>Change</i> ekranına baktığımda "
        "JAVA_HOME özelliğinin artık kurulu olduğunu gördüm (kırmızı çarpının yerinde disk "
        "simgesi var):"))
    s += ekran("03_kurulum_java_home_acik.png",
               "Şekil 2.3 - Kurulum sonrası MSI Change ekranı: JAVA_HOME özelliği kurulu", 12 * cm)
    s.append(P(
        "<b>Adım 3:</b> Yeni bir komut istemi açıp kurulumu kontrol ettim. <i>java -version</i> "
        "komutu OpenJDK 21.0.13.1 (Temurin) sürümünü gösterdi. Aynı görüntüde JAVA_HOME'u "
        "kontrol ederken yaptığım bir hata da var; onu 4. bölümde anlattım."))
    s += ekran("05_java_version_ve_hata.png", "Şekil 2.4 - java -version çıktısı", 14 * cm)
    s += ekran("06_java_home_dogru.png", "Şekil 2.5 - echo %JAVA_HOME% çıktısı", 14 * cm)
    s.append(P(
        "<b>Adım 4:</b> Ortam değişkenlerini bir de <i>sysdm.cpl → Gelişmiş → Ortam "
        "Değişkenleri</i> penceresinden kontrol ettim. <b>JAVA_HOME</b> değişkeni "
        "<i>C:\\Program Files\\Eclipse Adoptium\\jdk-21.0.13.10002-hotspot\\</i> klasörünü, "
        "<b>Path</b> değişkeni de bu klasörün <i>bin</i> alt klasörünü içeriyor. PATH sayesinde "
        "<i>java</i> komutu her klasörden çalışıyor; JAVA_HOME ise Maven ve IntelliJ gibi "
        "araçların JDK'yı bulmasını sağlıyor."))
    s += ekran("07_ortam_degiskenleri.png", "Şekil 2.6 - Sistem değişkenlerinde JAVA_HOME", 13 * cm)

    s.append(P("2.3 IntelliJ IDEA Community Edition", "h2"))
    s.append(P(
        "Geliştirme ortamı olarak ücretsiz IntelliJ IDEA Community Edition'ı kullandım "
        "(https://www.jetbrains.com/idea/download/). Community sürümünde \"New Project → Spring "
        "Boot\" sihirbazı yok; bu özellik ücretli Ultimate sürümünde bulunuyor. Bu yüzden proje "
        "iskeletini Spring Initializr sitesinde oluşturup IntelliJ'de Maven projesi olarak açtım."))
    s += ekran("08_intellij_surum.png", "Şekil 2.7 - IntelliJ IDEA Community Edition sürüm bilgisi", 12 * cm)

    s.append(P("2.4 Projeyi Spring Initializr ile oluşturma", "h2"))
    s.append(P("https://start.spring.io adresinde şu seçimleri yaptım:"))
    s.append(tablo([
        ["Alan", "Değer", "Açıklama"],
        ["Project", "Maven", "Bağımlılık yönetimi ve derleme aracı (pom.xml)"],
        ["Language", "Java", ""],
        ["Spring Boot", "4.2.0", "Kararlı en güncel sürüm (SNAPSHOT değil)"],
        ["Group / Artifact", "com.emirhan / rpg-karakter", "Projenin kimliği"],
        ["Package name", "com.emirhan.rpgkarakter", "Java paket adı"],
        ["Packaging", "Jar", "Gömülü Tomcat ile tek dosyadan çalışır"],
        ["Configuration", "Properties", "application.properties dosyası"],
        ["Java", "21", "Kurduğum JDK ile aynı sürüm"],
        ["Dependencies", "Spring Web, Spring Data JPA, H2 Database, Validation",
         "Ayrıntıları 5. bölümde"],
    ], [3.4 * cm, 5.8 * cm, 6.8 * cm]))
    s.append(Spacer(1, 8))
    s += ekran("09_spring_initializr_form.png", "Şekil 2.8 - Spring Initializr'da doldurduğum proje formu")
    s.append(P(
        "<b>GENERATE</b> butonuyla <i>rpg-karakter.zip</i> dosyasını indirip proje klasörüme "
        "çıkardım. Zip'ten pom.xml, Maven Wrapper (mvnw, mvnw.cmd, .mvn), ana uygulama sınıfı, "
        "application.properties ve bir test sınıfı çıktı."))

    s.append(P("2.5 Projeyi IntelliJ'de açma ve SDK ayarı", "h2"))
    s.append(P(
        "IntelliJ'de <i>File → Open</i> ile zip dosyasını değil, <i>rpg-karakter</i> klasörünü "
        "seçtim ve \"Trust Project\" sorusunu onayladım. IntelliJ pom.xml dosyasını tanıyıp "
        "projeyi Maven projesi olarak içe aktardı. Bu aşamada bağımlılıkların yüklenmesiyle "
        "ilgili bir sorun yaşadım; nasıl çözdüğümü 4. bölümde (Hata 5) anlattım. Ardından "
        "<i>File → Project Structure → Project</i> ekranında SDK'nın Temurin 21 olduğunu "
        "kontrol ettim. Language level alanında ise 25 seçili geliyordu; kurduğum JDK ve "
        "pom.xml'deki <i>java.version</i> ile uyumlu olsun diye bunu 21 yaptım."))
    s += ekran("11_intellij_proje_acik.png", "Şekil 2.9 - Projenin IntelliJ'de açılmış hâli")
    s += ekran("12_project_structure_sdk.png",
               "Şekil 2.10 - Project Structure: SDK 21 ve Language level 21", 14 * cm)

    s.append(P("2.6 Uygulamayı ilk kez çalıştırma", "h2"))
    s.append(P(
        "Uygulamayı IntelliJ'de ana sınıfın yanındaki ▶ butonuyla çalıştırdım. Aynı şey proje "
        "klasöründe <i>.\\mvnw.cmd spring-boot:run</i> komutuyla da yapılabiliyor; Maven "
        "Wrapper, bilgisayarda Maven kurulu olmasa bile doğru Maven sürümünü (3.10.2) kendisi "
        "indiriyor. Konsolda <b>Tomcat started on port 8080</b> ve <b>Started "
        "RpgKarakterApplication in 3.118 seconds</b> satırlarını görünce uygulamanın sorunsuz "
        "başladığını anladım."))
    s += ekran("14_intellij_run_konsol.png",
               "Şekil 2.11 - IntelliJ Run konsolunda uygulamanın başladığını gösteren satırlar")
    s.append(P(
        "Tarayıcıda tanımlı olmayan bir adrese (ör. /olmayan-sayfa) gittiğimde Spring Boot'un "
        "varsayılan <b>Whitelabel Error Page</b> sayfası (404) açıldı. Bu bir hata değil; tam "
        "tersine sunucunun çalıştığını ve isteğe cevap verdiğini gösteriyor."))
    s += ekran("15_whitelabel_404.png", "Şekil 2.12 - Whitelabel Error Page (404)", 13 * cm)
    return s


# ---------- 3. Soru ----------
def soru3():
    s = [PageBreak(), P("3. Proje Yapısı ve Katmanlı Mimari", "h1")]
    s.append(P("3.1 Klasör yapısı", "h2"))
    s.append(P(
        "Spring Boot projeleri Maven'ın standart klasör düzenini (Standard Directory Layout) "
        "kullanıyor. Projemin son hâli şöyle:"))
    s.append(kod("""
rpg-karakter/
├── pom.xml                         Maven proje ve bağımlılık tanımı
├── mvnw, mvnw.cmd, .mvn/           Maven Wrapper (Maven kurmadan derleme)
├── .gitignore                      Git'e gönderilmeyecek dosyalar (target/, data/)
├── README.md                       Projenin kısa tanıtımı ve çalıştırma adımları
├── data/rpgdb.mv.db                H2 veritabanı dosyası (çalışınca oluşur)
├── target/                         Derleme çıktıları ve .jar (otomatik oluşur)
└── src/
    ├── main/
    │   ├── java/com/emirhan/rpgkarakter/
    │   │   ├── RpgKarakterApplication.java     Ana uygulama sınıfı
    │   │   ├── controller/KarakterController.java
    │   │   ├── service/KarakterService.java
    │   │   ├── repository/KarakterRepository.java
    │   │   ├── model/Karakter.java, KarakterSinifi.java
    │   │   ├── dto/KarakterIstegi.java, SinifBilgisi.java
    │   │   └── exception/GlobalHataYonetici.java ve özel hata sınıfları
    │   └── resources/
    │       ├── application.properties          Uygulama ayarları
    │       └── static/index.html               HTML arayüzü
    └── test/
        ├── java/.../RpgKarakterApplicationTests.java
        ├── java/.../service/KarakterServiceTest.java
        └── resources/application.properties    Test ayarları (bellek içi DB)
"""))
    s += ekran("16_intellij_proje_agaci.png", "Şekil 3.1 - IntelliJ'de proje ağacı ve katman paketleri", 7 * cm)
    s += ekran("16b_intellij_proje_agaci.png", "Şekil 3.2 - Proje ağacının devamı: test, target ve kök dosyalar", 7 * cm)

    s.append(P("3.2 Önemli dosyalar", "h2"))
    s.append(P(
        "<b>pom.xml:</b> Maven'ın proje tanım dosyası (Project Object Model). Projenin kimliğini "
        "(groupId, artifactId, version), Java sürümünü, bağımlılıklarını ve derleme eklentilerini "
        "burada tanımlıyorum. <i>spring-boot-starter-parent</i>'ı ebeveyn olarak verdiğim için "
        "bağımlılıklara sürüm yazmama gerek kalmıyor; uyumlu sürümleri Spring Boot belirliyor. "
        "<i>spring-boot-maven-plugin</i> de projeyi çalıştırılabilir bir JAR olarak paketliyor."))
    s.append(kod("""
<parent>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-parent</artifactId>
    <version>4.2.0</version>
</parent>
<groupId>com.emirhan</groupId>
<artifactId>rpg-karakter</artifactId>
<properties>
    <java.version>21</java.version>
</properties>
"""))
    s.append(P(
        "<b>application.properties:</b> Uygulamanın ayar dosyası. Spring Boot'un otomatik "
        "yapılandırması bu dosyadaki değerlere göre şekilleniyor. Ben burada portu, H2 "
        "veritabanının dosya yolunu, Hibernate'in tablo oluşturma davranışını ve H2 konsolunu "
        "ayarladım:"))
    s.append(kod("""
server.port=8080
spring.datasource.url=jdbc:h2:file:./data/rpgdb
spring.datasource.username=sa
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.h2.console.enabled=true
spring.h2.console.path=/h2-console
"""))
    s.append(P(
        "<b>RpgKarakterApplication.java (ana sınıf):</b> Uygulamanın giriş noktası. "
        "<i>@SpringBootApplication</i> aslında üç anotasyonun birleşimi: <i>@Configuration</i> "
        "(bu sınıf yapılandırma içerebilir), <i>@EnableAutoConfiguration</i> (sınıf yolundaki "
        "kütüphanelere göre otomatik yapılandırma) ve <i>@ComponentScan</i> (bu paketteki ve alt "
        "paketlerdeki @Controller, @Service, @Repository sınıflarını bulup bean olarak kaydetme). "
        "Katman sınıflarını ana sınıfın alt paketlerine koymamın sebebi de bu. "
        "<i>SpringApplication.run()</i> ise IoC konteynerini ve gömülü Tomcat'i başlatıyor."))
    s.append(kod("""
@SpringBootApplication
public class RpgKarakterApplication {
    public static void main(String[] args) {
        SpringApplication.run(RpgKarakterApplication.class, args);
    }
}
"""))
    s.append(P(
        "<b>static/index.html:</b> <i>src/main/resources/static</i> klasörüne koyduğum dosyaları "
        "Spring Boot otomatik olarak sunuyor; bu yüzden http://localhost:8080 adresi doğrudan "
        "arayüzü açıyor. <b>test</b> klasöründe de JUnit testlerim var."))

    s.append(P("3.3 Katmanlı mimari", "h2"))
    s.append(P(
        "Katmanlı mimaride her katmanın tek bir sorumluluğu var ve her katman sadece bir "
        "altındaki katmanla konuşuyor. Böylece kod hem daha okunabilir hem de test etmesi ve "
        "değiştirmesi daha kolay oluyor. Örneğin ileride H2 yerine PostgreSQL kullanmak "
        "istesem Controller ve Service kodunda hiçbir şeyi değiştirmem gerekmez."))
    s.append(mimari_semasi())
    s.append(Spacer(1, 6))
    s.append(tablo([
        ["Katman", "Projedeki sınıf", "Sorumluluğu"],
        ["Controller (Sunum)", "KarakterController",
         "HTTP isteklerini karşılar (@RestController, @GetMapping, @PostMapping), gelen JSON'u "
         "doğrular (@Valid) ve Service'i çağırır. İş kuralı içermez."],
        ["Service (İş mantığı)", "KarakterService",
         "Uygulamanın kurallarını uygular: aynı isimde karakter olamaz, stat değerleri "
         "sınıf ve seviyeye göre hesaplanır. İşlem (transaction) sınırlarını belirler."],
        ["Repository (Veri erişimi)", "KarakterRepository",
         "Veritabanı işlemlerini yapar. JpaRepository'den türediği için save, findAll, "
         "deleteById gibi metotlar hazır gelir; özel sorgular metot adından üretilir."],
        ["Model (Entity)", "Karakter, KarakterSinifi",
         "Veritabanı tablosunun Java karşılığıdır (@Entity). Hibernate bu sınıftan "
         "KARAKTER tablosunu oluşturur."],
        ["DTO", "KarakterIstegi, SinifBilgisi",
         "Katmanlar arası taşınan veri. Kullanıcı stat değerlerini gönderemez, çünkü "
         "istek nesnesinde bu alanlar yoktur."],
    ], [3.6 * cm, 3.6 * cm, 8.8 * cm]))
    s.append(Spacer(1, 8))
    s.append(P(
        "<b>Bir isteğin yolculuğu:</b> Kullanıcı formu gönderdiğinde tarayıcı "
        "<i>POST /api/karakterler</i> isteği yapıyor. <b>Controller</b> gelen JSON'u "
        "<i>KarakterIstegi</i> nesnesine çevirip doğruluyor. <b>Service</b> isim kontrolünü "
        "yapıyor, statları hesaplıyor ve bir <i>Karakter</i> nesnesi oluşturuyor. "
        "<b>Repository</b> de <i>save()</i> ile INSERT sorgusunu çalıştırıyor. Kaydedilen "
        "karakter JSON olarak geri dönüyor ve arayüzde bir kart olarak görünüyor."))
    s.append(P(
        "Katmanları birbirine <b>Dependency Injection</b> ile bağladım. Örneğin Service sınıfı "
        "Repository'yi kendisi oluşturmuyor; constructor'ında istiyor ve uygun nesneyi Spring IoC "
        "konteyneri veriyor:"))
    s.append(kod("""
@Service
public class KarakterService {
    private final KarakterRepository repository;

    public KarakterService(KarakterRepository repository) {
        this.repository = repository;
    }
}
"""))
    return s


# ---------- 4. Soru ----------
def soru4():
    s = [PageBreak(), P("4. Hata Yönetimi ve Çözüm Süreci", "h1")]
    s.append(P(
        "Kurulum ve çalıştırma sırasında aşağıdaki beş durumla gerçekten karşılaştım. Her biri "
        "için ne gördüğümü, sebebini ve nasıl çözdüğümü yazdım. Bölümün sonunda da benim "
        "yaşamadığım ama kurulumda sık görülen iki hatayı ekledim."))

    s.append(P("Hata 1: CMD'de JAVA_HOME değeri yerine \"$env:JAVA_HOME\" yazması", "h2"))
    s.append(P(
        "<b>Ne oldu:</b> JDK'yı kurduktan sonra Komut İstemi'nde <i>echo $env:JAVA_HOME</i> "
        "yazdım. Değişkenin değeri yerine komutun kendisi ekrana basıldı (Şekil 4.1, son "
        "satırlar). İlk bakışta JAVA_HOME hiç tanımlanmamış gibi göründü."))
    s += ekran("05_java_version_ve_hata.png", "Şekil 4.1 - CMD'de PowerShell söz dizimi kullanmam", 14 * cm)
    s.append(P(
        "<b>Sebebi:</b> <i>$env:DEGISKEN</i> PowerShell'in söz dizimi. Komut İstemi (CMD) bu "
        "ifadeyi tanımıyor ve düz metin olarak yazdırıyor. Yani sorun JAVA_HOME'da değil, "
        "komutu yanlış kabukta (shell) çalıştırmamdaydı."))
    s.append(P(
        "<b>Çözüm:</b> CMD'ye uygun olan <i>echo %JAVA_HOME%</i> komutunu kullandım ve JDK "
        "klasörünün yolu ekrana geldi (Şekil 2.5). PowerShell'de ise <i>echo $env:JAVA_HOME</i> "
        "doğru çalışıyor."))

    s.append(P("Hata 2: \"The JAVA_HOME environment variable is not defined correctly\"", "h2"))
    s.append(P(
        "<b>Ne oldu:</b> Projeyi indirdikten sonra bağımlılıkları indirmek için "
        "<i>.\\mvnw.cmd compile</i> komutunu çalıştırdım ve Maven Wrapper şu hatayı verdi:"))
    s.append(kod("""
The JAVA_HOME environment variable is not defined correctly,
this environment variable is needed to run this program.
"""))
    s.append(P(
        "<b>Sebebi:</b> Komutu çalıştırdığım terminal oturumu, JDK'yı kurmadan <b>önce</b> "
        "başlatılmıştı. Windows'ta her program açıldığı andaki ortam değişkenlerinin bir "
        "kopyasını alıyor; sonradan eklenen JAVA_HOME ve PATH'e eklenen JDK klasörü, zaten açık "
        "olan bu oturuma yansımıyor. Maven önce JAVA_HOME'a bakıyor, o boşsa PATH'te "
        "<i>java.exe</i> arıyor; <b>ikisini de bulamayınca</b> bu hatayı veriyor. Kontrol "
        "ettiğimde değişkenin sistemde tanımlı olduğunu ama oturumda boş olduğunu gördüm:"))
    s.append(kod("""
--- surecteki JAVA_HOME: []
--- sistemdeki JAVA_HOME: [C:\\Program Files\\Eclipse Adoptium\\jdk-21.0.13.10002-hotspot\\]
"""))
    s.append(P(
        "Hatanın ekran görüntüsünü o anda almadığım için sonradan aldım. "
        "Aynı durumu yeni bir Komut İstemi penceresinde, JAVA_HOME'u boşaltıp PATH'ten JDK "
        "klasörünü çıkararak yeniden oluşturdum ve aynı hatayı aldım. (Sadece JAVA_HOME'u "
        "boşaltmak yetmiyor; PATH'te Java olduğu sürece Maven onu kullanıp çalışıyor.)"))
    s += ekran("hata2_java_home_tanimsiz.png",
               "Şekil 4.2 - JAVA_HOME ve PATH'te Java yokken Maven Wrapper'ın verdiği hata", 15 * cm)
    s.append(P(
        "<b>Çözüm:</b> Terminali kapatıp yeniden açmak da işe yarardı. Ben değişkeni sistemdeki "
        "değerden oturuma şu komutla yeniden yükledim:"))
    s.append(kod("""
$env:JAVA_HOME = [Environment]::GetEnvironmentVariable('JAVA_HOME','Machine')
"""))
    s.append(P(
        "Komutu tekrar çalıştırdığımda derleme başarıyla tamamlandı. Buradan çıkardığım "
        "ders: Ortam değişkenini değiştirdikten sonra açık olan terminalleri ve IDE'leri "
        "yeniden başlatmak gerekiyor."))

    s.append(P("Hata 3: \"'mvnw.cmd' is not recognized as an internal or external command\"", "h2"))
    s.append(P(
        "<b>Ne oldu:</b> Uygulamayı ayrı bir Komut İstemi penceresinde <i>mvnw.cmd "
        "spring-boot:run</i> komutuyla başlatmak istedim. Dosya klasörde olmasına rağmen komut "
        "bulunamadı (Şekil 4.3). Aynı anda bir de Windows Güvenlik Duvarı uyarısı çıktı "
        "(bkz. Hata 4)."))
    s += ekran("hata2_mvnw_taninmadi_ve_guvenlik_duvari.png",
               "Şekil 4.3 - mvnw.cmd'nin tanınmaması ve güvenlik duvarı uyarısı", 15 * cm)
    s.append(P(
        "<b>Çözüme nasıl ulaştım:</b> İlk tahminim, klasör yolundaki Türkçe karakterin "
        "(EmirhanÖz) ve pencerede açtığım UTF-8 kod sayfasının (chcp 65001) soruna yol açtığıydı. "
        "Komutu kod sayfasını değiştirmeden tekrar denediğimde hata devam etti, yani bu tahmin "
        "yanlıştı. Sonra <i>dir /b mvnw*</i> ile dosyanın gerçekten klasörde olduğunu doğruladım "
        "ve ortam değişkenlerine baktım. Komutların çalıştığı oturumda "
        "<b>NoDefaultCurrentDirectoryInExePath=1</b> değişkeninin tanımlı olduğunu gördüm."))
    s.append(P(
        "<b>Sebebi:</b> Bu değişken tanımlıyken CMD, içinde bulunulan klasördeki programları "
        "kendiliğinden aramıyor (güvenlik amaçlı bir Windows özelliği). Değişken benim kullanıcı "
        "ya da sistem ayarlarımda yoktu; kullandığım terminal oturumundan geliyordu ve oradan "
        "açılan CMD penceresine de aktarılmıştı. Başlat menüsünden normal açılan bir CMD "
        "penceresinde bu değişken tanımlı değil. PowerShell ise varsayılan olarak her zaman bu "
        "şekilde davranıyor; bu yüzden PowerShell'de başına <i>.\\</i> koymadan <i>mvnw.cmd</i> "
        "yazmak çok sık yapılan bir hata."))
    s.append(P(
        "<b>Çözüm:</b> Komutu, bulunduğum klasörü açıkça belirterek <b>.\\mvnw.cmd "
        "spring-boot:run</b> şeklinde yazdım ve uygulama sorunsuz başladı."))

    s.append(P("Hata 4: Windows Defender Güvenlik Duvarı uyarısı", "h2"))
    s.append(P(
        "<b>Ne oldu:</b> Uygulama 8080 portunu ilk kez açtığında \"Windows Defender Güvenlik "
        "Duvarı bu uygulamanın bazı özelliklerini engelledi - OpenJDK Platform binary\" "
        "penceresi çıktı (Şekil 4.3)."))
    s.append(P(
        "<b>Sebebi ve çözümü:</b> Bu aslında bir hata değil; Java ilk kez bir ağ portunu "
        "dinlemeye başladığında Windows bunu soruyor. Uygulamaya sadece kendi bilgisayarımdan "
        "(localhost) eriştiğim için dış ağlara izin vermem gerekmiyordu; pencereyi <b>İptal</b> "
        "ile kapattığımda da http://localhost:8080 çalışmaya devam etti. Uygulamaya ağdaki başka "
        "bir cihazdan erişmek gerekirse sadece <i>Özel ağlar</i> seçilerek izin verilmeli; "
        "<i>Ortak ağlar</i> seçeneği güvenlik açısından önerilmiyor."))

    s.append(P("Hata 5: IntelliJ'de \"Cannot resolve symbol 'springframework'\"", "h2"))
    s.append(P(
        "<b>Ne oldu:</b> Projeyi IntelliJ IDEA'da açtığımda Controller sınıfındaki bütün Spring "
        "ve Jakarta importları kırmızıya döndü: <i>Cannot resolve symbol 'jakarta'</i>, "
        "<i>'springframework'</i>, <i>'RestController'</i>, <i>'GetMapping'</i> vb. Oysa aynı "
        "proje komut satırında <i>.\\mvnw.cmd test</i> ile hatasız derleniyor ve testleri "
        "geçiyordu. Buradan sorunun kodda değil, IntelliJ'nin bağımlılıkları yüklemesinde "
        "olduğunu anladım."))
    s += ekran("hata5_intellij_cannot_resolve.png",
               "Şekil 4.4 - IntelliJ'nin Spring sınıflarını tanıyamaması", 9 * cm)
    s.append(P(
        "Maven projesini yeniden yüklemeyi (Reload) denediğimde IntelliJ'nin Maven çıktısında, "
        "Maven'ın iç bileşenlerinin (<i>DefaultArtifactFactory</i>, <i>ArtifactHandlerManager</i>, "
        "<i>DefaultPlexusContainer</i>) oluşturulamadığını söyleyen bir bağımlılık enjeksiyonu "
        "(Guice) hatası gördüm:"))
    s += ekran("hata5_guice_hatasi.png", "Şekil 4.5 - IntelliJ Maven içe aktarma hatası", 15 * cm)
    s.append(P(
        "<b>Sebebi:</b> Projede Maven Wrapper (<i>.mvn/wrapper</i>) olduğu için IntelliJ, "
        "<i>Maven home path</i> ayarını otomatik olarak <b>\"Use Maven wrapper\"</b> yapmıştı "
        "(.idea/workspace.xml: <i>mavenHomeTypeForPersistence = WRAPPER</i>). Wrapper ise Maven "
        "<b>3.10.2</b> sürümünü kullanıyor. IntelliJ projeyi içe aktarırken kendi Maven "
        "entegrasyonunu bu Maven sürümünün içinde çalıştırıyor ve hatada geçen iç bileşenler "
        "yüklenemedi. Komut satırında IntelliJ araya girmediği için orada bir sorun çıkmadı. "
        "Bu da IntelliJ 2025.2'nin Maven entegrasyonu ile Maven 3.10 arasında bir uyumsuzluk "
        "olduğunu gösteriyor."))
    s.append(P(
        "<b>Çözüm:</b> <i>File → Settings → Build, Execution, Deployment → Build Tools → "
        "Maven</i> ekranında <b>Maven home path</b> değerini \"Use Maven wrapper\" yerine "
        "IntelliJ ile birlikte gelen <b>\"Bundled (Maven 3)\"</b> yaptım ve Maven panelindeki "
        "<i>Reload All Maven Projects</i> butonuna bastım. Bağımlılıklar yüklendi ve kırmızı "
        "hatalar kayboldu. Komut satırındaki <i>.\\mvnw.cmd</i> bu ayardan etkilenmiyor, "
        "wrapper'ı kullanmaya devam ediyor."))
    s += ekran("hata5_maven_home_ayari.png",
               "Şekil 4.6 - Maven home path: Bundled (Maven 3) seçimi", 13 * cm)
    s.append(P("Controller sınıfının çözümden sonraki hatasız hâli Şekil 2.9'da görülüyor."))

    s.append(P("Sık karşılaşılan diğer iki kurulum hatası", "h2"))
    s.append(P(
        "Aşağıdaki iki hatayı ben yaşamadım; ancak Spring Boot kurulumunda çok sık "
        "görüldükleri için çözümleriyle birlikte ekledim."))
    s.append(P(
        "<b>a) \"Port 8080 was already in use\":</b> Uygulama ikinci kez başlatıldığında ya da "
        "8080 portunu başka bir program kullanırken ortaya çıkıyor; Tomcat başlayamıyor. "
        "<b>Çözüm:</b> Önceki çalışan uygulamayı durdurmak (IntelliJ'de kırmızı ■) ya da "
        "<i>netstat -ano | findstr :8080</i> ile portu kullanan işlemi bulup kapatmak gerekiyor. "
        "Diğer bir yol, application.properties'e <i>server.port=8081</i> yazıp portu değiştirmek."))
    s.append(P(
        "<b>b) \"release version 21 not supported\" / \"invalid target release\":</b> "
        "pom.xml'de <i>java.version</i> 21 iken IntelliJ ya da Maven daha eski bir JDK (ör. 17 "
        "veya 8) ile çalıştığında görülüyor. <b>Çözüm:</b> IntelliJ'de <i>File → Project "
        "Structure → SDK</i> ve <i>Settings → Build Tools → Maven → Runner → JRE</i> ayarlarını "
        "JDK 21 yapmak; komut satırında da JAVA_HOME'un JDK 21'i gösterdiğini kontrol etmek."))
    return s


# ---------- 5. Soru ----------
def soru5():
    s = [PageBreak(), P("5. Bağımlılık (Dependency) Yönetimi", "h1")]
    s.append(P("5.1 Bağımlılık nedir?", "h2"))
    s.append(P(
        "Bağımlılık (dependency), bir yazılımın çalışmak için ihtiyaç duyduğu ve başkaları "
        "tarafından yazılmış dış kütüphane demek. Örneğin bu projede JSON dönüşümünü Jackson, "
        "veritabanı işlemlerini Hibernate, HTTP sunucusunu da Tomcat yapıyor; bunları sıfırdan "
        "yazmak yerine hazır kütüphane olarak projeye ekledim. Bir kütüphanenin de kendi "
        "bağımlılıkları olabiliyor; bunlara <b>geçişli (transitive) bağımlılık</b> deniyor."))
    s.append(P(
        "Bağımlılıkları elle yönetmek, yani jar dosyalarını tek tek indirip projeye kopyalamak "
        "oldukça zahmetli: Doğru sürümü bulmak, geçişli bağımlılıkları takip etmek ve sürüm "
        "çakışmalarını (ör. iki kütüphanenin aynı kütüphanenin farklı sürümlerini istemesi) "
        "çözmek gerekiyor. <b>Maven</b> bu işi otomatikleştiriyor: pom.xml'e yazdığım bağımlılığı "
        "Maven Central deposundan indiriyor, geçişli bağımlılıklarını da çözüyor ve bilgisayarda "
        "<i>~/.m2/repository</i> klasöründe saklıyor."))

    s.append(P("5.2 Spring Boot ekosistemindeki önemi", "h2"))
    s += maddeler([
        "<b>Starter bağımlılıkları:</b> Bir özellik için gereken bütün kütüphaneleri tek pakette "
        "topluyor. Örneğin <i>spring-boot-starter-webmvc</i> tek satırla Spring MVC, Jackson ve "
        "gömülü Tomcat'i getiriyor.",
        "<b>Sürüm yönetimi (BOM):</b> <i>spring-boot-starter-parent</i>, yüzlerce kütüphanenin "
        "birbiriyle test edilmiş uyumlu sürümlerini tanımlıyor. Bu yüzden pom.xml'deki "
        "bağımlılıklara <i>version</i> yazmadım.",
        "<b>Otomatik yapılandırma:</b> Spring Boot, sınıf yolunda (classpath) hangi kütüphanelerin "
        "olduğuna bakarak ayarları yapıyor. Projeye H2'yi eklediğim için DataSource, Hibernate'i "
        "eklediğim için EntityManagerFactory, Tomcat geldiği için de web sunucusu otomatik "
        "oluşturuldu. Yani bağımlılıklar sadece kodu değil, uygulamanın nasıl davrandığını da "
        "belirliyor.",
    ])

    s.append(P("5.3 Projede kullandığım bağımlılıklar", "h2"))
    s.append(tablo([
        ["Bağımlılık (artifactId)", "Kapsam", "Projede ne işe yaradı"],
        ["spring-boot-starter-webmvc", "compile",
         "REST Controller, JSON dönüşümü (Jackson 3), gömülü Tomcat 11, static/index.html sunumu"],
        ["spring-boot-starter-data-jpa", "compile",
         "JpaRepository, Hibernate 7 ORM, HikariCP bağlantı havuzu, @Transactional"],
        ["spring-boot-starter-validation", "compile",
         "@NotBlank, @Size, @Min, @Max ile form verisinin doğrulanması (Hibernate Validator)"],
        ["h2", "runtime", "Gömülü H2 veritabanı motoru (dosya modunda)"],
        ["spring-boot-h2console", "compile",
         "/h2-console web arayüzü (Spring Boot 4'te ayrı modül olarak geldi)"],
        ["spring-boot-starter-*-test", "test",
         "JUnit 5 ve Spring test araçları; yalnızca testlerde kullanılır, JAR'a girmez"],
    ], [5 * cm, 1.8 * cm, 9.2 * cm]))
    s.append(Spacer(1, 8))
    s.append(P(
        "<b>Kapsam (scope):</b> <i>compile</i> bağımlılıklar hem derlemede hem çalışma anında "
        "kullanılıyor. <i>runtime</i> olan h2'yi kodda doğrudan kullanmıyorum, sadece çalışma "
        "anında gerekiyor. <i>test</i> bağımlılıkları da yalnızca testlerde kullanılıyor."))

    s.append(P("5.4 Bağımlılıkları projeye nasıl ekledim?", "h2"))
    s.append(P(
        "<b>Aşama 1 - Seçim:</b> Spring Initializr'da <i>ADD DEPENDENCIES</i> butonuyla açılan "
        "pencerede arama yaparak Spring Web, Spring Data JPA, H2 Database ve Validation'ı seçtim."))
    s += ekran("21_initializr_bagimlilik_ekleme.png",
               "Şekil 5.1 - Spring Initializr'da bağımlılık arama ve ekleme")
    s.append(P(
        "<b>Aşama 2 - pom.xml:</b> Initializr, seçtiğim bağımlılıkları pom.xml'in "
        "<i>&lt;dependencies&gt;</i> bölümüne yazdı. Sürüm bilgisi parent'tan geldiği için "
        "sürüm yazılmadı:"))
    s.append(kod("""
<dependencies>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-webmvc</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-data-jpa</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-validation</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-h2console</artifactId>
    </dependency>
    <dependency>
        <groupId>com.h2database</groupId>
        <artifactId>h2</artifactId>
        <scope>runtime</scope>
    </dependency>
    ... (test bağımlılıkları)
</dependencies>
"""))
    s += ekran("22_pom_dependencies.png", "Şekil 5.2 - IntelliJ'de pom.xml bağımlılıkları", 14 * cm)
    s.append(P(
        "<b>Aşama 3 - İndirme:</b> Projeyi IntelliJ'de açtığımda (ya da <i>.\\mvnw.cmd "
        "compile</i> komutunu çalıştırdığımda) Maven bu bağımlılıkları ve geçişli "
        "bağımlılıklarını Maven Central'dan indirdi. İleride yeni bir bağımlılık eklemek "
        "istersem pom.xml'e bir <i>&lt;dependency&gt;</i> bloğu yazıp IntelliJ'deki Maven "
        "panelinde <i>Reload</i> butonuna basmam yeterli."))
    s += ekran("23_maven_paneli.png",
               "Şekil 5.3 - IntelliJ Maven paneli: sürümleri spring-boot-starter-parent tarafından "
               "belirlenen bağımlılıklar (4.2.0, h2 2.5.252)", 12 * cm)
    s.append(P(
        "<b>Aşama 4 - Doğrulama:</b> <i>.\\mvnw.cmd dependency:tree</i> komutuyla baktığımda, "
        "pom.xml'e yazdığım 5 çalışma zamanı bağımlılığının arkasından <b>60'tan fazla</b> "
        "kütüphanenin geldiğini gördüm. Çıktının <i>spring-boot-starter-webmvc</i> kısmı "
        "(olduğu gibi):"))
    agac = open(os.path.join(KOK, "rapor", "hata_loglari", "dependency_tree.txt"),
                encoding="utf-8").read().splitlines()
    bas = next(i for i, l in enumerate(agac) if "spring-boot-starter-webmvc" in l)
    s.append(kod("\n".join(agac[bas:])))

    s.append(P("5.5 Starter bağımlılıkları olmasaydı ne yapardık?", "h2"))
    s.append(P(
        "Starter'lar olmasaydı, bu projedeki her kütüphaneyi <b>uyumlu sürümleriyle tek tek</b> "
        "pom.xml'e yazmam gerekirdi. Sadece web kısmı için bile şöyle bir liste çıkıyor:"))
    s.append(kod("""
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-webmvc</artifactId>
    <version>7.1.0</version>
</dependency>
<dependency>
    <groupId>tools.jackson.core</groupId>
    <artifactId>jackson-databind</artifactId>
    <version>3.1.8</version>       <!-- Spring 7 ile uyumlu sürüm elle bulunmalı -->
</dependency>
<dependency>
    <groupId>org.apache.tomcat.embed</groupId>
    <artifactId>tomcat-embed-core</artifactId>
    <version>11.0.27</version>
</dependency>
<!-- + spring-data-jpa, hibernate-core, HikariCP, spring-orm, spring-tx,
     hibernate-validator, jakarta.validation-api, logback, h2 ... -->
"""))
    s.append(P(
        "Sürümlerden birini yanlış seçmek, çalışma anında <i>NoSuchMethodError</i> veya "
        "<i>ClassNotFoundException</i> gibi bulması zor hatalara yol açar. Üstelik Spring Boot'un "
        "otomatik yapılandırdığı her şeyi Java yapılandırma sınıflarıyla elle tanımlamam "
        "gerekirdi:"))
    s.append(kod("""
@Configuration
@EnableWebMvc
@EnableJpaRepositories("com.emirhan.rpgkarakter.repository")
@EnableTransactionManagement
@ComponentScan("com.emirhan.rpgkarakter")
public class UygulamaConfig {

    @Bean
    public DataSource dataSource() {
        HikariDataSource ds = new HikariDataSource();
        ds.setJdbcUrl("jdbc:h2:file:./data/rpgdb");
        ds.setUsername("sa");
        return ds;
    }

    @Bean
    public LocalContainerEntityManagerFactoryBean entityManagerFactory(DataSource ds) {
        var emf = new LocalContainerEntityManagerFactoryBean();
        emf.setDataSource(ds);
        emf.setPackagesToScan("com.emirhan.rpgkarakter.model");
        emf.setJpaVendorAdapter(new HibernateJpaVendorAdapter());
        emf.getJpaPropertyMap().put("hibernate.hbm2ddl.auto", "update");
        return emf;
    }

    @Bean
    public PlatformTransactionManager transactionManager(EntityManagerFactory emf) {
        return new JpaTransactionManager(emf);
    }
}
"""))
    s.append(P(
        "<b>Sunucu yapılandırması:</b> Gömülü Tomcat olmasaydı iki yolum vardı. (1) Ayrı bir "
        "Apache Tomcat sunucusu indirip kurmak, projeyi <i>&lt;packaging&gt;war&lt;/packaging&gt;</i> "
        "olarak paketlemek, <i>DispatcherServlet</i>'i bir <i>WebApplicationInitializer</i> sınıfıyla "
        "(ya da web.xml ile) tanımlamak ve oluşan WAR dosyasını Tomcat'in <i>webapps</i> klasörüne "
        "kopyalayarak (deploy) çalıştırmak. (2) tomcat-embed-core'u ekleyip <i>main</i> metodunda "
        "bir Tomcat nesnesi oluşturmak, portu ayarlamak, DispatcherServlet'i elle kaydetmek ve "
        "sunucuyu kodla başlatmak. Spring Boot'ta bunların hiçbirine gerek kalmadı; tek bir "
        "starter ve <i>server.port=8080</i> satırı yetti."))
    return s


# ---------- 6. Soru ----------
def soru6():
    s = [PageBreak(), P("6. Uygulama Geliştirme: RPG Karakter Oluşturucu", "h1")]
    s.append(P(
        "Geliştirdiğim uygulama, rol yapma oyunları (RPG) için karakter oluşturan ve bu "
        "karakterleri <b>gömülü H2 veritabanına</b> kaydeden bir Spring Boot uygulaması. "
        "Kullanıcı sadece karakterin adını, sınıfını (Savaşçı, Büyücü, Okçu) ve seviyesini (1-10) "
        "seçiyor; can, saldırı, savunma ve güç puanını sunucu iş kurallarına göre hesaplıyor. "
        "H2'yi dosya modunda çalıştırdığım için veriler uygulama kapatılıp açıldığında "
        "kaybolmuyor."))
    s.append(P("6.1 Özellikler ve REST API", "h2"))
    s.append(tablo([
        ["Metot", "Adres", "İşlev", "Cevap"],
        ["GET", "/api/karakterler", "Tüm karakterleri güç puanına göre sıralı listeler", "200"],
        ["GET", "/api/karakterler?sinif=OKCU", "Sınıfa göre filtreler", "200"],
        ["GET", "/api/karakterler/{id}", "Tek karakteri getirir", "200 / 404"],
        ["POST", "/api/karakterler", "Yeni karakter oluşturur ve kaydeder", "201 / 400 / 409"],
        ["DELETE", "/api/karakterler/{id}", "Karakteri siler", "204 / 404"],
        ["GET", "/api/siniflar", "Sınıf listesi ve temel değerleri", "200"],
        ["GET", "/h2-console", "Veritabanı yönetim arayüzü", "-"],
    ], [1.6 * cm, 5.2 * cm, 7.2 * cm, 2 * cm]))

    s.append(P("6.2 Kod açıklamaları", "h2"))
    s.append(P(
        "<b>Model - KarakterSinifi (enum):</b> Her sınıfın 1. seviyedeki temel değerlerini ve "
        "seviye başına artışlarını burada tanımladım (sırasıyla: görünen ad, açıklama, can, "
        "saldırı, savunma, seviye başına can, saldırı ve savunma artışı). Yeni bir sınıf eklemek "
        "istersem tek satır yazmam yeterli."))
    s.append(kod("""
SAVASCI("Savaşçı", "Yüksek can ve savunma, yakın dövüş ustası", 120, 14, 12, 15, 3, 3),
BUYUCU("Büyücü",  "Düşük can, çok yüksek büyü saldırısı",        70, 20,  5,  8, 5, 1),
OKCU("Okçu",      "Dengeli, uzaktan isabetli saldırı",           90, 16,  8, 10, 4, 2);
"""))
    s.append(P(
        "<b>Model - Karakter (Entity):</b> <i>@Entity</i> ile işaretlediğim bu sınıf KARAKTER "
        "tablosuna karşılık geliyor. <i>@Id</i> ve <i>@GeneratedValue</i> birincil anahtarın "
        "otomatik artmasını, <i>@Enumerated(EnumType.STRING)</i> sınıfın veritabanında \"SAVASCI\" "
        "gibi okunabilir bir metin olarak saklanmasını, <i>@PrePersist</i> de kayıt anında "
        "oluşturma tarihinin atanmasını sağlıyor. Stat alanlarına bilerek setter yazmadım; bu "
        "değerler sadece Service'in çağırdığı <i>statlariAta()</i> metoduyla değişebiliyor."))
    s.append(kod("""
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

    @PrePersist
    void kaydetmedenOnce() { this.olusturmaTarihi = LocalDateTime.now().withNano(0); }

    // ... constructor'lar, getter'lar ve statlariAta() metodu
}
"""))
    s.append(P(
        "<b>DTO - KarakterIstegi:</b> Formdan gelen veriyi taşıyan bir Java <i>record</i>'u. "
        "Doğrulama kurallarını anotasyonlarla yazdım; kurallara uymayan bir istek Controller "
        "metoduna hiç ulaşmadan reddediliyor."))
    s.append(kod("""
public record KarakterIstegi(
    @NotBlank(message = "Karakter adı boş olamaz")
    @Size(min = 2, max = 20, message = "Karakter adı 2-20 karakter olmalı")
    String ad,
    @NotNull(message = "Bir sınıf seçmelisiniz")
    KarakterSinifi sinif,
    @Min(value = 1, message = "Seviye en az 1 olabilir")
    @Max(value = 10, message = "Seviye en fazla 10 olabilir")
    int seviye
) { }
"""))
    s.append(P(
        "<b>Repository - KarakterRepository:</b> Sadece bir arayüz (interface). Spring Data JPA "
        "metot adlarını çözümleyip SQL sorgularını kendisi üretiyor. Örneğin "
        "<i>findBySinifOrderByGucPuaniDesc</i> metodu "
        "<i>SELECT ... WHERE sinif = ? ORDER BY guc_puani DESC</i> sorgusuna dönüşüyor."))
    s.append(kod("""
public interface KarakterRepository extends JpaRepository<Karakter, Long> {
    List<Karakter> findAllByOrderByGucPuaniDesc();
    List<Karakter> findBySinifOrderByGucPuaniDesc(KarakterSinifi sinif);
    boolean existsByAdIgnoreCase(String ad);
}
"""))
    s.append(P(
        "<b>Service - KarakterService:</b> Uygulamanın iş mantığı burada. Önce aynı isimde bir "
        "karakter olup olmadığını kontrol ediyorum (varsa 409 hatası dönüyor), sonra stat "
        "değerlerini şu formülle hesaplıyorum: <i>stat = temel değer + (seviye - 1) × seviye "
        "başına artış</i>, <i>güç puanı = can / 2 + saldırı × 3 + savunma × 2</i>. "
        "<i>@Transactional</i> işlemin bir bütün olarak yapılmasını sağlıyor."))
    s.append(kod("""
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
    int can     = s.getTemelCan()     + artis * s.getSeviyeBasinaCan();
    int saldiri = s.getTemelSaldiri() + artis * s.getSeviyeBasinaSaldiri();
    int savunma = s.getTemelSavunma() + artis * s.getSeviyeBasinaSavunma();
    int guc = can / 2 + saldiri * 3 + savunma * 2;
    k.statlariAta(can, saldiri, savunma, guc);
}
"""))
    s.append(P(
        "Bir örnekle göstereyim: 7. seviye bir Savaşçı için artış 6. Can = 120 + 6×15 = <b>210</b>, "
        "Saldırı = 14 + 6×3 = <b>32</b>, Savunma = 12 + 6×3 = <b>30</b>, Güç = 105 + 96 + 60 = "
        "<b>261</b>. Bu değerler Şekil 6.4'teki \"Emirhan\" kartıyla birebir aynı."))
    s.append(P(
        "<b>Controller - KarakterController:</b> <i>@RestController</i> sınıfın JSON "
        "döndürdüğünü, <i>@RequestMapping(\"/api\")</i> de ortak adresi belirtiyor. "
        "<i>@Valid @RequestBody</i> gelen JSON'u KarakterIstegi'ne çevirip doğruluyor; "
        "<i>@ResponseStatus(CREATED)</i> da başarılı bir kayıtta 201 kodunu döndürüyor."))
    s.append(kod("""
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

    @PostMapping("/karakterler")
    @ResponseStatus(HttpStatus.CREATED)
    public Karakter olustur(@Valid @RequestBody KarakterIstegi istek) {
        return service.olustur(istek);
    }

    @DeleteMapping("/karakterler/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void sil(@PathVariable Long id) { service.sil(id); }

    // ... GET /karakterler/{id} (getir) ve GET /siniflar uç noktaları
}
"""))
    s.append(P(
        "<b>Hata yönetimi - GlobalHataYonetici:</b> <i>@RestControllerAdvice</i> sayesinde "
        "uygulamanın herhangi bir yerinde oluşan hataları tek bir noktada yakalayıp anlaşılır bir "
        "JSON mesajına çeviriyorum: doğrulama hataları 400, bulunamayan karakter 404, tekrar eden "
        "isim de 409 koduyla dönüyor."))
    s.append(P(
        "<b>Arayüz - index.html:</b> Arayüzü saf HTML, CSS ve JavaScript ile yazdım. "
        "JavaScript'in <i>fetch()</i> fonksiyonu REST API'ye istek atıyor ve gelen JSON'u "
        "karakter kartlarına dönüştürüyor. Sunucudan gelen hata mesajları da formun altında "
        "görünüyor."))
    s.append(P(
        "<b>Testler:</b> <i>KarakterServiceTest</i> stat formülünü birim testiyle doğruluyor; "
        "<i>RpgKarakterApplicationTests</i> de uygulamanın hatasız ayağa kalktığını kontrol "
        "ediyor. Testlerin gerçek veriyi bozmaması için bellek içi (in-memory) H2 kullandım. "
        "<i>.\\mvnw.cmd package</i> sonucu: <b>Tests run: 3, Failures: 0, Errors: 0 - "
        "BUILD SUCCESS</b>."))

    s.append(P("6.3 Çalışan uygulamanın ekran görüntüleri", "h2"))
    s += ekran("24_arayuz_bos.png", "Şekil 6.1 - http://localhost:8080 - arayüzün ilk (boş) hâli")
    s += ekran("27b_dogrulama_hatasi.png",
               "Şekil 6.2 - Boş formu gönderdiğimde sunucunun döndürdüğü doğrulama hataları (400)")
    s += ekran("25_form_dolu.png",
               "Şekil 6.3 - Formun doldurulmuş hâli: Emirhan, Savaşçı, seviye 7 "
               "(alttaki kırmızı mesaj bir önceki boş gönderimden kaldı)")
    s += ekran("26_ilk_karakter_kaydedildi.png",
               "Şekil 6.4 - İlk karakter kaydedildi; statları sunucu hesapladı")
    s += ekran("27_dort_karakter_listesi.png",
               "Şekil 6.5 - Dört karakter güç puanına göre sıralı listeleniyor")
    s += ekran("27c_ayni_isim_hatasi.png",
               "Şekil 6.6 - Aynı isimle (büyük/küçük harf farklı) kayıt denemesi: 409 hatası")
    s += ekran("27d_filtre_savasci.png", "Şekil 6.7 - Sınıfa göre filtreleme (sadece Savaşçılar)")
    s.append(P(
        "REST API'yi tarayıcıdan da test ettim. <i>/api/karakterler</i> adresi kayıtları JSON "
        "olarak döndürüyor:"))
    s += ekran("28_rest_json_cikti.png", "Şekil 6.8 - GET /api/karakterler JSON çıktısı")
    s.append(P("<i>/api/siniflar</i> adresi de her sınıfın temel değerlerini döndürüyor:"))
    s += ekran("28b_rest_siniflar.png", "Şekil 6.9 - GET /api/siniflar JSON çıktısı")
    s.append(P(
        "Verilerin gerçekten veritabanına yazıldığını görmek için H2 Console'u kullandım. JDBC URL "
        "olarak <i>jdbc:h2:file:./data/rpgdb</i>, kullanıcı adı olarak <i>sa</i> girip bir SQL "
        "sorgusu çalıştırdım:"))
    s += ekran("29_h2_console_giris.png", "Şekil 6.10 - H2 Console giriş ekranı")
    s += ekran("30_h2_select_sonucu.png",
               "Şekil 6.11 - SELECT * FROM KARAKTER sorgusunun sonucu")
    s.append(P(
        "Son olarak uygulamayı tamamen durdurup yeniden başlattım. Kayıtların "
        "<i>data/rpgdb.mv.db</i> dosyasından okunup aynen geri geldiğini gördüm; yani <b>veriler "
        "kalıcı olarak saklanıyor</b>:"))
    s += ekran("31_yeniden_baslatma_sonrasi.png",
               "Şekil 6.12 - Uygulamayı yeniden başlattıktan sonra kayıtlar korunuyor")
    return s


def kaynak_kod():
    return [
        PageBreak(),
        P("Kaynak Kodları", "h1"),
        P("Uygulamanın bütün kaynak kodları aşağıdaki herkese açık GitHub deposunda:"),
        P(f"<b>{GITHUB_LINK}</b>"),
        P("Çalıştırmak için depoyu klonlayıp proje klasöründe <i>.\\mvnw.cmd "
          "spring-boot:run</i> komutunu çalıştırmak (JDK 21 gerekiyor) ve tarayıcıda "
          "http://localhost:8080 adresini açmak yeterli."),
    ]


GITHUB_LINK = "https://github.com/Emirhan-Ozz/Rpg-Karakter"


def main():
    doc = SimpleDocTemplate(CIKTI, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=2 * cm, bottomMargin=2 * cm,
                            title="Spring Boot Raporu - 20252425222 Emirhan Öz",
                            author="Emirhan Öz")
    hikaye = kapak() + soru1() + soru2() + soru3() + soru4() + soru5() + soru6() + kaynak_kod()
    doc.build(hikaye, onFirstPage=lambda c, d: None, onLaterPages=sayfa_altligi)
    print("Oluşturuldu:", CIKTI)
    if "KULLANICI_ADI" in GITHUB_LINK:
        print("UYARI: GitHub linki henüz girilmedi.")
    if EKSIKLER:
        print(f"UYARI: {len(EKSIKLER)} ekran görüntüsü eksik, rapor TESLİME HAZIR DEĞİL:")
        for e in EKSIKLER:
            print("   -", e)


if __name__ == "__main__":
    main()
