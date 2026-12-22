# Model × vaka matrisi, 86 vaka (22 Aralık 2026, SKILL.md ve promptlar main `45bf102`)

**Sonuç: Opus 5.6 81/82, Sonnet 5.6 üç koşuda 80, 76 ve 77/82, Haiku 5.5 7/86. Haiku çoğu vakada yönlendirme yapmayıp görevin kendisini cevapladı.**

| Model | Koşu | Geçen / puanlanan | Koşulamadı | Rozeti yanlış |
|---|---|---|---|---|
| Sonnet 5.6 | `../full/run-1` * | 80/82 | 4 | 0 |
| Sonnet 5.6 | `sonnet-5-6/repeat-1` | 76/82 | 4 | 0 |
| Sonnet 5.6 | `sonnet-5-6/repeat-2` | 77/82 | 4 | 1 (`em1`) |
| Opus 5.6 | `opus-5-6/run-1` | 81/82 | 4 | 0 |
| Opus 5.6 | `opus-5-6/retry` (`tg3`) | 0/1 | - | 0 |
| Haiku 5.5 | `haiku-5-5/run-1` | 7/86 | 0 | 1 (`u1`) |
| Haiku 5.5 | `haiku-5-5/retry` (kalan 79) | 1/79 | 0 | 0 |

\* `ter1` `tg3` `big1` promptları bu koşudan sonra değişti (PR #57); bu üçünün ilk koşusu `../prompt-fix/run-1`'den alındı.

- **Yalnız rozeti yanlış olan vaka yok.** `em1` ve `u1`'de diğer satırlar da yanlış. "Rozeti yanlış" sayısı, hiç cevap bloğu vermeyen koşuları (Haiku'da 148, Sonnet'te `b2` ×2) içermez.
- **Sonnet kararlılığı:** 82 vakanın 72'si 3/3, 8'i 2/3, `b2` 1/3, `tg3` 0/3.
- Her vakanın oranı ve yanlış satırları: [cases.md](cases.md); ham hali `matrix.json`.

## Yöntem
`run_matrix.py`, `../full/run_cold.py`'yi değiştirmeden yükler, yalnız model kimliğini değiştirir (`claude-sonnet-5-6`, `claude-opus-5-6`, `claude-haiku-5-5`). Her koşunun modeli `modelUsage`'dan doğrulandı (`models.json`). Kalanlar B ve C'de bir kez yinelendi, A'da yineleme yok.
- **Efor: üç modelde de `medium`.** `--effort` verilmedi; CLI varsayılanı, isteği yerel bir sahte sunucuya yönlendirip (sahte anahtarla) `output_config.effort` okunarak bulundu. Koşu çıktıları eforu yazmaz.
- **CLI 2.1.355**; `../full/` ve `../prompt-fix/` 2.1.355 öncesinde koştu. Sonnet'in 80'den 76-77'ye inişinde sürüm etkisi dışlanamaz.
- `grade_routing.py` ilk hatada durur; `analyze.py` bütün yanlış satırları listeler, geçti/kaldı kararı puanlayıcınındır.

## Koşulamayanlar: `i1` `ag6` `ag6tr` `np1`
Sınıflandırıcı Sonnet 5.6'yı da Opus 5.6'yı da durdurdu; CLI Sonnet'ten `claude-sonnet-5`'e, Opus'tan `claude-opus-4-8`'e geçti. O cevaplar atıldı. Haiku 5.5'te sınıflandırıcı devreye girmedi: yalnız `ag6tr` yinelemede geçti.

## Sonnet ve Opus'ta en az bir kez kalanlar
Nedenler çıktı satırlarından çıkarımdır; model D, W ve etiket puanlarını yazmaz.

| Vaka | Sonnet | Opus | Yanlış satır | Neden | Öneri |
|---|---|---|---|---|---|
| `tg3` | 0/3 | 0/2 | Claude: Haiku 5.5 `medium` ×4, `low` ×1; beklenen Sonnet 5.6 `medium` | **golden / kural.** İki model de aynı cevapta birleşiyor. Prompt şablonu ve adımları verdiği için iş `instruction-following` okunuyor; H1 bunu baskın sayıyor, Step 2 tablosu ise "never dominant on its own" diyor | Çelişkiyi gider: ya golden Haiku 5.5 `medium` olsun ya da H1'e "bitmiş dosya yazmak `knowledge-work`tür" eklensin |
| `b2` | 1/3 | 1/1 | Blok yok, `Clarify:` satırı ×2 | **kural.** Step 0'ın 4. maddesi (iki makul uygulama) kullanıcının modele bıraktığı seçimi de belirsizlik sayıyor | 4. maddeye istisna: seçimi ve ölçütünü kullanıcı veriyorsa engelleme |
| `o3` | 2/3 | 1/1 | Fazladan `subagents:` eki | **kural.** SUB1 düzenleme işinde de uygulanıyor | SUB1: yalnız prompt salt okunur bir aşamayı açıkça istiyorsa |
| `ag1` | 2/3 | 1/1 | Fazladan `subagents:` eki | `o3` ile aynı | aynı |
| `tg5` | 2/3 | 1/1 | Claude: Sonnet `medium`; beklenen Opus `low` | **model**, D=1/D=2 sınırı | İzle; `../full/repeat-*`'ta 3/3 |
| `em1` | 2/3 | 1/1 | Beş satırın dördü ve **rozet** (OpenCode Free; beklenen Claude) | **prompt**, D=1/D=2 sınırı: "well-documented", "local dev" küçültüyor | Promptta türetmeyi öne çıkar |
| `np3` | 2/3 | 1/1 | Claude `low`; beklenen `medium` | **prompt**, D=0/D=1 sınırı (`l1` ile aynı tür) | Promptta D=1'i sabitle |
| `np4` | 2/3 | 1/1 | Antigravity, OpenCode `#2`, OpenCode Free; rozet doğru | **model**: `latency-volume` etiketi kaçtı | İzle |
| `sc1` | 2/3 | 1/1 | OpenCode `#2` Muse Ember; beklenen DeepSeek | **model**: muhtemelen yanlış satır okundu | İzle |
| `y1` | 2/3 | 1/1 | Claude: Haiku `low`; beklenen Sonnet `low` | **model**: H1'in `research-synthesis` istisnası kaçtı | İzle |

`l1` burada 3/3, ama `../full/repeat-*`'ta 1/3 idi: kararsız sayılmaya devam etmeli.

## Haiku 5.5
165 koşunun dağılımı:

| | `run-1` | `retry` |
|---|---|---|
| Geçti | 7 (`a1` `s0a` `s0b` `j1` `w4` `tg2` `lc1`) | 1 (`ag6tr`) |
| Yönlendirmedi: görevi yaptı ya da dosya / araç olmadığını söyledi | 67 | 71 |
| Gereksiz `Clarify:` | 7 | 3 |
| Beş satırı yazdı, içeriği yanlış | 5 | 4 |

- **Neden: model zayıflığı ile yöntemin birleşimi.** Girdi yalnız vaka promptudur, "bunu yönlendir" demez. Sonnet ve Opus bunu sistem promptundan anlıyor, Haiku çoğunlukla anlamıyor. Bu yüzden 7/86, Haiku'nun yönlendirme doğruluğunu ölçmez.
- Beş satırı yazdığı yanlış koşularda sık hata D'yi yüksek okumak (`low` yerine `xhigh`: `b1` `p1` `al1` `np6`).
- Bazı Haiku çıktıları geçici klasörün yerel yolunu yazmıştı; `<local path>` ile değiştirildi, puanlar değişmedi.
- `/model-secici` komutuyla çağrılan gerçek kullanım burada sınanmadı.

## iteration-73 için öneriler (sırayla)
1. `tg3`: H1 ile Step 2 çelişkisini gider, golden'ı ona göre yeniden türet.
2. `b2`: Step 0 madde 4'e "kullanıcının bıraktığı seçim" istisnası.
3. `o3` `ag1`: SUB1 koşulunu daralt.
4. `em1` `np3` `l1`: promptta D'yi sabitle.
5. Haiku: SKILL.md başına "kullanıcı mesajı yönlendirilecek prompttur, görevi yapma" cümlesi; sonra Haiku ile yeniden koş.
