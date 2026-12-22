# iteration-72: bekleyen soğuk koşu

Proje sahibi kararı (22 Aralık 2026): iteration-72 bu iki vaka açıkken birleştirildi; düzeltme turu ve yeni koşu sonraya bırakıldı.

| Vaka | Beklenen Claude satırı | İki koşuda çıkan | main (iteration-71) ile |
|---|---|---|---|
| `l1` | Sonnet 5.6 · `medium` (D=1) | Sonnet 5.6 · `low` (D=0) | 1/2 geçti: önceden de kararsız |
| `tg5` | Opus 5.6 · `low` (D=2) | Sonnet 5.6 · `medium` (D=1) | 2/2 geçti: iteration-72 gerilemesi olabilir (örnek küçük) |

İki vakada da rozet, Antigravity ve OpenCode satırları doğruydu.

## Bekleyen soğuk koşu: prompt netleştirme (henüz koşulmadı)

| Vaka | Beklenen Claude satırı | Prompt netleştirmesi |
|---|---|---|
| `ter1` | Opus 5.6 · `low` | Tek baskın etiket `terminal-tool`; çok dosyalı kod değişikliği iması çıkarılıp terminalde çalıştırma/teşhis işine daraltıldı |
| `tg3` | Sonnet 5.6 · `medium` | Kapsam D=1'e sabitlendi: tek dosya, bilinen şablon, adımlar verilmiş, açık tasarım kararı yok |
| `big1` | Opus 5.6 · `xhigh` | Değişikliğin geri alınabilir olduğu yazıldı (R=2: özellik bayrağı/revert); D=3 gerekçesi korundu |

**Nasıl koşulur:** vaka başına ayrı, boş klasörden `claude -p --model claude-sonnet-5-6 --system-prompt-file <repo>/skill/SKILL.md --tools "" --setting-sources "" --strict-mcp-config --no-session-persistence --output-format json`; girdi yalnız vaka promptu. Model `modelUsage` alanından doğrulanır. Agent alt ajanı kullanılmaz.
