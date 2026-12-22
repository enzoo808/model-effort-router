# iteration-70 soğuk koşu (22 Aralık 2026)

Politika: `skill/SKILL.md` iteration-70 (`8f6f9d9`). Dal: `coldrun-70`.

## Döküm (koşudan önce)

Eski listelerdeki güncel vakaların tümü iteration-70 ana listesinin (79) içinde; eklenecek vaka yok.

| Liste (iteration) | Güncel vaka | Geçersiz (`evals.json`'dan kaldırılmış) | Durum |
|---|---|---|---|
| 48 | 48 | `ag4` `f1` `q1` `w3` | iteration-59 koşusu yerine geçti |
| 49 | 14 | `ag4` `f1` | iteration-59 koşusu yerine geçti |
| 50, 51, 55 | 3, 14, 3 | — | iteration-59 koşusu yerine geçti |
| 57 | 20 | `ag2` `ag4` `f1` | yalnız satır değişikliği, koşu gerekmiyordu |
| 58, 59 | 9, 41 | `ag3` `sc2` `w2` | 59'da koşuldu (73/84) |
| 61 | 29 | `w3` | bekliyordu; 59'da koşulamayan 11 vaka dahil |
| 62 | 58 | `ag2` `ag3` `ag4` `f1` `q1` `sc2` `w2` `w3` (silme notu) | bekliyordu |
| 63 | 55 | — | bekliyordu |
| 64, 65, 67, 68, 69 | 78'er | — | bekliyordu (tam takım listeleri) |
| **70** | **79** | — | **ana liste, bu koşu** |

Ek kontroller: `np1` tek başına; `np6` `AG-OPT: unconfirmed` geçici kopyayla. Başka açık ek kontrol yok.
`np6` ayrı `SKILL.md` okuduğu için Parti 3'ten çıkarıldı ve tek başına koşuldu.

## Sonuç

Koşan model: `claude-sonnet-5-6` (9 taze ajan + 2 yineleme ajanı). Puanlayıcı: `grade_routing.py`, değişmedi.

| | Vaka |
|---|---|
| Koşulan | 78 / 79 |
| İlk koşuda geçen | 70 |
| Yinelemede geçen | 1 (`tg3`; ilk koşuda D=2 okundu, ajan kararsızlığı) |
| İki kez kalan (bulgu) | 7 |
| Koşulamadı | 1 (`np1`: Sonnet 5.6 `[cyber]` sınıflandırıcısı ajanı durdurdu, yinelenmedi) |

İlk çıktılar `eval-*.txt` + `grading.json`; yinelemeler `retry/`. `grading.json` yalnız ilk koşuyu gösterir (70 geçti, 8 kaldı, 1 atlandı).

## Bulgular (iki koşuda da kalan)

Neden sütunu tahmindir; ajanlara gerekçe sorulmadı.

| Vaka | Beklenen | Gelen (iki koşu) | Tahmini neden | Öneri |
|---|---|---|---|---|
| `y1` | OpenCode `GLM-5.3-Flash low · MiMo-V2.6-Flash default` | `Muse Ember 1.1 low · GLM-5.3-Flash low` | **Golden eski.** `SKILL.md:497` olgusal soruda "Ember · GLM-5.3-Flash" der; ajan kurala uydu. `derive_goldens.py --check-pairs` olgusal soru kapısını atladığı için uyuşmazlık yakalanmıyor | Golden'ı `SKILL.md:497`'ye göre düzelt; `--check-pairs` bu kapıyı da denetlesin |
| `a4`, `np4` | Evidence'ta `tie` yok | "fixed order … tie" (model, efor, rozet doğru) | **Kural metni.** `SKILL.md:643` latency için yalnız sabit sıra verir, `tie` yazılıp yazılmayacağını söylemez; aynı satırda `D ≤ 1` "tie" der ve ikisi de `D=0` | 643'e "latency: `tie` yazma, ilk token kanıtını yaz" ekle ya da puanlayıcı bu kapıda `tie` kabul etsin |
| `g1` | Net üstünlük, `low-confidence` yok | "… low-confidence" (model, efor, rozet doğru) | **Kural metni.** Tablo hücresi işaretsiz, ama BD1/CF1 `R = 3` cümleleri `low-confidence`'ı öne çıkarıyor | 706'ya "işaretsiz hücrede `low-confidence` yazma, `R = 3`'te de" ekle |
| `c1` | `Opus 5.6 high · ultracode`, rozet Claude (MECH1) | `Opus 5.6 low`, ultracode yok; rozet ilkinde Free, yinelemede Claude | **Kural metni.** O1 "uygula-çalıştır-onar döngüsü tek aşamadır" dediği için Terraform + deploy + seed + smoke tek aşama okunuyor. Yinelemede ayrıca satır `agentic-code` okundu | O1'e ortam kurulumu örneği ekle (kurulum · veri yükleme · canlı ortamda smoke = 3 aşama) ya da golden'ı yeniden karara bağla |
| `sub3` | `plan: xhigh` (R=2) | `plan: max` (R=3 okuması) | **Kural/golden gerilimi.** `SKILL.md:306-307` sistemin dayandığı merkezî tasarımı R=3 sayar; golden R=2 varsayar | Sahip kararı: prompt'a tasarımın geri alınabildiğini yaz ya da golden'ı R=3'e taşı |
| `big1` | `Opus 5.6 xhigh` (D=3); AG Neon xhigh; OC Argon · Ember | `Opus 5.6 high · ultracode · subagents` (D=2); AG Helium high; OC Ember · DeepSeek | **Kural metni/golden.** `SKILL.md:206` ölçeğin D'yi yükseltmediğini söyler; prompt'ta D=3'ü açık kılan bir şey yok. Yeni vaka, ilk soğuk koşusu | Sahip kararı: golden'ı D=2'ye indir ya da prompt'a D=3 gerekçesi ekle. D=2 kalırsa `ultracode` (UC1) ve `subagents` eki de golden'da karara bağlanmalı |

## Notlar

- Parti 5 ajanı dosyaları Write yerine tek Bash betiğiyle yazdığını bildirdi (kararları elle verdiğini söyledi).
- Yasak dosyaların okunmadığı ajan talimatına dayanır; ajan dökümleri ayrıca denetlenmedi.
- `np6` için repo dosyası değiştirilmedi; geçici kopyanın tek farkı `AG-OPT: unconfirmed` satırı.
- Kural, golden, puanlayıcı ve betikler değişmedi.
