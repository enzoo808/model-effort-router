# Keskinleştirilen 3 promptun soğuk koşusu (22 Aralık 2026, main `45bf102`)

**Sonuç: `ter1` ve `big1` geçti, `tg3` iki kez kaldı.**

| Vaka | `run-1/` | `retry/` |
|---|---|---|
| `ter1` | geçti | - |
| `big1` | geçti | - |
| `tg3` | kaldı | kaldı |

Yöntem: `../full/run_cold.py` (değiştirilmeden), `claude-sonnet-5-6` her koşuda `modelUsage`'dan doğrulandı (`models.json`), puanlama `grade_routing.py`.

## `tg3`
- Beklenen: `Claude: Sonnet 5.6 · effort: medium`
- Gelen (iki koşu): `Claude: Haiku 5.5 · effort: medium`
- Antigravity, OpenCode, OpenCode Free satırları ve rozet golden ile aynı.
- Tahmin (çıktı etiket yazmaz): D=1 doğru okunuyor, ama H1 uygulanmıyor; iş `knowledge-work` sayılmamış olabilir.
