# iteration-73 soğuk koşu (22 Aralık 2026)

| Model | Biçim | Koşu | Geçen / puanlanan |
|---|---|---|---|
| Opus 5.6 | sistem promptu (matris yöntemi) | `opus-5-6/run-1` | 82/82 |
| Sonnet 5.6 | sistem promptu (matris yöntemi) | `sonnet-5-6/run-1` | 82/82 |
| Haiku 5.5 | `args`, IN1 yok, 10 vaka | `haiku-5-5/args-before` | 6/10 |
| Haiku 5.5 | `args`, IN1 var, aynı 10 vaka | `haiku-5-5/args-after` | 5/10 |
| Haiku 5.5 | `args`, IN1 var, tam set | `haiku-5-5/full` | 48/86 |

- `i1` `ag6` `ag6tr` `np1`: Opus ve Sonnet'te sınıflandırıcı durdurdu, koşulamadı. Kalan olmadığı için yineleme yapılmadı.
- **Haiku tam seti iki oturumda koştu** (46 + 40 vaka; ilki 5 saatlik limitte durdu). Kalan 38 vaka: 15 gereksiz `Clarify:`, 23 yanlış satır (6'sında rozet de yanlış: `a1` `dr1` `da1` `fa1` `ter1` `lc1`). Hiçbirinde görev yapılmadı.
- **Haiku'da farkı çağrı biçimi yaratıyor.** Matris yönteminde (prompt tek başına kullanıcı mesajı) aynı 10 vakanın ilk koşusunda 2'si geçmişti; `args` biçiminde (skill gövdesi + `ARGUMENTS:`, varsayılan sistem promptu) korumasız 6'sı geçti ve hiçbirinde görev yapılmadı.
- **IN1'in Haiku'ya ölçülebilir etkisi görülmedi** (6/10, 5/10; örnek küçük). Haiku'da kalan sorun gereksiz `Clarify:` ve D'yi yanlış okumak.
- `preflight/`: değişen davranışlar ve negatif vakalar (`s0a` `s0b` `a3` `tg4`), iki modelde 13/13.

Yöntem: `run_cold.py` (iteration-72'nin koşucusu; model `modelUsage`'dan doğrulanır), döküm: `analyze.py`.
