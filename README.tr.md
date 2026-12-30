<div align="center">

<img src="docs/assets/hero.svg" alt="model-effort-router — göreviniz için Claude, Antigravity, OpenCode Go ve OpenCode Free üzerinde en uygun model ve efor, tek RECOMMENDED AI rozetiyle. Yalnızca yönlendirir; görevi asla çalıştırmaz." width="100%">

[![checks](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml/badge.svg)](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)](LICENSE)

**[Hızlı başlangıç](#hızlı-başlangıç)** · **[Kullanım](#kullanım)** · **[Nasıl karar verir](#nasıl-karar-verir)** · **[Kurulum](#kurulum)** · **[Kontroller](#kontroller)** · **[🇬🇧 English](README.md)** · **[Web sitesi](https://enzoo808.github.io/model-effort-router/)**

</div>

# Bir görev yapıştır. Çalıştıracağın modeli ve eforu al.

`model-effort-router`, bir istemi dört kolda — **Claude**, **Antigravity** (Google AI Pro), **OpenCode Go** ve **OpenCode Free** — en uygun model ve efora yönlendiren ve bir kolu `✅ RECOMMENDED AI` olarak işaretleyen bir Claude skill'idir. Yalnızca yönlendirir; görevi asla çalıştırmaz. Neyin çok büyük olduğunu, riskin ne olduğunu ve "bitti"nin neye benzediğini söyle; gerisini o yapar.

> **Durum (`iteration-80`):** `86` regresyon eval'i · `26` OpenCode havuz modeli (`25` puanlanan, `1` puanlanmayan: `Qwen3.8 Flash`) · 40 hücrelik CF1 rozet dağılımı: Claude `14/40` (%35), OpenCode Free `14/40` (%35), Antigravity `10/40` (%25), OpenCode `2/40` (%5). Soğuk koşu ×3 (iteration-79 politikası; iteration-80 hiçbir çift/rozet/altın değiştirmez): **Opus 5.6 `82/82`**, **Sonnet 5.6 `79/82`** (4 istem güvenlik sınıflandırıcısı nedeniyle koşulmadı; Sonnet 5.6'da `sc1` ve `c2` 0/3, `ag5` 1/3 — bkz. [`evals/README.md`](evals/README.md), [`CHANGELOG.md`](CHANGELOG.md)).

## Hızlı başlangıç

macOS / Linux, klon gerekmez:

```bash
mkdir -p ~/.claude/skills/model-secici && curl -fsSL https://github.com/enzoo808/model-effort-router/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components=2 -C ~/.claude/skills/model-secici model-effort-router-main/skill
```

Windows (PowerShell):

```powershell
git clone https://github.com/enzoo808/model-effort-router.git; cd model-effort-router; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Sonra **yeni** bir Claude Code oturumu başlat ve sor:

```text
/model-secici Refactor the payment module across these 40 files to the new idempotency-key API and make the tests pass
```

**claude.ai** üzerinde: **Settings → Capabilities** (güncel düzende **Create and edit files**) altından kod yürütmeyi aç, [Sürümler](https://github.com/enzoo808/model-effort-router/releases/latest) sayfasındaki `model-secici.zip` dosyasını (veya `powershell -ExecutionPolicy Bypass -File .\build-claude-ai-zip.ps1` ile kendin üret) **Plugins → Add → Upload plugin** (`claude.ai/plugins`; hâlâ **Customize** görünüyorsa **Customize → Skills → + → Create skill → Upload a skill**) üzerinden yükle. OpenCode ayrı kurulum gerektirmez (`~/.claude/skills` klasörünü okur). Skill'i Antigravity içinde çalıştırmak desteklenmiyor (doğrulanmadı): Antigravity `~/.claude/skills` klasörünü okumaz ve `SKILL.md` (78 KB, 828 satır) hem 24.000 baytlık doğrudan gömülen gövde sınırını hem de 800 satır / 46.080 baytlık okuma tavanını aşar (yönlendirici yine Antigravity modellerini önerir).

## Kullanım

`/model-secici` komutunun ardından görevini yaz ya da hangi model ve eforun kullanılacağını düz sözlerle sor. İstemi her dilde olabilir; yanıt İngilizcedir. Boyutu ("40 dosya", "400 sayfa"), "bitti"nin neye benzediğini ("test paketi geçsin") ve riski ("bu gece prod'a gidecek") ekle — yönlendirici Risk, Derinlik, Genişlik ve Bağlam puanlarını sözlerinden hesaplar.

Gerçek bir yanıt (regresyon goldeni `x1`):

```text
/model-secici Find out what three public sources say about the 2026 EU AI Act exemption thresholds for general-purpose models and summarise each source's position side by side
```

```text
Claude: Opus 5.6 · effort: low
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 GLM-5.3-Flash · effort: max
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: max
Evidence: Tie on Omniscience accuracy and Omniscience hallucination (anchors disagree: Omniscience accuracy Claude vs Omniscience hallucination Antigravity): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives OpenCode Free.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

| Satır | Anlamı |
|---|---|
| `Claude:` / `Antigravity:` | O kol için bir model ve efor (Antigravity: bir Gemini modeli ve seçici basamağı). |
| `OpenCode:` | Sırayla iki Go seçimi — `#1` hata verirse ya da doluysa `#2`yi kullan. |
| `OpenCode Free:` | Kanıtlanmış, istemle eğitilmeyen bir Zen free ikizi ya da neden kullanılamadığı. |
| `✅ RECOMMENDED AI` | Bağımsız kıyaslamalarla karşılaştırıldığında bu göreve en uygun tek kol. |
| `Evidence:` | Tek cümle: rozetin arkasındaki kıyaslama(lar) ya da eşitlik ve eşitlik bozma sırası. |

İstem yönlendirmeyecek kadar belirsizse her şey yerine tek bir `Clarify:` satırıyla yanıt verir. Ek satırlar (insan incelemesi notları, fiyat bildirimleri, alt-ajan ipuçları) yalnızca gerekliyse görünür.

## Nasıl karar verir

Her görev **R**isk (yanlış yanıt ne kadar kötü), **D**erinlik (düşünme ne kadar zor), **W**idth/Genişlik (kaç bağımsız parça var) ve **C**ontext/Bağlam (ne kadar sığmalı) eksenlerinde 0–3 arası puanlanır. Her kolun içinde, görevin yetenek sınırında kalan en düşük kotaya sahip model × efor seçilir — Claude'un 5 saatlik penceresi ve Go'nun tek aylık kotası sınırlıdır.

Rozet **tahmin edilmez, hesaplanır**: dört kol satırı, her birinin çalıştığı basamakta görevin kendi bağımsız kıyaslamalarıyla karşılaştırılır (temiz bir üstünlük en az iki uyuşan çıpa ister; yoksa sabit sıra devreye girer, fiyat asla). Risk model kademesini değil insan incelemesini artırır. Yönlendirici istemle eğitilen modelleri asla önermez, tahmin yerine `n/p` der ve efor basamakları arasında enterpole etmez.

Tam kurallar: [`skill/SKILL.md`](skill/SKILL.md). Denetim verileri (yönlendirmede asla yüklenmez): [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md), [`skill/opencode-evidence.json`](skill/opencode-evidence.json), [`skill/reference.md`](skill/reference.md).

## Kurulum

Skill, metin ve JSON dosyalarından oluşan bir klasördür — Python, Node ya da API anahtarı gerekmez. `SKILL.md` klasörün doğrudan içinde durmalıdır.

- **Claude Code, her proje (önerilen):** klondan `./install.sh` (macOS/Linux) ya da `powershell -ExecutionPolicy Bypass -File .\install.ps1` (Windows) — `skill/` klasörünü `~/.claude/skills/model-secici/` altına kopyalar. Klonsuz tek satırlık yollar [Hızlı başlangıç](#hızlı-başlangıç) bölümündedir.
- **Claude Code, tek proje:** `skill/*.md skill/*.json` dosyalarını `<proje>/.claude/skills/model-secici/` altına kopyala ve commit'le.
- **Claude Code eklentisi:** `/plugin marketplace add enzoo808/model-effort-router`, ardından `/plugin install model-secici@model-effort-router` (`/model-secici:model-secici` olarak çalışır).
- **claude.ai:** **Settings → Capabilities** (güncel düzende **Create and edit files**) altından kod yürütmeyi aç, [Sürümler](https://github.com/enzoo808/model-effort-router/releases/latest) sayfasındaki `model-secici.zip` dosyasını (kendin de `powershell -ExecutionPolicy Bypass -File .\build-claude-ai-zip.ps1` ile üretabilirsin) **Plugins → Add → Upload plugin** (`claude.ai/plugins`; hâlâ **Customize** görünüyorsa **Customize → Skills → + → Create skill → Upload a skill**) üzerinden yükle. Kod yürütme yoksa [`claude-ai/instructions.tr.md`](claude-ai/instructions.tr.md) içindeki Türkçe düz-metin yedeğini kullan.
- **Yanıtı OpenCode'da uygulamak:** `opencode-go/<model-id>` seç ve eforu `variant_cycle` (`ctrl+t`) ya da `#variant` ile ayarla, ör. `opencode run --model opencode-go/deepseek-v4.1-flash#max "…"`.
- **Güncelleme:** kullandığın yolu tekrarla (klon için `git pull` sonra yeniden kur). **Kaldırma:** `model-secici` skill klasörünü sil. `/model-secici` görünmüyorsa yeni bir oturum başlat — skill'ler açılışta yüklenir.

## Kontroller

`evals/routing/evals.json`, LLM'siz bir regex derecelendiriciyle puanlanan deterministik bir regresyon kümesidir. Aynı kontroller CI'da da çalışır:

```bash
python evals/routing/grade_routing.py --selftest --results-dir /tmp/selftest
python scripts/check_policy_sync.py       # SKILL.md == evals/policy/routing_policy.json
python scripts/check_opencode_pool.py     # havuz, satırlar ve rozet tablosu kanıta karşı
python scripts/check_antigravity.py       # Antigravity kolu ve rozet tablosu, türetilmiş
python scripts/check_examples.py          # çalışılmış örnekler golden'larla uyuşur
python scripts/check_mirror_rules.py      # Türkçe ayna her kuralı taşır
python scripts/check_local_paths.py       # hiçbir dosyada yerel ev yolu yok
```

Windows PowerShell'de `/tmp/selftest` yerine `$env:TEMP\selftest` kullan (gerekirse `$env:PYTHONUTF8 = "1"` ayarla).

Ham soğuk koşu çıktıları artık ağaçta tutulmaz; [`evals/README.md`](evals/README.md) son koşuları özetler ve bunları hâlâ içeren commit'i adlandırır. Geçmiş: [`CHANGELOG.md`](CHANGELOG.md). Lisans: [MIT](LICENSE).
