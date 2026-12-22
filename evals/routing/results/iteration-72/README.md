# iteration-72 hedefli soğuk koşu (22 Aralık 2026)

**Sonuç: `l1` ve `tg5` iki kez kaldı.** Proje sahibi kararıyla bu haliyle birleştirildi; iki vaka `coldrun-list.md`'de bekliyor.

Koşan: izole `claude -p --model claude-sonnet-5-6`, boş klasör, araç/ayar/hafıza yok, vaka başına ayrı süreç. Girdi: `skill/SKILL.md` (sistem promptu) ve vaka promptu. Her koşunun modeli çıktının `modelUsage` alanından doğrulandı (`models.json`).

| Klasör | Vakalar | Sonuç |
|---|---|---|
| `run-1/` | br1 br2 br3 br4 dt1 mx1 pv1 l1 np3 + komşu tg5 np7 | 5/11 geçti; kalan: l1 tg5 br1 br3 br4 pv1 |
| `retry/` | kalan 6 vaka | 4/6 geçti; kalan: l1 tg5 |
| `main-baseline-1/`, `-2/` | l1 tg5, main'deki SKILL.md ile (teşhis) | l1 1/2, tg5 2/2 (main golden'ına göre) |

- **`br1` `br3` `br4` `pv1`: promptları ilk koşudan sonra değişti**, `retry/` yeni promptlarla koştu. Nedenler `evals.json` `tests_rule` alanlarında. Yani bu dördü değişmemiş bir promptla iki kez sınanmadı.
- **`l1`:** Claude satırı `low` (D=0), beklenen `medium` (D=1). Rozet ve Antigravity satırı doğru. main'de de kararsız.
- **`tg5`:** Claude satırı Sonnet 5.6 `medium` (D=1), beklenen Opus 5.6 `low` (D=2). Rozet ve TG1 satırları doğru. main'de iki koşuda da geçti, bu dalda iki koşuda da kaldı: gerileme olasılığı dışlanamaz (örnek küçük).
- **Eski `br3` promptu** (aralıklı hatayı tarayıcıda teşhis) D3DIAG gereği `deep-reasoning` taşır; Claude temiz öncelikle rozeti alır.
