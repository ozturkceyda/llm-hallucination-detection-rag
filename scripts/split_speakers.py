"""report/konusma_metni.md dosyasını konuşmacılara göre ayrı dosyalara böler.

Çıktı: report/konusma_<isim>.md (Ceyda, Kübra, Neva, Hilal). Her dosyada kişinin slaytları, süresi, ne zaman
başlayacağı (önceki konuşmacının son cümlesi), aynen söylenecek cümleler ve kendi bölümüyle ilgili olası sorular var.
Konuşma metni değişirse yeniden çalıştırın, sonra scripts/make_study_docs.py ile Word/PDF üretin.
"""
from __future__ import annotations

import re
from pathlib import Path

REPORT = Path(__file__).resolve().parents[1] / "report"

PEOPLE = {
    "Ceyda": ("Ceyda Öztürk", "ceyda"),
    "Kübra": ("Kübra Nur Sülük", "kubra"),
    "Neva": ("Neva Şahin", "neva"),
    "Hilal": ("Hilal Kurt", "hilal"),
}

EXTRA = {
    "Ceyda": "Demo sırasında (slayt 11) bilgisayarı sen kullanıyorsun: Hilal soruyu söyleyince soruyu kutuya yapıştır ve "
             "**\"Cevapla ve doğrula\"** düğmesine bas. Sonuç gelince yeşil iddiaları ve bir iddianın altındaki Wikipedia "
             "kaynağını fareyle göster. Sorular kısmında soruyu kimin cevaplayacağı belli değilse sen yönlendir.",
    "Kübra": "",
    "Neva": "Sayıları yavaş ve net söyle. Sınıf en çok senin bölümündeki sayıları hatırlayacak.",
    "Hilal": "Demoda bilgisayarı Ceyda kullanıyor, sen anlatıyorsun. Cevap gelene kadar susma: ajan adımlarını anlat. "
             "Demo bozulursa panik yok: \"Bu, gerçek bir çalıştırmanın ekranı\" deyip slayttaki ekran görüntüsünü göster "
             "ve slayt 12'ye geç.",
}

QUESTIONS = {
    "Ceyda": [
        ("Halüsinasyon tam olarak nedir?",
         "Modelin doğru gibi görünen ama yanlış ya da kaynakta olmayan bilgi üretmesi. İki türü var: gerçeklerle çelişmesi "
         "ve verilen kaynakla çelişmesi."),
        ("Modeller neden halüsinasyon üretiyor?",
         "Model bilgiyi bir ansiklopediden okumuyor, en olası kelimeleri tahmin ediyor. Bilmediği konuda boş bırakmak "
         "yerine akıcı bir şey yazıyor; eğitim verisinde yanlış inanç çok geçiyorsa onu tekrarlıyor."),
        ("Literatürdeki çalışmalardan farkınız ne?",
         "Çoğu çalışma tek bir alana odaklanıyor. Projemizde M3 ajanı üçünü tek akışta birleştiriyor: kaynağı arıyor, "
         "cevabı iddia iddia kontrol ediyor ve kanıtsız kısmı düzeltiyor. Bunu aynı koşullarda M1 ve M2 ile karşılaştırdık."),
        ("Tespit ile azaltma farkı ne?",
         "Tespit, yanlışı bulmak (duman dedektörü). Azaltma, yanlışın oluşmasını önlemek ya da düzeltmek. İkisini ayrı "
         "deneylerde ölçtük; M3 ikisini birlikte yapıyor."),
        ("M1 cevabı nereden alıyor? Groq nedir?",
         "M1 hiçbir kaynağa bakmıyor, modelin kendi hafızasından cevap veriyor. Model Alibaba'nın eğittiği Qwen; Groq ise "
         "bu hazır modeli kendi hızlı sunucularında çalıştıran bir şirket. Kodumuz soruyu API anahtarıyla Groq'a gönderiyor, "
         "cevabı geri alıyor. Modelin bilgisi eğitim verisinden geliyor ve belli bir tarihte donmuş; canlı arama yapmıyor."),
        ("Projenizi bir cümleyle anlatır mısınız?",
         "Üç sistemi aynı koşullarda karşılaştırdık; halüsinasyon yüzde 32'den yüzde 21'e indi ve doğrulama ajanımız "
         "halüsinasyonu en iyi yakalayan yöntem oldu."),
    ],
    "Kübra": [
        ("RAG ile ajanlı sistemin farkı ne?",
         "RAG tek adım: kaynak bul ve cevapla. M3'te cevap yazıldıktan sonra ayrı bir ajan onu iddia iddia kontrol "
         "ediyor, kanıt eksikse tekrar araştırıyor, hata varsa düzeltiyor."),
        ("Ajanlarınız gerçekten ajan mı?",
         "Evet. Araç kullanıyorlar (kendi arama cümlelerini yazıp arıyorlar) ve duruma göre karar veriyorlar: kabul, "
         "tekrar araştırma ya da düzeltme. Kontrollü bir akış seçtik, çünkü ölçülebilir ve tekrarlanabilir."),
        ("Neden üç sistemde aynı model?",
         "Adil karşılaştırma için. Farklı model kullansaydık farkın ajanlardan mı modelden mi geldiğini bilemezdik."),
        ("Neden HaluEval'i kullanmadınız?",
         "Sadece cevap uzunluğuna bakan bir kural yüzde 94,5 doğruluk verdi. Veri seti yanlı; orada yüksek skor anlamlı olmazdı."),
        ("Hakem model güvenilir mi?",
         "Üç önlem aldık: farklı model ailesi, kör puanlama ve resmî cevap anahtarı. Ayrıca bağımsız bir ölçümle "
         "karşılaştırdık. Tespit deneyinde ise insan etiketleri var."),
        ("Neden 100 soru? Neden Wikipedia?",
         "Ücretsiz servisin günlük sınırı yüzünden 100 soru. Wikipedia ücretsiz, geniş, bilimsel çalışmalarda standart ve "
         "TruthfulQA'nın kaynakları zaten Wikipedia."),
    ],
    "Neva": [
        ("Fark istatistiksel olarak anlamlı mı?",
         "Tespit tarafında evet, çok güçlü: p 0,0001'in altında. Cevap doğruluğunda M1 ile M3 farkı p = 0,07: kesin kanıt "
         "sınırının biraz üstünde ama tutarlı; M3, M1'in iki katından fazla soruda kazanıyor (21'e 10)."),
        ("M3 \"bilmiyorum\" diyerek mi doğruluk kazanıyor?",
         "Kısmen, saklamıyoruz: bilgilendiricilik yüzde 88'den 75'e düşüyor. Ama hem doğru hem bilgilendirici cevap sayısı "
         "aynı kalıyor (67, 65, 66). Yani azalan şey uydurmalar."),
        ("Ajan neden bu kadar iyi tespit ediyor?",
         "Kaynağa bakıyor ve cevabı küçük iddialara bölüp tek tek kontrol ediyor. Aynı model kaynaksız sorulunca F1 "
         "0,54'te kalıyor; fark yöntemden geliyor."),
        ("AUROC 0,85 ne demek?",
         "Halüsinasyonlu ve temiz cevabı ayırt etme gücü. 0,5 yazı tura, 1 mükemmel. Bir halüsinasyonlu, bir temiz cevapta "
         "ajanın halüsinasyonlu olandan daha çok şüphelenme ihtimali yaklaşık yüzde 85."),
        ("Düzeltme ajanı hiç zarar verdi mi?",
         "12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi, 2'sinde yanlışı doğruya çevirdi, 9'unda cevap sadeleşip "
         "doğru kaldı. Net etki olumlu ama küçük."),
        ("Ajan nerede zorlanıyor?",
         "Özetlerde (F1 0,52) ve kaynakta açıkça yazmayan makul çıkarımlarda. Eşiği hiç ayarlamadık, sabit 0,5 kullandık; "
         "ayarlansa daha iyi olurdu."),
    ],
    "Hilal": [
        ("Demo neden bu kadar yavaş?",
         "Model yavaş değil. Ücretsiz servisin dakikalık istek sınırı ve canlı Wikipedia araması bekletiyor. Deneyde "
         "ölçülen model süresi 2 saniyenin altında."),
        ("Wikipedia'da olmayan bir şey sorarsam?",
         "Sistem uydurmak yerine \"yeterli kanıt bulamadım\" der. Bilerek seçtiğimiz güvenli davranış."),
        ("Neden deneyler İngilizce?",
         "Veri setleri ve insan etiketleri İngilizce; Türkçe etiketli bir halüsinasyon veri seti yok. Demoda Türkçe soru "
         "İngilizceye çevrilip aynı sistem çalışıyor."),
        ("Ajanlar sadece 3 puan katıyor, buna değer mi?",
         "Asıl değer şeffaflık: her iddia kaynağıyla gösteriliyor, kullanıcı hangi cümleye güveneceğini görüyor. Tuzak "
         "sorularda da M3 önde (yüzde 71'e karşı 76). Yanlışın pahalı olduğu alanlarda değerli."),
        ("Sonuçları tekrar üretebilir miyim?",
         "Evet: sabit soru seçimi, kayıtlı Wikipedia sürümleri, sıcaklık 0, önbellekteki cevaplar ve GitHub'daki kod."),
        ("Sonraki adım ne olurdu?",
         "Daha çok soru, insan puanlayıcılar, farklı modeller, haber ve akademik kaynaklar ve Türkçe bir veri seti."),
    ],
}


def main() -> None:
    md = (REPORT / "konusma_metni.md").read_text(encoding="utf-8")
    parts = re.split(r"\n(?=## )", md)
    slides = []  # (no, başlık satırı, gövde, konuşmacı)
    for p in parts:
        m = re.match(r"## Slayt (\d+)\. (.+?) \((\w+)", p)
        if m:
            body = p.split("\n", 1)[1].strip().rstrip("-").strip()
            slides.append((int(m.group(1)), p.splitlines()[0][3:], body, m.group(3)))
    order = []
    for s in slides:
        if s[3] not in order:
            order.append(s[3])
    for name, (full, slug) in PEOPLE.items():
        mine = [s for s in slides if s[3] == name]
        first = mine[0][0]
        prev = [s for s in slides if s[0] == first - 1]
        if prev:
            cue_q = [l[1:].strip() for l in prev[0][2].splitlines() if l.startswith(">") and l[1:].strip()]
            cue = (f"Slayt {first - 1} bitince **{prev[0][3]}** şunu söyleyecek: *\"{cue_q[-1]}\"* "
                   f"Bu cümleden sonra sen başlıyorsun.")
        else:
            cue = "Sunumu sen açıyorsun. Hoca \"başlayabilirsiniz\" deyince başla."
        nxt_i = order.index(name) + 1
        hand = (f"Son slaytında sözü bir sonraki konuşmacıya (**{order[nxt_i]}**) bırakıyorsun (cümle metinde yazıyor)."
                if nxt_i < len(order) else "Sunumu sen kapatıyorsun ve soruları sen davet ediyorsun.")
        times = []
        for s in mine:
            t = re.search(r"~([^)]+)\)", s[1])
            times.append(f"Slayt {s[0]} ({t.group(1) if t else '?'})")
        lines = [
            f"# Konuşma Metni: {full}",
            "",
            f"**Slaytların:** {', '.join(str(s[0]) for s in mine)}\\",
            f"**Süre:** {', '.join(times)}\\",
            "**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika",
            "",
            "## Ne zaman başlıyorsun, ne zaman bitiriyorsun?",
            "",
            f"- **Başlama işareti:** {cue}",
            f"- **Bitiş:** {hand}",
        ]
        if EXTRA[name]:
            lines.append(f"- **Senin için ek not:** {EXTRA[name]}")
        lines += [
            "- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi "
            "cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.",
            "",
            "---",
            "",
        ]
        for s in mine:
            lines += [f"## {s[1]}", "", s[2], ""]
        lines += [
            "## Senin bölümünle ilgili olası sorular",
            "",
            "Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.",
            "",
        ]
        for q, a in QUESTIONS[name]:
            first_sentence, _, rest = a.partition(". ")
            first_sentence = first_sentence.rstrip(".")
            lines += [f"**{q}**", "", f"**{first_sentence}.** {rest}".rstrip(), ""]
        lines += [
            "**Bilmediğin bir soru gelirse:** \"Bunu ölçmedik, ama iyi bir sonraki adım olur\" de ya da soruyu konuyu bilen "
            "arkadaşına yönlendir. Uydurma; projemizin konusu bu!",
            "",
        ]
        (REPORT / f"konusma_{slug}.md").write_text("\n".join(lines), encoding="utf-8")
        print("yazıldı:", f"report/konusma_{slug}.md", [s[0] for s in mine])


if __name__ == "__main__":
    main()
