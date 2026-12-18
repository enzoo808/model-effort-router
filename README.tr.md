<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero.svg">
  <img src="docs/assets/hero-light.svg" alt="model-effort-router — Claude, Antigravity, OpenCode Go ve OpenCode Free için göreve en uygun model ve efor, tek RECOMMENDED AI rozetiyle. Yönlendirir; çalıştırmaz." width="100%">
</picture>

<br>

[![checks](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml/badge.svg)](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/lisans-MIT-3fb950?style=flat-square)](LICENSE)
[![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-d2a8ff?style=flat-square)](#kurulum)
[![claude.ai](https://img.shields.io/badge/claude.ai-custom_skill-58a6ff?style=flat-square)](#kurulum)
[![OpenCode Go](https://img.shields.io/badge/OpenCode-Go-3fb950?style=flat-square)](#kurulum)
[![Policy](https://img.shields.io/badge/politika-iteration--69-8b949e?style=flat-square)](CHANGELOG.md)
[![Regression evals](https://img.shields.io/badge/regresyon_eval-78-8b949e?style=flat-square)](#doğrulama)

**[Hızlı başlangıç](#hızlı-başlangıç)** · **[Kurulum](#kurulum)** · **[Cevabı okumak](#cevabı-okumak)** · **[Nasıl karar verir](#nasıl-karar-verir)** · **[Örnekler](#örnekler)** · **[Galeri](https://enzoo808.github.io/model-effort-router/gallery.html)** · **[Kanıt](#kontrol-edebileceğiniz-kanıtlar)** · **[Kanıt sayfası](https://enzoo808.github.io/model-effort-router/evidence.html)** · **[SSS](#sss)** · **[Değişiklik günlüğü](CHANGELOG.md)** · **[🇬🇧 English](README.md)**

</div>

# Bir görev yapıştır. Çalıştıracağın modeli ve eforu al.

**Claude**, **Antigravity** (Google AI Pro, izin verildiğinde), **OpenCode Go** planın *ve* **OpenCode Free** (Zen) için — hangisini kullanacağınla birlikte. Görevi asla çalıştırmaz; yalnızca yönlendirir.

`model-effort-router`, görevini puanlayan, bağımsız benchmark'larla karşılaştıran ve beş satırda cevap veren bir Claude skill'idir: bir Claude modeli ve efor, bir Antigravity Gemini 4 modeli ve basamağı, sıralı iki OpenCode Go seçimi, bir `OpenCode Free:` seçimi (eğitimde kullanılmayan kanıtlanmış Zen ücretsiz ikizi, Kural FR2) ve bir `Evidence:` cümlesi — artı *bu* görev için en iyi çalışan satıra tam olarak bir `✅ RECOMMENDED AI` rozeti. Refleksle en büyük modeli seçmek, gerçekte tükenen şeyi yakar — **Claude'un 5 saatlik penceresi** ve **OpenCode Go'nun tek ortak aylık kotası** — bu yüzden her kolun içinde görevin yetenek sınırında kalan en düşük kotayı harcayan model × eforu seçer. Çıktısı İngilizcedir ve her dildeki promptu yönlendirir.

## Hızlı başlangıç

**macOS / Linux — klon gerekmez** (`~/.claude/skills/model-secici` içine kurar):

```bash
mkdir -p ~/.claude/skills/model-secici && curl -fsSL https://github.com/enzoo808/model-effort-router/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components=2 -C ~/.claude/skills/model-secici model-effort-router-main/skill
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/enzoo808/model-effort-router.git; cd model-effort-router; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Sonra **yeni** bir Claude Code oturumu aç ve sor:

```text
/model-secici  Refactor the payment module across these 40 files to the new idempotency-key API and make the tests pass
```

**claude.ai:** **kod yürütmeyi** aç, ardından [sürümler sayfasındaki](https://github.com/enzoo808/model-effort-router/releases/latest) en güncel `model-secici.zip` dosyasını **Settings → Features → Custom Skills** altına yükle. Antigravity ve OpenCode için ayrı kurulum gerekmez. Diğer yollar (tek proje, plugin, OpenCode Go, güncelleme/kaldırma) [Kurulum](#kurulum) bölümünde.


<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/steps.svg">
  <img src="docs/assets/steps-light.svg" alt="Üç adım: Claude Code için ./install.sh veya .\install.ps1 ile kur; ya da claude.ai'da kod yürütmeyi aç ve model-secici.zip dosyasını Settings → Features → Custom Skills altına yükle; sonra yeni oturumda /model-secici ve görevini yaz." width="860">
</picture>

</div>

## Ne elde edersin

| Claude | Antigravity | OpenCode Go ve Free |
|---|---|---|
| **Bir model × efor**, Claude'un 5 saatlik penceresi içinde. Haiku 5.5, Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2, Mythos 5.2. Uygun salt-okuma keşif görevlerinde `· subagents: Haiku 5.5 medium` ekler (Kural SUB1). | **Bir Gemini 4 modeli ve seçici basamağı** (Neon, Carbon veya Hydrogen); her zaman kolun en iyi seçimi. `opusplan` görevlerinde ve `— not recommended` olmayan Carbon/Neon satırlarında `· Orchestrator: planner Neon high, executor Hydrogen high` ekler (Kural SUB3). Kapılar satırı `— not recommended: <reason>` ile bitirir. | **Sıralı iki Go seçimi** `#1` ve `#2` (ortak kota; premium modeller yalnızca yükseltmedir) artı bir `OpenCode Free:` Zen ikizi (Kural FR2); her biri OpenCode'un gerçekten sunduğu bir eforla. `#1` hata verir veya yüklenirse `#2`'yi kullan. |

**Rozet hesaplanır, tahmin edilmez.** Claude satırı, Antigravity satırı, OpenCode `#1` ve OpenCode Free (`FR`, Kural FR2), görevin kendi benchmark'larında her satırın çalıştığı basamakta karşılaştırılır (Kural CF1): temiz bir öncülük için her rakibe karşı performans ≥ 1.05× ve en az iki uyuşan ankraj (hiçbiri karşıt değil) gerekir; tek başına karşısız bir ankraj yalnızca `R = 3`'te karar verir (`low-confidence`); diğer her eşitlik sabit sırayı izler: OpenCode Free, OpenCode, Antigravity, Claude — asla fiyata göre değil. **Varsayılan olarak prompt eğitimi yok**: yönlendirici promptlar üzerinde eğitim yapan modelleri asla üretmez (Go eğitim uç noktalarını varsayılan olarak engeller; iki FR2 ücretsiz ikizi `opencode/deepseek-v4.1-flash-free` ve `opencode/muse-ember-1.1-free` eğitimde kullanılmaz) ve Antigravity veri-kullanımı çıkış notunu korur. **Risk, insan denetimini yükseltir, model katmanını değil.** API anahtarı, Python veya Node gerekmez — skill bir metin ve JSON dosyaları klasörüdür.

<details>
<summary><b>Tipik bir "model seçici"den farkı</b></summary>
<br>

| | Tipik "model seçici" | **model-effort-router** |
|---|---|---|
| **Kapsam** | Tek sağlayıcı, bir model adı | **Dört kol satırı** (Claude, Antigravity, OpenCode Go, OpenCode Free), model **ve efor düzeyi**, yan yana |
| **Çıktı** | "En güçlü modeli kullan" | Claude seçimi + Antigravity seçimi + kendi eforlarıyla sıralı iki OpenCode Go seçimi + OpenCode Free ikizi + **tek** öneri |
| **Temel** | His, liderlik tablosu sırası | **Göreve bağlı kanıt**, önce karşılaştırılabilirlik kontrolü |
| **Maliyet modeli** | "Ucuz olan iyidir" | 5 saatlik pencere ve **Go'nun ortak kotası** |
| **Risk** | Korkutucu işe daha büyük model | **Risk, insan denetimini yükseltir, model katmanını değil** — daha pahalı model değil, inceleme notu alırsın |
| **Gizlilik** | Dikkate alınmaz | **Promptlar üzerinde eğitim yapan modelleri asla üretmez** (Go eğitim uç noktalarını varsayılan olarak engeller; Antigravity veri-kullanımı çıkış notunu korur) |
| **Dürüstlük** | Her zaman emin görünür | `low-confidence` satırlarını işaretler, tahmin etmek yerine `n/p` (yayımlanmamış) der, efor basamakları arasında enterpolasyon yapmaz |

</details>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/demo.svg">
  <img src="docs/assets/demo-light.svg" alt="İki gerçek altın cevap: eval x1 RECOMMENDED AI rozetini OpenCode Free'ye verir (Muse Ember 1.1 Free max); eval p1, bir OpenCode denemesi yetersiz kaldıktan sonra rozeti Antigravity'ye (Gemini 4 Hydrogen high) verir; iki cevap da beş satırın hepsini ve otomatik Free lane satırını taşır." width="860">
</picture>

</div>

## Nasıl karar verir

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/how-badge-decided.svg">
  <img src="docs/assets/how-badge-decided-light.svg" alt="Akış diyagramı: görevin → R, D, W, C puanı (her biri 0–3) → dört kol satırı (Claude, Antigravity, OpenCode, OpenCode Free) → Kural CF1 dört kol satırını görevin kendi ankrajlarında karşılaştırır (en az iki uyuşan ankrajda ≥ 1.05× temiz öncülük; tek ankraj yalnızca R = 3'te; yoksa sabit sıra OpenCode Free, OpenCode, Antigravity, Claude; TL1 D = 3'te best / 1.5 altındaki kolları eler) → rozet veya eşitlik → Kural OUT1: yalnızca tek cevap bloğu, beş satır, bir rozet, ekstralar yalnızca gerektiğinde, blok öncesi/sonrası hiçbir şey yok." width="100%">
</picture>

Her görev dört eksende puanlanır, her biri 0–3:

| Eksen | Yanıtladığı soru | Neyi sürer |
|---|---|---|
| **R** — Risk | Yanlış cevap ne kadar kötü? | İnsan inceleme notu (asla daha büyük model değil) |
| **D** — Derinlik | Düşünmek ne kadar zor? | Model katmanı ve efor düzeyi |
| **W** — Genişlik | Kaç bağımsız parça veya aşama var? | `ultracode` iş akışı bayrağı, `opusplan` |
| **C** — Bağlam | Ne kadarı sığmalı? | Taşıyabilen modeller |

Tek cümlede karar ilkesi:

> **Bu prompt için her kolda en uygun model × eforu seç, bağımsız benchmark'larla karşılaştır; her kolun içinde göreve özgü yetenek sınırında kalan en düşük kotayı harcayan birleşimi seç.** Göreve ilgili fark anlamlıysa daha güçlü adayı, yetenek savunulabilir bir denklik bandındaysa daha kota verimli olanı seç.

- **Kural CF1 (yetenek öncelikli rozet):** temiz öncülük = her rakibe karşı ≥ 1.05× performans, her iki modeli de puanlayan en az 2 uyuşan ankrajda ve hiçbiri karşıt değil; aksi halde eşitlik (sabit sıra OpenCode Free, OpenCode, Antigravity, Claude). Tek başına karşısız ankraj yalnızca `R = 3`'te karar verir (`low-confidence`, `†`).
- **Kural FR2 (OpenCode Free beşinci satırı):** iki kanıtlanmış eğitim-yok Zen ikizini (`DeepSeek V4.1 Flash 1214 Free` 200k/32k, `Muse Ember 1.1 Free` 1M/270k) pay yok sayılarak VR1 perf/kapsam ile seçer (eşitlik < 1.5 → geniş sınırlı Ember); CF1'e dördüncü aday (`FR`) olarak girer.
- **Kural TL1 (iz koruması):** `D = 3`'te (her `R`) `perf < best / 1.5` olan puanlanmış bir aday, sabit sıra veya tek-ankraj eşitliğiyle rozeti alamaz.
- **Kural OUT1 (yalnızca cevap bloğu):** cevap satırlarını **tek** kod bloğu içinde ver; blok öncesinde veya sonrasında hiçbir şey olmasın — tavsiye, ikinci öneri, çeviri, özet veya soru yok.
- **Belirtilen limitler:** "Antigravity kotam doldu" (veya Claude, ya da Go) dersen o kol karşılaştırmadan çıkar; belirtilen Go limiti yalnızca ücretli `OpenCode`'u çıkarır (sıfır kotalı `OpenCode Free` kalır).
- **Alt ajan / Orchestrator ipuçları** (`· subagents: …`, `· Orchestrator: …`) isteğe bağlı son eklentilerdir; Kural SUB4 ikisinin de performansı, eşitlikleri, rozeti veya `Evidence:` satırını etkilemesini yasaklar.

Adım adım ayrıntı, tüm kapılar ve kurallarla — Adım 0'dan Adım 7'ye: **[docs/how-it-works.md](docs/how-it-works.md)** (veya [Pages sürümü](https://enzoo808.github.io/model-effort-router/how-it-works.html)).

## Cevabı okumak

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/answer-anatomy.svg">
  <img src="docs/assets/answer-anatomy-light.svg" alt="lc1 altın örneğiyle cevabın anatomisi: isteğe bağlı subagents son ekiyle Claude satırı, Antigravity satırı, OpenCode satırı, RECOMMENDED AI rozetli OpenCode Free satırı (700 sayfa > 200k olduğundan Muse Ember 1.1 Free max), Evidence satırı ve DeepSeek yoğun saat fiyatlandırması, Free lane teklif notu ile Subagents ekstra satırları." width="100%">
</picture>

```text
Claude:        Sonnet 5.5 · effort: xhigh
Antigravity:   ✅ RECOMMENDED AI · Gemini 4 Hydrogen · effort: high
OpenCode:      #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence:      Tie within 1.05 on TB 4.0 and FrontierCode-AA 2.0: the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives Antigravity (Gemini 4 Hydrogen high).
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

| Satır | Sana ne söyler |
|---|---|
| `Claude:` | Claude'u seçersen kullanılacak tek Claude modeli ve eforu — ayrıca salt-okuma keşif aşaması uygunsa (`Sonnet 5.5`/`Opus 5.5`, `D ≥ 2`, `R ≤ 2`, `W ≥ 2`, `C ≥ 2`) Kural SUB1 ile `· subagents: Haiku 5.5 medium`. |
| `Antigravity:` | Bir Gemini 4 modeli ve seçici basamağı (`Neon` / `Carbon` / `Hydrogen`), her zaman — yalnızca önerir, bu yüzden satır promptun orada çalışamayacağını asla söylemez. `opusplan` görevlerinde ve Gemini 4 Carbon veya Neon adlandıran, `— not recommended` olmayan satırlarda `· Orchestrator: planner Neon high, executor Hydrogen high` ekler (Kural SUB3; Hydrogen/TG1 satırlarında yok). Bir kapı `— not recommended: <reason>` ekler ve rozeti engeller; yalnızca Claude'a özel araçlar (TG1) `use Claude` yazar. `AG-OPT: confirmed` ile gelir. |
| `OpenCode:` | Sırayla **iki** Go modeli — `#1` seçim, `#2` yedek — her biri OpenCode'un gerçekten sunduğu eforla (`low` / `high` / `max`, `xhigh` veya `default`). |
| `OpenCode Free:` | **Tek** kanıtlanmış eğitim-yok Zen ücretsiz ikizi (`DeepSeek V4.1 Flash 1214 Free` veya `Muse Ember 1.1 Free`) ve eforu (`D ≤ 1` `low`, `D ≥ 2` `max`) — ya da `none usable — <gerekçe>` / `use Claude — same gate` (Kural FR2). Kullanılabilirse rozeti alabilir. |
| `✅ RECOMMENDED AI` | Bu prompt için hangi ekosistemin modelinin en iyi çalıştığı (Kural CF1). Tam olarak bir rozet; **her cevap beş satırın hepsini yazar, sonra durur** (Kural OUT1). |
| `Evidence:` | Öndeki kolu ve benchmark(ları) veya eşitliği ve sabit sırayı söyleyen tek cümle. `low-confidence` = `R = 3`'te tek karşısız ankraj; `tie` = %5 içinde, puanlanmamış veya `R ≤ 2`'de tek-ankraj/çelişen (Kural TL1 `D = 3`'te `best / 1.5` ile eler; tek-ankraj liderini ≤ 12 kelimeyle adlandırır). |
| *Ekstra satırlar* | Yalnızca önemli olduklarında eklenir: yüksek riskte insan inceleme notu, DeepSeek'in yoğun saat fiyatlaması, `Free lane:` sınırlı-süre notu, `/fast` uygunluğu, `Ultracode:` veya `Subagents:` ipucu, veri politikası uyarıları. |
| `Clarify:` | Yukarıdakilerin hepsi yerine, prompt yönlendirilemeyecek kadar belirsizse. |

> **Claude satırı `· ultracode` ile bitiyorsa** router bir `Ultracode:` satırı ekler. Sonra Claude Code'da çalıştıracağın prompta `ultracode:` ile başla ki *yalnızca o görev* iş akışı olarak koşsun; `/effort ultracode` ise oturum boyunca açık kalır ve limitlerini daha hızlı harcar. Yalnızca 30 dakikayı aşan ve her biri 100+ birimin yargı gerektirdiği işlerde ya da üç iş yükü birbirini beslediğinde görünür.

**İyi prompt yazmak:** router **R**isk, **D**epth, **W**idth ve **C**ontext'i kelimelerinden puanlar; bu yüzden **neyi ve ne kadar büyük** ("40 dosya", "400 sayfa"), **bitmiş halin nasıl göründüğünü** ("test paketini geçir") ve **riski** ("bu akşam prod'a gidiyor") söyle. Cevabı değiştiren kelimeler: *"bu gizli değil"* promptlar üzerinde eğitim yapan modelleri — Muse Spark 1.3 Contributor — açar (tonundan asla varsayılmaz); *"önceki bir OpenCode denemesi yetersiz kaldı"* `#2`'yi premium bir OpenCode modeline (veya GM1 satırlarında Gemini 4 Argon'a) yükseltir; *"Go kotam doldu"* hâlâ neyin yardımcı olacağını söyler (Zen ücretsiz ikizi, Extra Usage veya Claude satırı).

<details>
<summary><b>İsteğe bağlı son ekler ve ekstralar ayrıntılı</b></summary>
<br>

- **`· subagents: Haiku 5.5 medium`** — `agentic-code` / `long-context` / `research-synthesis` üzerinde salt-okuma keşif aşaması olan `D ≥ 2, R ≤ 2, W ≥ 2, C ≥ 2` düzeyindeki `Sonnet 5.5`/`Opus 5.5` görevlerinde Claude satırına eklenir; `CLAUDE_CODE_SUBAGENT_MODEL` yerine her çağrıda `model: haiku` öneren otomatik bir `Subagents:` satırıyla birlikte gelir. Düzenlemeler, tanı, doğrulama ve yargı ana modelde kalır. Kota seçimi, kalite iddiası değil.
- **`· Orchestrator: planner Neon high, executor Hydrogen high`** — `opusplan` görevlerinde ve Gemini 4 Carbon veya Neon adlandıran, `— not recommended` olmayan Antigravity satırına eklenir (AG2 modeli ve basamağı değişmez; Hydrogen/TG1 satırlarında yok). Settings → Models → Orchestrator altındaki belgelenmiş tek-ajan devir varsayılanları; paralel değil; daha büyük bir planlayıcı ve daha hızlı bir yürütücü, yalnızca satıcı bildirimi.
- **Kural SUB4** iki son ekin de CF1 performansını, eşitlikleri, rozeti veya `Evidence:` satırını değiştirmesini yasaklar; Opus+Sonnet yelpazesi (`SUB2`) bağımsız benchmark'lar gelene kadar parkta.

</details>

## Örnekler

`evals/routing/evals.json` içinden beş gerçek altın örnek; metin birebir. Çıktı İngilizcedir; promptlar her dilde olabilir. Tüm 78 altın örneği [örnek galerisinde](https://enzoo808.github.io/model-effort-router/gallery.html) incele.

<details>
<summary><b>eval x1 — Omniscience eşitliği; rozet OpenCode Free'ye gider</b></summary>
<br>

**Prompt:** Find out what three public sources say about the 2026 EU AI Act exemption thresholds for general-purpose models and summarise each source's position side by side

```text
Claude: Sonnet 5.5 · effort: high
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 GLM-5.3-Flash · effort: max
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: max
Evidence: Tie on Omniscience accuracy and Omniscience hallucination (Hydrogen high leads Omniscience hallucination alone): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives OpenCode Free.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

</details>

<details>
<summary><b>eval p1 — önceki OpenCode denemesi yetersiz kaldı; rozet Antigravity'de kalır</b></summary>
<br>

**Prompt:** The first OpenCode attempt at migrating these 30 files from the logging API v1 to v2 fell short — the v2 API changes error and async semantics so each caller needs a judgement call — redo it and make the test suite pass

```text
Claude: Sonnet 5.5 · effort: xhigh
Antigravity: ✅ RECOMMENDED AI · Gemini 4 Hydrogen · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 Gemini 4 Argon · effort: high
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: The OpenCode attempt fell short, so #2 escalates to Gemini 4 Argon (about 8.3% of the monthly allowance) and OpenCode Free cannot take the badge; Antigravity and Claude tie within 1.05 on TB 4.0 and FrontierCode-AA 2.0, so fixed order gives Antigravity (Hydrogen high).
Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

</details>

<details>
<summary><b>eval c1 — birbirini besleyen üç aşama; Claude <code>ultracode</code> mekanizmasıyla kazanır</b></summary>
<br>

**Prompt:** Stand up the new staging environment from scratch: Terraform it, deploy the 12 services, seed the data, run the smoke suite, and fix whatever does not come up.

```text
Claude: ✅ RECOMMENDED AI · Sonnet 5.5 · effort: xhigh · ultracode
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: #1 GLM-5.3-Flash · effort: max · #2 Muse Ember 1.1 · effort: max
OpenCode Free: DeepSeek V4.1 Flash 1214 Free · effort: max
Evidence: Three phases that feed each other (O=high): MECH1 decides for Claude, since ultracode has no counterpart on Antigravity or OpenCode and the terminal-tool row carries no clean direction.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
Ultracode: start the prompt with "ultracode:" to run only this task as a workflow — /effort ultracode (v2.1.284+) stays on for the whole session and spends your limits faster. Set the effort above separately; ultracode no longer changes it.
```

</details>

<details>
<summary><b>eval sub1 — salt-okuma keşfi <code>subagents:</code> son ekini ve <code>Subagents:</code> satırını ekler</b></summary>
<br>

**Prompt:** Across our 35-service monorepo (medium codebase, ~150k tokens), find and map every endpoint still reading the legacy session header, then migrate those 25 handlers to the new auth middleware and make the test suite pass.

```text
Claude: Sonnet 5.5 · effort: xhigh · subagents: Haiku 5.5 medium
Antigravity: ✅ RECOMMENDED AI · Gemini 4 Hydrogen · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: Tie within 1.05 on TB 4.0 and FrontierCode-AA 2.0: the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives Antigravity (Gemini 4 Hydrogen high).
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
Subagents: ask for Haiku 5.5 subagents for the read-only search (model: haiku per call); do not set CLAUDE_CODE_SUBAGENT_MODEL (forces custom subagents, edits included; not Explore). A quota choice, not a quality claim.
```

</details>

<details>
<summary><b>eval sub3 — <code>opusplan</code>, Antigravity satırına <code>Orchestrator:</code> son ekini ekler</b></summary>
<br>

**Prompt:** Design from scratch a new event-sourced ledger architecture for our 40 financial microservices — the hard part is settling the event schema, idempotency guarantees and snapshot-compaction invariants; once designed, rolling the adapter out across the 40 services is the same mechanical boilerplate repeated service by service behind a feature flag.

```text
Claude: ✅ RECOMMENDED AI · opusplan · plan: xhigh · execute: medium
⚠️ Effort does not carry over — after switching to execution mode set it manually with /effort medium.
Antigravity: Gemini 4 Carbon · effort: high · Orchestrator: planner Neon high, executor Hydrogen high
OpenCode: #1 Gemini 4 Argon · effort: high · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: opusplan is a mechanism the other arms lack (MECH1) and deep-reasoning at D=3 ties within 1.05, so Claude holds the badge.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

</details>

## Kurulum

Skill'in Python'a, Node'a veya API anahtarına ihtiyacı yoktur — bir metin ve JSON dosyaları klasörüdür.

<details open>
<summary><b>Claude Code — her proje</b> (önerilen)</summary>
<br>

Kullanıcı kapsamına kurar, böylece `/model-secici` bu makinedeki her projede çalışır.

```bash
git clone https://github.com/enzoo808/model-effort-router.git
cd model-effort-router
./install.sh                # macOS / Linux
```

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1   # Windows (PowerShell)
```

İki script de `skill/` klasörünü `~/.claude/skills/model-secici/` içine kopyalar (Windows: `%USERPROFILE%\.claude\skills\model-secici\`). Elle de yapabilirsin:

```bash
mkdir -p ~/.claude/skills/model-secici
cp skill/*.md skill/*.json ~/.claude/skills/model-secici/
ls ~/.claude/skills/model-secici
# SKILL.md  opencode-benchmarks.md  opencode-evidence.json  reference.md
```

`SKILL.md` doğrudan klasörde olmalı, alt klasörde değil. Sonra **yeni** bir Claude Code oturumu başlat ve `/model-secici <görevin>` çalıştır. *"Bu iş için hangi modeli kullanmalıyım?"* gibi düz sorularda da tetiklenir.

</details>

<details>
<summary><b>Claude Code — tek proje / ekibin</b></summary>
<br>

Skill'i deponun içine koy ki klonlayan herkes alsın:

```bash
mkdir -p .claude/skills/model-secici
cp /path/to/model-effort-router/skill/*.md /path/to/model-effort-router/skill/*.json .claude/skills/model-secici/
git add .claude/skills/model-secici && git commit -m "Add model-secici skill"
```

</details>

<details>
<summary><b>claude.ai / Claude Desktop</b> (yerel custom skill)</summary>
<br>

1. [En güncel sürümden](https://github.com/enzoo808/model-effort-router/releases/latest) `model-secici.zip` dosyasını indir ya da `.\build-claude-ai-zip.ps1` ile oluştur (zip sürüm zamanında üretilir, commit edilmez).
2. **claude.ai → Settings → Features** altında **kod yürütmenin** açık olduğundan emin ol.
3. **Custom Skills** altında **Upload**'ı seç ve zip'i yükle.
4. Bir sohbette *"hangi modeli kullanmalıyım: …"* ve ardından görevini yaz.

Planında kod yürütme yoksa [`claude-ai/instructions.tr.md`](claude-ai/instructions.tr.md) içindeki düz metin yedeğini kullan (Türkçe).

</details>

<details>
<summary><b>OpenCode Go</b> — cevaba göre hareket etmek</summary>
<br>

OpenCode'da skill mekanizması yoktur: `OpenCode:` satırından `#1`'i al ve uygula.

1. OpenCode'da modeli **`opencode-go/<model-id>`** olarak seç.
2. Eforu **`variant_cycle`** (`ctrl+t`) ile router'ın söylediği efor görünene kadar değiştir — ya da doğrudan `#variant` ile seç: `opencode run --model opencode-go/deepseek-v4.1-flash#high "…"` (aynı `provider/model#variant` biçimi ajan ve komut `model` alanlarında da çalışır; kök `model` ayarı varyant tutmaz). MiMo-V2.6 varyant sunmaz (düşünme her zaman açık), bu yüzden router `default` yazar.
3. `#1` hata verir veya yüklenirse `#2`'yi kullan. Go bir limitin dolduğunu söylerse ya da sonuç yetersiz kalırsa router'a söyle: her ücretli Go modeli aynı kotadan çeker, bu yüzden hâlâ neyin yardımcı olacağını söyler (Zen ücretsiz ikizi, Extra Usage veya Claude); yetersizlik yükseltir.

</details>

<details>
<summary><b>Claude Code — plugin (marketplace) olarak</b></summary>
<br>

```text
/plugin marketplace add enzoo808/model-effort-router
/plugin install model-secici@model-effort-router
```

Plugin skill'leri plugin adıyla ad alanına girer; kurulumdan sonra skill yeni oturumda `/model-secici:model-secici` olarak çalışır.

</details>

<details>
<summary><b>Güncelle · kaldır · sorun giderme</b></summary>
<br>

**Güncelle** — kullandığın yolu tekrarla. Klondan kurduysan: `cd model-effort-router && git pull && ./install.sh` (Windows: `git pull`, sonra `powershell -ExecutionPolicy Bypass -File .\install.ps1`).
**Kaldır** — `rm -rf ~/.claude/skills/model-secici` (Windows: `%USERPROFILE%\.claude\skills\model-secici` klasörünü sil).

| Belirti | Çözüm |
|---|---|
| `/model-secici` listede yok | **Yeni** bir oturum başlat — skill'ler açılışta yüklenir. `~/.claude/skills/model-secici/SKILL.md` dosyasının olduğunu kontrol et (`.../model-secici/skill/SKILL.md` değil). |
| Tek satırlık komut hiçbir şey çıkarmıyor | `curl` ve `tar`, `PATH`'inde olmalı; Windows'ta PowerShell satırını veya zip'i kullan. |
| `install.ps1` "running scripts is disabled" hatası veriyor | Bypass bayrağıyla çalıştır: `powershell -ExecutionPolicy Bypass -File .\install.ps1` |
| claude.ai yüklemeyi "invalid characters" diye reddediyor | Zip'i ileri eğik çizgi yazan `build-claude-ai-zip.ps1` ile oluştur. |
| Yalnızca bir `Clarify:` satırı yazıyor | Tasarım gereği: prompt belirsizdi. Soruyu yanıtla ve tekrar sor. |
| Düz bir soruda tetiklenmiyor | Açık `/model-secici …` komutunu kullan. |

</details>

## Model havuzu

**Claude kolu** — derinlik ve bağlama göre bir model ve bir efor:

| Model | Rol |
|---|---|
| **Haiku 5.5** | Küçük, sığ işler için hafif-kota seçimi (`D ≤ 1` okuma ve dönüştürme işleri) |
| **Sonnet 5.5** | Günlük iş, varsayılan başlangıç |
| **Opus 5.5** | Zor ajan tabanlı kod için amiral gemisi (`D = 3`) |
| **Opus 4.8** | Eski — yalnızca saldırgan güvenlik kapısı için tutulur (hızlı mod 30 Kasım 2026'da kaldırıldı) |
| **Fable 5.2** | Devasa ölçek (1000+ dosya) ve biyolojiye komşu Ar-Ge (`/fast` var) |
| **Mythos 5.2** | Gevşek korumalı Fable 5.2 — yalnızca Life Sciences Verification Program |

**OpenCode Go kolu** — **puanlanan 26 model**, katmanlara ayrılmış. Go'nun ücretli modelleri **tek** bir kotayı paylaşır (5 saatlik, haftalık ve aylık pencereler); her modelin aylık limiti o kotadaki ağırlığıdır, yani önemli olan kotanın o modelde kaç *gerçek* ajan görevi aldığıdır (Go Plus, USD 40, her limiti 2–4 kat artırır). Katman üyeliği **veriyle** belirlenir (Kural VR1: pay = 100 ÷ görev/ay, %2 tavanın altı = yol alınabilir); aşağıdaki görev sayıları 15 Aralık 2026 HF anlık görüntüsü ve 12 Aralık Arena sayfalarından gelir (Step 5 Preview vekili, Hy4 flash, DeepSeek 1214 p50 USD 0.15):

| Katman | Modeller | Rol |
|---|---|---|
| **Yol alınabilir** — varsayılan çiftler | Hy4 flash 3333 · Muse Ember 1.1 2000 · MiMo-V2.6-Flash 857 · DeepSeek V4.1 Flash 667 · GLM-5.3-Flash 316 · GLM-5.3 159 · GPT 6 Luna 150 · Hy4 105 · MiMo-V2.6-Pro 88 · Step 5 76 | Kotayla ayda 76–3.333 görev (pay %2 tavanının altında — VR1; Step 5 USD 60 promosyonunda Preview p50 USD 0.79 vekilini kullanır; Muse Ember 1.1 Türkiye'den çalışır durumda doğrulandı ve Meta Coğrafi Kullanım Politikası ile bölge sınırlı, Zen ücretsiz ikizi `opencode/muse-ember-1.1-free` 1M / 270k; Kural 15 `mimo-v2.6-flash-free` çekildi) |
| **Yalnızca gizli olmayan iş** | Muse Spark 1.3 100 | İşin gizli olmadığını söylersen sunulur — promptlar üzerinde eğitilir (Go eğitim uç noktalarını varsayılan olarak engeller; Meta API 16 Ara kaldırdı, `/zen/go/v1/models` listesinde yok) |
| **Premium** — yalnızca yükseltme | Qwen4 Max 8 · Qwen3.8 Max 9 · Kimi K3 11 · Grok 4.7 4 · Kimi K3.1 Pro 40 · GLM-5.4 15 · MiniMax M4 23 | Kotayla ayda 4–40 görev (VR1 tavanının üstünde — Kimi K3.1 Pro %2,5); yönlendirilen çiftte asla yok, yalnızca bildirilen bir yetersizlikten sonra `#2` |
| **Gemini (GM1)** — kaplama (yalnızca GM1, asla VR1 çift yuvası değil) | Gemini 4 Argon | Go'nun düz `gemini-4-argon`u (eğitimde kullanılmaz — docs/go), varsayılan olarak açık: altı satırda `D = 3` / `R = 3` için `#1` ve `D = 2` yetersizlik sonrası `#2`, `D ≤ 2` ve `R ≤ 2`'de asla değil; USD 15 limit (≈ 12 görev/ay, ~%8,3 pay; Google 15 Ara'da `gemini-4-argon`ı kullanımdan kaldırdı — Go eşdeğerliği doğrulanmadı) |
| **Puanlanmamış** — asla seçilmez | Qwen3.8 Flash | Bu ad altındaki her satır "Qwen3.8-Flash-Next", farklı bir açık ağırlıklı model; `n/p` |
| **Baskın olunan** | DeepSeek V4 Pro · MiniMax M3 · Kimi K2.7 Code · Qwen3.7 Plus · Claude Haiku 5.5 · Gemini 3.8 Flash | Puanlanır ve izlenir; hiçbir satır bunları üretmez |

> Efor, OpenCode'un o model için *gerçekten sunduğu* varyanttır (`low` / `high` / `max`, `xhigh` ya da `default`); asla reddedeceği bir değer yazılmaz. DeepSeek V4.1 Flash, GLM-5.3, GLM-5.3-Flash ve Muse Ember 1.1 `D ≤ 1` için `low`, `D ≥ 2` için `max` yazar (DeepSeek `high` sunulur, asla yazılmaz). DeepSeek'in limiti USD 100'dür (Go sayfası DeepSeek için Settings → Privacy → Regions altında **Global**'in seçilmesini de söyler; varsayılan bölgeler Avrupa ve ABD'dir). Go konsolu ve Zen'in ücretsiz ikizi (`DeepSeek V4.1 Flash 1214 Free`, sıfır kota, 200k / 32k) ikisi de **1214** sürümünü sunuyor (17 Ara 2026): AA'nın `/models/deepseek-v4-1-flash` (`Max`, II 40.6 @ USD 0.86 AA liste fiyatı, TB 4.1 %53.0, Omni v1.1 halüsinasyon %64.2), Vals TB 4.1 (%44.95) ve resmî TB 4.1 (%57.0) **1214** kullanır; AA TB 4.0, Vals TB 4.0, GDPval-AA, AA-LCR, MMMU-Pro, ARC-AGI-2, Zapier ve Arena Agent (15 Ara p50 USD 0.15 → `667 görev/ay`) **1017** yedeklemesinde kalır.

## Kontrol edebileceğiniz kanıtlar

> **Kanıt yönü ve denklik bandını belirler; yetenek profili hangi kanıtın geçerli olduğunu söyler; verimlilik, yeteneğin açık bıraktığı eşitlikleri çözer. Tek başına bir liderlik tablosu sırası hiçbir şeyi belirlemez.**

- **Artificial Analysis — Intelligence Index v5.0.2** (24 Kas 2026; 1 Ara 2026'da okundu; 16–17 Aralık 2026'da yenilendi; parantez içi USD/görev 1 Ara'da yeniden okundu — yalnızca Gemini 4 Argon değişti). AA Intelligence Index v5 ayrı sütunda yaşar; tüm v4.3.2 II / TB / USD-görev-başı rakamları **dondurulmuştur**; iki sürüm asla karşılaştırılmaz. MLCR-AA 15 Aralık 2026'da üç kol için yeni ölçekte yeniden okundu (eski ölçek satırları emekliye ayrıldı); AA-Briefcase / GDPval Elo kayması ve hassasiyet güncellemeleri uygulandı.
- **Vals — Terminal-Bench 4.0 / 4.1.** Vals'in TB 4.0 satırları TB sütununun kullandığı sürümü paylaşır; efor grafiği DeepSeek `max` ile `high`'ı ayırır. GLM-5.4 ve MiniMax M4 TB 4.0 satırları 15 Aralık 2026'da eklendi; TB 4.1, DeepSeek V4.1 Flash **1214**'ü %44.95 ile taşır (17 Aralık 2026'da okundu).
- **Resmî Terminal-Bench 4.1.** AA verisi artık TB 4.1 taşır (aynı 66 görev, güncellenmiş verifier'lar, skorlar ≤ 3 puan kaydı), ancak sağlayıcıya özgü ajan harness'ları kollar arasında farklıdır ve Claude yalnızca `max`'ta listelenir; bu yüzden resmî 4.1 yalnızca kol içi bir sağlamlık kontrolüdür — asla bir TB 4.0 satırının ikinci ölçümü değildir.
- **ARC Prize — ARC-AGI-2.** Yönlendirici basamağı satırları (15 Ara 2026'da okundu), üç kolun da satırı olduğu yerde `deep-reasoning` CF1'e bağlandı; Arena Agent karar verici değil, çünkü işaretli oran-dışı skoru performanstan çıkarılır.
- **Zapier AutomationBench 1.5.3 (`pass^5`).** 9 Aralık 2026'da alındı; ikinci `workflow-automation` ankrajı. Sonnet 5.5 `pass^5`: High 8 → XHigh 17 → Max 35 (USD 0.42 → 0.53 → 1.11).
- **Arena — Agent Arena, 12–15 Aralık 2026** (HF veri kümesi + Arena sayfaları, maliyet p50): 26 puanlanan model için bilgilendirici `tasks/mo` sütununu yeniler (`Step 5` Preview vekili USD 0.79 → promo USD 60 ile 76 görev/ay, `Hy4 flash` USD 0.03 → 3.333 görev/ay ve `DeepSeek 1214` p50 USD 0.15 → 667 görev/ay dahil); mevcut katman değişmedi, Kimi K3.1 Pro 40 görev / %2,5 ile Premium kalır.
- **Bağımsız kaynaklar yönü belirler:** Artificial Analysis, DeepSWE v1.1 (hata payıyla), Agent Arena, Vals, FrontierSWE v2, ARC-AGI, Gray Swan. Bir sağlayıcının aynı rakamı yeniden anması iki değil, bir sayıdır. **Yön için uyumlu iki bağımsız ölçüm gerekir**; tek bir ölçüm yalnızca `R = 3`'te karar verir. Efor basamakları arasında enterpolasyon yok; `n/p` bir cevaptır; AA Elo aralıkları eşitliği çözer; toplam endeks yalnızca verimlilik eşitlik bozmasına izin verir.
- **Sürüm nöbeti:** Go konsolu ve Zen'in `DeepSeek V4.1 Flash 1214 Free` ikizi ikisi de **1214** sürümünü sunuyor (17 Ara 2026). AA (`artificialanalysis.ai/models/deepseek-v4-1-flash`), Vals TB 4.1 ve resmî TB 4.1 yayımlanan yerlerde **1214** kullanır; AA TB 4.0, Vals TB 4.0, GDPval-AA, AA-LCR, MMMU-Pro, ARC-AGI-2, Zapier ve Arena Agent **1017** yedeklemesini korur (`scripts/revision_watch.py` eksik 1214 çıpalarını izler, ağ ister, CI'da değil). Çıpa başına sürüm etiketleri [kanıt sayfasında](https://enzoo808.github.io/model-effort-router/evidence.html).

Ham sayılar [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md), [`skill/opencode-evidence.json`](skill/opencode-evidence.json) ve [`skill/reference.md`](skill/reference.md) içindedir; [kanıt sayfası](https://enzoo808.github.io/model-effort-router/evidence.html) her yetenek satırının karşılaştırılan modellerini, VR1 perf/E değerlerini ve rozet hücrelerini gösterir. Bunlar denetim verisidir ve yönlendirmek için **asla yüklenmez**; bu da bir yönlendirme çağrısının token maliyetini düşük tutar.

## Doğrulama

`evals/routing/evals.json` deterministik bir regresyon kümesidir — **78 prompt** — saf regex'li bir değerlendiriciyle notlanır (döngüde LLM yok). Claude modelini ve eforunu, **iki OpenCode seçimini de** (model, efor, sıra), rozetin hangi tarafta olduğunu, anlamlı bir `Evidence:` satırını, prompt-eğitimi kapısı için istenen / yasak metni ve Kural OUT1'in blok sonu korumasını kontrol eder.

```bash
python evals/routing/grade_routing.py --selftest --results-dir /tmp/x   # altın örnekler vs değerlendirici
python scripts/check_policy_sync.py      # SKILL.md kural blokları == evals/policy/routing_policy.json
python scripts/check_opencode_pool.py    # havuz, Adım 4-OC satırları, rozet hücreleri, model varyantları, konsensüs ilk 4, PO1 sırası
python scripts/check_antigravity.py      # Antigravity kolu + CF1 rozet tablosu: kanıttan türetilir, SKILL.md, ayna ve §31'de eşit
python scripts/derive_antigravity_rows.py --selftest
python scripts/derive_badges.py --selftest
python scripts/derive_goldens.py --check # her altının rozeti, Antigravity satırı ve Evidence bayrakları cf1 spec'inden türer
python scripts/check_examples.py         # her işlenmiş örnek altınıyla uyuşur
python scripts/check_readme_facts.py     # sayılar, havuz boyutu, iteration, katman tabloları ve hero/social rakamları veriyle eşleşir
python scripts/build_evidence_page.py --check  # docs/evidence.html opencode-evidence.json ve türetme betikleriyle eşleşir
python scripts/build_gallery_page.py --check   # docs/gallery.html evals/routing/evals.json ile eşleşir
python scripts/check_mirror_rules.py     # her SKILL.md kural kimliği Türkçe aynada (claude-ai/) taşınır veya beyan edilir
```

Bunlar tam olarak [`checks.yml`](.github/workflows/checks.yml) dosyasının her push ve pull request'te çalıştırdıklarıdır. 78 deterministik regresyon promptu yönlendirme kurallarını korur; tetikleme değerlendirmesi bir vekildir (iç içe `claude -p` yapı ortamında kimlik doğrulayamaz).

**Durum (18 Aralık 2026, iteration-69):** Iteration-69 Kural **SUB3**'ü genişletir: Antigravity satırı, `opusplan` görevlerine ek olarak Gemini 4 Carbon veya Neon adlandırdığında ve `— not recommended` olmadığında da `· Orchestrator: planner Neon high, executor Hydrogen high` ekini alır (Hydrogen/TG1 satırlarında yok; AG2 modeli/basamağı ve SUB4 değişmedi; 19 altın örneğe ek eklendi, soğuk koşu listesi `evals/routing/results/iteration-69/coldrun-list.md`, çalıştırılmadı). Önceki: iteration-68 Kural **E12**'yi ekler (`Fable 5.2` `high` yazar, asla `xhigh` yazmaz; AA v5.0.2 `high` 61.87 vs `xhigh` 62.22, +%63 maliyetle +0.34; `max` yalnız M1 ile; `Opus 5.5` 51.79 vs 57.52 ile `xhigh` korur), 1000+ dosya kapısını, A1'i, UC1'i (Fable'da `high · ultracode`) ve altın örnek `fa1`'i günceller (78 eval; soğuk koşu listesi `evals/routing/results/iteration-68/coldrun-list.md`, çalıştırılmadı) ve 40 hücreli rozet ayrım çalışmasını `skill/opencode-benchmarks.md` §41'e kaydeder. Önceki: iteration-67 beşinci çıktı satırını, **`OpenCode Free:`** (Kural **FR2**), ekledi: iki kanıtlanmış eğitim-yok Zen ücretsiz ikizinden birini (`DeepSeek V4.1 Flash 1214 Free` 200k/32k veya `Muse Ember 1.1 Free` 1M/270k; `derive_opencode_rows.py` tarafından VR1 perf/kapsam ile pay yok sayılarak türetilir, eşitlik < 1.5 → geniş sınırlı Ember) adlandırır. `FR`, CF1'e dördüncü kol olarak girer; sabit sıra `FR › OC › AG › CL` olur (**40** rozet hücresinin **15**'inde ilk kol değişti; **78** eval'in **29**'unda rozet `FR`'de; Adım 7 Kural 10 ikiz cümlesini çıkardı, Kural 16 geri çekildi, Kural 17 kompakt `Free lane:` otomatik satırını ekledi; ücretli `#1/#2` mantığı değişmedi). Önceki: iteration-66 yalnızca E1 gerekçesini AA v5.0.2 ile yeniledi; iteration-65 >%60 Omniscience v1.1 halüsinasyon kapısını, Step 5 ile Hy4 flash'ı (26 model) ve AG2 `D = 3` yüksek-perf eşitlik bozmasını ekledi (1214 yayımlanmayan çıpalarda **1017** yedekleme etiketli kalır). Tam geçmiş: [`CHANGELOG.md`](CHANGELOG.md).

<details>
<summary><b>Bilinen sınırlar, açıkça</b></summary>
<br>

- **Tetikleme değerlendirmesi bir vekildir.** Gerçek sayı için `evals/trigger/run_trigger.py` betiğini oturum açmış bir terminalden çalıştır.
- **Biyoloji kapısı `high` efora sabittir.** Sınıflandırıcıları araştırma görevlerini engelleyebilir; ilk işaretlenen istekte Claude Code oturumu Opus 5'e taşır, sonraki biyoloji işaretli istekler reddedilir.
- **1000+ dosya kapısı normal D basamağını `high` tavanıyla kullanır (Kural E12).** Fable 5.2'yi sabitler, `D=3`'te `high` verir (`max` yalnız M1 ile).
- **Fiyatlar, limitler ve eğitim koşulları tarihlidir.** Bir anlık görüntüdür ve OpenCode Go bunları değiştirebilir — birincil kaynaklı düzeltmeler en değerli katkıdır.
- **Rozet hangi modelin en iyi olduğunu söyler, hangi kotayı harcayacağını değil.** Antigravity veya Claude satırı temiz önde gidiyorsa, OpenCode kotan daha dolu olsa bile rozet oraya gider; limitin dolduğunu söyle, o kol karşılaştırmadan çıkar.
- **Yönlendirme için yalnızca `SKILL.md` doğruluk kaynağıdır**; `claude-ai/` yedeği elle eşitlenen bir türevdir.

</details>

## SSS

<details>
<summary><b>model-effort-router nedir?</b></summary>
<br>
Görevi puanlayan, bağımsız benchmark'ları kontrol eden ve beş satırda cevap veren bir Claude skill'idir: bir Claude modeli × eforu, bir Antigravity Gemini 4 modeli ve basamağı, sıralı iki OpenCode Go seçimi, bir `OpenCode Free:` Zen ikizi (Kural FR2) ve bir `Evidence:` cümlesi — sonra bir ekosistemi ✅ RECOMMENDED AI olarak işaretler. Görevi asla çalıştırmaz.
</details>

<details>
<summary><b>Claude Code'a ya da claude.ai'a nasıl kurarım?</b></summary>
<br>
Claude Code: [Hızlı başlangıç](#hızlı-başlangıç) tek satırını çalıştır ya da depoyu klonla ve `./install.sh` (Windows'ta `install.ps1`) çalıştır. claude.ai: kod yürütmeyi aç, ardından en güncel `model-secici.zip` dosyasını Settings → Features → Custom Skills altına yükle. Doğrulama adımıyla iki yol da [Kurulum](#kurulum) bölümünde.
</details>

<details>
<summary><b>Görevimi çalıştırır mı? API anahtarı gerektirir mi?</b></summary>
<br>
Hayır, yalnızca yönlendirir — kullanılacak modeli ve eforu yazar, görevi Claude, Antigravity veya OpenCode'da kendin çalıştırırsın. API anahtarı da gerekmez: skill bir metin ve JSON dosyaları klasörüdür — Python, Node veya API anahtarı yok. OpenCode Go planı isteğe bağlıdır ve yalnızca `OpenCode:` satırına göre hareket etmek istersen gerekir.
</details>

<details>
<summary><b>✅ RECOMMENDED AI rozeti nasıl belirlenir?</b></summary>
<br>
Kural CF1, Claude satırını, Antigravity satırını, OpenCode `#1`'i ve OpenCode Free'yi (`FR`, Kural FR2) görevin kendi ankrajlarında her satırın çalıştığı basamakta karşılaştırır. Temiz öncülük, her rakibe karşı ≥ 1.05× performans ve en az iki uyuşan ankraj (hiçbiri karşıt değil) ister; diğer her şey OpenCode Free, OpenCode, Antigravity, Claude sırasına giden bir eşitliktir — `D = 3`'te Kural TL1 `perf < best / 1.5` olan puanlanmış kolu eşitlikten veya sabit sıra rozetinden eler. Bkz. [Nasıl karar verir](#nasıl-karar-verir).
</details>

<details>
<summary><b>Hangi modelleri kapsar?</b></summary>
<br>
Altı Claude modeli (Haiku 5.5, Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2, Mythos 5.2), katmanlarda 26 puanlanan OpenCode Go modeli ve Antigravity'de Gemini 4 Neon / Carbon / Hydrogen. Muse Ember 1.1 Türkiye'den çalışır durumda doğrulandı (Meta Coğrafi Kullanım Politikası yine sınırlı bölgeler listeler). Tam liste [Model havuzu](#model-havuzu) bölümünde.
</details>

<details>
<summary><b>Alt ajanları (subagents) veya Orchestrator'ı önerir mi?</b></summary>
<br>
Evet, mevcut satırların içinde isteğe bağlı kota/mekanizma son ekleri olarak — asla kalite iddiası olarak değil, çünkü ana+ucuz-alt-ajan veya Orchestrator çiftlerinin bağımsız ölçümü yok. Claude Sonnet 5.5 veya Opus 5.5 iken (`D ≥ 2`, `R ≤ 2`, `W ≥ 2`, `C ≥ 2`) `agentic-code`, `long-context` veya `research-synthesis` üzerinde salt-okuma keşif aşaması varsa `· subagents: Haiku 5.5 medium` ve her çağrıda `model: haiku` öneren ( `CLAUDE_CODE_SUBAGENT_MODEL` yerine) otomatik bir `Subagents:` satırı ekler. Görev `opusplan`'a yönleniyorsa veya Antigravity satırı `— not recommended` olmadan Gemini 4 Carbon veya Neon adlandırıyorsa Antigravity satırı AG2 modelini veya basamağını değiştirmeden `· Orchestrator: planner Neon high, executor Hydrogen high` ekler; Hydrogen ve TG1 satırlarında yoktur. Kural SUB4 iki son ekin de CF1 performansını, eşitlikleri, rozeti veya `Evidence:` satırını etkilemesini yasaklar; Opus+Sonnet yelpazesi (`SUB2`) bağımsız benchmark'lar gelene kadar parkta.
</details>

<details>
<summary><b>Claude'un 5 saatlik penceresini ve OpenCode Go kotasını nasıl korur?</b></summary>
<br>
Bu prompt için her kolda en uygun modeli seçer, bağımsız benchmark'larla karşılaştırır; her kolun içinde görevin yetenek sınırında kalan en düşük kotayı harcayan model × eforla başlar ve premium modelleri yalnızca yükseltme olarak tutar. Go'nun ücretli modelleri tek kotayı paylaşır, bu yüzden model değiştirmek kotayı doldurmaz; limitin dolduğunu söyle, o kol karşılaştırmadan çıkar.
</details>

<details>
<summary><b>Sohbetim yönlendiricinin cevabından sonra kendi önerisini ekliyor. Ne yapmalıyım?</b></summary>
<br>
Rozet yönlendiricinin önerisidir ve sohbet modelleri bazen kendi yorumlarını ekler. claude.ai **Settings → Preferences** (veya Project instructions) altına şu cümleyi ekle: *"After a model-secici answer, add no comment, advice or summary; reply with the code block only and never recommend a different model."* Çelişki tekrarlanırsa ekran görüntüsüyle issue olarak bildir.
</details>

<details>
<summary><b>Benchmark verisi ne kadar güncel?</b></summary>
<br>
Yönlendirme politikası **iteration-69** (18 Aralık 2026) ve AA Intelligence Index sütunu **v5.0.2** (24 Kas 2026, 17 Ara 2026'da yenilendi); fiyatlar, limitler ve eğitim koşulları satır bazında tarihlidir. Bkz. [Kontrol edebileceğiniz kanıtlar](#kontrol-edebileceğiniz-kanıtlar).
</details>

## Depo haritası

```text
skill/                       Skill'in kendisi — yönlendirirken yalnızca SKILL.md okunur
  SKILL.md                   Yönlendirme kuralları (tek doğruluk kaynağı)
  opencode-benchmarks.md     OpenCode kanıtı, model başına, kaynaklarıyla
  opencode-evidence.json     Kontrollerin türettiği makine-okunabilir kanıt
  reference.md               Claude fiyatları, limitler, benchmark notları (denetim verisi)
evals/                       Regresyon kümesi, değerlendirici, politika aynası, son koşu geçmişi
scripts/                     Tutarlılık kontrolleri ve kanıt araçları (revision_watch.py dahil)
docs/                        Pages sitesi, nasıl çalışır, varlıklar + DESIGN.md, lansman notları
claude-ai/                   Kod yürütme kapalıyken düz metin yedeği
install.sh · install.ps1     Claude Code için tek komutla kurulum
.github/                     CI kontrolleri, issue formları, PR şablonu
CHANGELOG.md                 Her politika iteration'ı, en yenisi başta
```

## Katkı

Model özellikleri, fiyatlar, limitler, eğitim koşulları, efor varsayılanları veya **benchmark kayıtları** için düzeltmeler çok değerlidir — birincil kaynağı göster ve sayının yanına harness, efor ve tarihi yaz. Kural değişiklikleri yukarıdaki kontrolleri yeşil tutmalıdır. Bkz. **[CONTRIBUTING.md](CONTRIBUTING.md)**. Hata bildirimleri ve veri düzeltmeleri issue formlarını kullanır; sorular ve yönlendirme sonuçları [Discussions](https://github.com/enzoo808/model-effort-router/discussions) bölümüne bekleriz.

## Lisans

MIT — bkz. [LICENSE](LICENSE).

<div align="center">
<br>

*Claude, Antigravity, OpenCode Go ve OpenCode Free arasında yeteneğe göre yönlendirir ve her aboneliğin limitlerini korur.*

</div>
