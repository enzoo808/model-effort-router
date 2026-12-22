# Tam soğuk koşu, 86 vaka (22 Aralık 2026, main `5626519`)

**Sonuç: 82 vaka koşuldu, 79 geçti, 3 iki kez kaldı (`ter1` `tg3` `big1`), 4 koşulamadı (`i1` `ag6` `ag6tr` `np1`).**

| Klasör | Vakalar | Sonuç |
|---|---|---|
| `run-1/` | 86 | 78 geçti; kalan: o3 ter1 tg3 big1; 4 koşulamadı |
| `retry/` | o3 ter1 tg3 big1 | o3 geçti; ter1 tg3 big1 kaldı |
| `repeat-1/` `-2/` `-3/` | l1 tg5 | l1 1/3, tg5 3/3 |

## Yöntem
`run_cold.py`: vaka başına ayrı `claude -p --model claude-sonnet-5-6`, boş geçici klasör, `../README.md`'deki bayraklar; sistem promptu `skill/SKILL.md`, girdi yalnız vaka promptu. `np6` geçici `AG-OPT: unconfirmed` kopyasıyla koştu.
- Model her çıktıda `modelUsage`'dan doğrulandı; araç ve MCP listesi her koşuda boş (`models.json`). Ayrı bir yoklamada model skill, hafıza ve CLAUDE.md görmediğini bildirdi. CLI'nin kendi eklediği ortam bilgisi, tarih ve hesap e-postası bağlamda kalır.
- **Önceki koşulardan olası fark:** ana oturumun `CLAUDE*`, `ANTHROPIC*`, `MCP_*` değişkenleri (`CLAUDE_EFFORT` dahil) alt sürece geçirilmedi; efor CLI varsayılanı. Eski koşuların bunları geçirip geçirmediği kayıtlı değil.
- **Koşulamayanlar:** siber güvenlik sınıflandırıcısı Sonnet 5.6'yı durdurdu, CLI Opus 4.8'e geçti (`model_refusal_fallback`). `ag6tr` Opus 4.8'den cevap aldı; 5.6 olmadığı için atıldı, puanlanmadı.

## Bulgular
| Vaka | Beklenen | Gelen (iki koşu) | Tahmini neden | Öneri |
|---|---|---|---|---|
| `ter1` | rozet OpenCode Free; Claude satırı eksiz | rozet Claude, iki koşuda da; ikincisinde ayrıca `subagents: Haiku 5.5 medium` | golden / prompt: model `agentic-code`'u ikinci baskın etiket sayıyor; iki etiket kuralında o satırın temiz üstünlüğü `terminal-tool` beraberliğini yener. Golden yalnız `terminal-tool` varsayar. | Tek etiket isteniyorsa promptu terminal işine daralt; iki etiket kabulse golden'ı yeniden türet |
| `tg3` | D=1: Sonnet 5.6 `medium`, Helium `low`, DeepSeek + Ember `low` | D=2: Sonnet 5.6 `high`, Helium `high`, MiMo-Flash + DeepSeek; rozet doğru | prompt / D sınırı: denetim skill'i yazmak "basit taslak" mı, açık değil. iteration-70'te de ilk koşuda `high`, yinelemede `medium`. | Promptta kapsamı sabitle (kısa, adımları verilmiş tek dosya) |
| `big1` | Opus 5.6 `xhigh` | Opus 5.6 `max` + insan incelemesi notu; diğer satırlar doğru | R sınırı: model R=3 okuyor, D=3 ve tek zincirle M1 `max` verir. Kaynak kod değişikliği varsayılan R=1; "merkezi / paylaşılan çekirdek" istisnası karışıyor olabilir. iteration-71'de `xhigh` ile geçmişti. | Promptta geri alınabilirliği yaz (PR incelemesi, geri alma var) |

Nedenler çıktı satırlarından çıkarımdır; model D, R ve etiket puanlarını yazmaz.

**`o3`** ilk koşuda fazladan `subagents:` eki yazdı, yinelemede geçti: rastlantı sayıldı. Aynı ek `ter1` yinelemesinde de çıktı; SUB1'in "salt okunur keşif aşaması" şartı izlenmeli.

## l1 ve tg5
- **`l1`: tekrarlarda 1/3, ilk koşuyla 2/4.** Kalan koşularda Claude satırı `low` (D=0), gerisi doğru. D=0/D=1 sınırında kararsız; main'de de öyleydi (1/2). Öneri: promptta D=1'i sabitle.
- **`tg5`: tekrarlarda 3/3, ilk koşuyla 4/4.** Kalıcı gerileme görünmüyor. iteration-72'deki 2/2 kalışın nedeni bilinmiyor; aynı SKILL.md ile toplam 4/6.
