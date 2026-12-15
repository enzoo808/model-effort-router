<div align="center">

<img src="docs/assets/hero.svg" alt="model-effort-router — Claude, Antigravity ve OpenCode Go için göreve en uygun model ve efor. Yönlendirir, çalıştırmaz." width="100%">

<br>

[![checks](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml/badge.svg)](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/lisans-MIT-3fb950?style=flat-square)](LICENSE)
[![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-d2a8ff?style=flat-square)](#-kurulum)
[![claude.ai](https://img.shields.io/badge/claude.ai-custom_skill-58a6ff?style=flat-square)](#-kurulum)
[![OpenCode Go](https://img.shields.io/badge/OpenCode-Go-3fb950?style=flat-square)](#-kurulum)
[![Policy](https://img.shields.io/badge/politika-iteration--59-8b949e?style=flat-square)](CHANGELOG.md)
[![Regression evals](https://img.shields.io/badge/regresyon_eval-84-8b949e?style=flat-square)](#-doğrulama)

**[Hızlı başlangıç](#-hızlı-başlangıç)** · **[Kurulum](#-kurulum)** · **[Cevabı oku](#-cevabı-okumak)** · **[Nasıl karar verir](#-nasıl-karar-verir)** · **[Örnekler](#-kullanım-örnekleri)** · **[Kanıt](#-hisle-değil-kanıtla)** · **[Değişiklik günlüğü](CHANGELOG.md)** · **[🇬🇧 English](README.md)**

</div>

<br>

> ### Bir görev yapıştır. Hangi model ve eforda çalıştıracağını öğren.
> **Claude** için, **Antigravity** (Google AI Pro, izin verildiğinde) için *ve* **OpenCode Go** planın için — ayrıca hangisini kullanacağını. Görevi asla çalıştırmaz, yalnızca yönlendirir.

**Hangi Claude modelini ve eforunu kullanmalıyım?** **Sonnet mi Opus mu, hangi efor?**, **OpenCode Go model seçimi** ve **Antigravity'de Gemini 4 Neon / Carbon / Hydrogen** aynı cevaba çıkar: `model-effort-router` görevi puanlar, bağımsız benchmark'larla karşılaştırır ve dört satırda cevap verir — bir Claude modeli ve eforu, bir Antigravity Gemini modeli ve kademesi, sıralı iki OpenCode Go seçimi ve bir `Evidence:` cümlesi. Görevi asla çalıştırmayan, yalnızca yönlendiren bir [Claude skill](https://docs.claude.com/en/docs/claude-code/skills)'idir. Çıktısı İngilizcedir ve her dilde yazılmış prompt'u yönlendirir. Model seçimini refleksle, her seferinde en büyüğüyle yapmak gerçekten tükenen iki şeyi eritir — **Claude'un 5 saatlik penceresini** ve **OpenCode Go'nun tüm modellerce paylaşılan aylık kotasını** — bu yüzden her kol için bu prompt'a en uygun modeli bağımsız benchmark'larla karşılaştırarak seçer; her kolun içinde eşiği geçen en düşük kotalı model × eforu kullanır.

<div align="center">
<img src="docs/assets/demo.svg" alt="Terminal demosu: 40 dosyalık refactor Antigravity'ye (Hydrogen high) gider; prod'daki race condition HLE-Diamond, CritPt v2 ve ARC-AGI-2'de 1,05 içinde eşitlenir ve sabit sıra Antigravity'yi (Gemini 4 Neon xhigh) verir" width="860">
</div>

<br>

## ⚡ Hızlı başlangıç

<div align="center">
<img src="docs/assets/steps.svg" alt="Adım 1: skill'i Claude Code için kur (./install.sh) ya da claude.ai zip'ini yükle. Adım 2: yeni bir Claude Code oturumu aç. Adım 3: /model-secici yaz ve görevini ekle — cevap Claude, Antigravity ve OpenCode Go'yu kapsar; Antigravity ve OpenCode için ayrı kurulum gerekmez." width="860">
</div>

<br>

Sistemine uyan satırı seç. İkisi de skill'i `~/.claude/skills/model-secici` içine kurar:

**macOS / Linux — klonlamaya gerek yok:**

```bash
mkdir -p ~/.claude/skills/model-secici && curl -fsSL https://github.com/enzoo808/model-effort-router/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components=2 -C ~/.claude/skills/model-secici model-effort-router-main/skill
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/enzoo808/model-effort-router.git; cd model-effort-router; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

`-ExecutionPolicy Bypass` yalnızca bu tek çalıştırma için geçerlidir; Windows'un varsayılan politikası yerel betikleri çoğunlukla engeller.

Sonra **yeni** bir Claude Code oturumu aç ve sor:

```text
/model-secici  Ödeme modülünü şu 40 dosyada yeni idempotency-key API'sine geçir ve testleri geçir
```

Hepsi bu. Başka bir yol mu istiyorsun (claude.ai, tek bir proje ya da cevabı OpenCode'da uygulamak)? Aşağıdaki **[Kurulum](#-kurulum)** bölümüne bak. Bir şey mi çalışmıyor? **[Sorun giderme](#sorun-giderme)**.

<br>

## ✨ Ne elde edersin

<table>
<tr>
<td width="33%" valign="top">

### 🔀 Üç kol, tek cevap
Bir **Claude** seçimi, bir **Antigravity** Gemini modeli, sıralı **iki OpenCode modeli** (`#1`, `#2`) — her biri *kendi* eforuyla — ve **tek** ✅ öneri.

</td>
<td width="33%" valign="top">

### 🧮 Hesaplanan rozet
Rozet, *bu* prompt için en iyi çalışan modele gider: Claude satırı, Antigravity satırı ve OpenCode `#1` görevin kendi benchmark'larında, her birinin koştuğu kademede karşılaştırılır (Kural CF1). Temiz öncelik en az iki uyuşan çıpada ≥ 1,05× ve çelişen yok demektir; tek uyumlu çıpa yalnızca `R = 3`'te karar verir (`low-confidence`), diğer tüm eşitlikler fiyatla değil sabit sırayla (OpenCode, Antigravity, Claude) çözülür.

</td>
<td width="33%" valign="top">

### 💸 Kotayı gözeten
Her kolun içinde gerçekten tükenenleri korur: Claude'un 5 saatlik penceresi ve Go'nun **paylaşılan kotası**. Premium modeller yalnızca yükseltme içindir.

</td>
</tr>
<tr>
<td valign="top">

### 🔬 Kanıta bağlı
Bir benchmark yalnızca görevin ihtiyacını ölçüyorsa sayılır ve bir yön için **birbirinden bağımsız, uyumlu iki ölçüm** gerekir.

</td>
<td valign="top">

### 🔒 Varsayılan gizli
İstemi kaydeden ya da eğitimde kullanan modeller, *sen* "gizli değil" demedikçe dışarıda kalır.

</td>
<td valign="top">

### ✅ Doğrulanabilir
84 deterministik regresyon promptu, regex tabanlı bir not verici ve CI'da koşan tutarlılık kontrolleri — bkz. [Doğrulama](#-doğrulama).

</td>
</tr>
</table>

<details>
<summary><b>Sıradan bir "model seçici"den farkı</b></summary>

<br>

| | Sıradan "model seçici" | **model-effort-router** |
|---|---|---|
| **Kapsam** | Tek sağlayıcı, bir model adı | **Üç kol**, model **ve efor seviyesi**, yan yana |
| **Çıktı** | "En güçlü modeli kullan" | Claude seçimi + Antigravity seçimi + sıralı iki OpenCode seçimi (kendi eforlarıyla) + **tek** öneri |
| **Dayanak** | His, liderlik tablosu sırası | **Göreve bağlı kanıt**, önce karşılaştırılabilirlik |
| **Maliyet modeli** | "Ucuz olan iyidir" | 5 saatlik pencere ve **Go'nun paylaşılan kotası** |
| **Risk** | Korkutucu iş için büyük model | **Risk model katmanını değil, insan denetimini artırır** — pahalı model değil, inceleme notu alırsın |
| **Gizlilik** | Düşünülmez | **Varsayılan gizli** |
| **Dürüstlük** | Hep emin konuşur | `low-confidence` işaretler, tahmin yerine `n/p` (yayımlanmamış) der, efor basamakları arasında enterpolasyon yapmaz |

</details>

<br>

## 🚀 Kurulum

### Başlamadan önce

| Gerekenler | Neden |
|---|---|
| **[Claude Code](https://docs.claude.com/en/docs/claude-code/quickstart)** *ya da* **code execution** açık bir **claude.ai** Pro / Max / Team / Enterprise planı | Skill, Claude'un içinde çalışır. |
| `git` *(yalnızca klonlama yolları için)* | Yukarıdaki tek satır ve zip için git gerekmez. |
| Bir **OpenCode Go** planı *(isteğe bağlı)* | Yalnızca `OpenCode:` satırını *uygulamak* istersen. Router onsuz da çalışır. |

Skill'in kendisi Python, Node ya da API anahtarı istemez — metin ve JSON dosyalarından oluşan bir klasördür.

### Yolunu seç

<details open>
<summary><b>① Claude Code — her proje için</b> (önerilen)</summary>

<br>

*Kullanıcı kapsamında* kurar; `/model-secici` bu makinedeki her projede çalışır.

```bash
git clone https://github.com/enzoo808/model-effort-router.git
cd model-effort-router
./install.sh                # macOS / Linux
```

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1   # Windows (PowerShell)
```

İki betik de `skill/` klasörünü `~/.claude/skills/model-secici/` içine kopyalar (Windows: `%USERPROFILE%\.claude\skills\model-secici\`). Ya da elle:

```bash
mkdir -p ~/.claude/skills/model-secici
cp skill/*.md skill/*.json ~/.claude/skills/model-secici/
```

**Doğrula** — `SKILL.md` doğrudan bu klasörde olmalı (alt klasörde değil):

```bash
ls ~/.claude/skills/model-secici
# SKILL.md  opencode-benchmarks.md  opencode-evidence.json  reference.md
```

Şimdi **yeni bir Claude Code oturumu başlat** (skill'ler açılışta yüklenir) ve `/model-secici <görevin>` yaz.
*"Bunun için hangi modeli kullanmalıyım?"* gibi düz sorularla da tetiklenir.

</details>

<details>
<summary><b>② Claude Code — tek proje / ekip için</b></summary>

<br>

Skill'i *deponun içine* koy; depoyu klonlayan herkes alır:

```bash
mkdir -p .claude/skills/model-secici
cp /path/to/model-effort-router/skill/*.md /path/to/model-effort-router/skill/*.json .claude/skills/model-secici/
git add .claude/skills/model-secici && git commit -m "Add model-secici skill"
```

</details>

<details>
<summary><b>③ claude.ai / Claude Desktop</b> (yerel custom skill)</summary>

<br>

1. `model-secici.zip`'i [son release](https://github.com/enzoo808/model-effort-router/releases/latest) sayfasından indir ya da `.\build-claude-ai-zip.ps1` ile üret (zip yalnız release'de üretilir, depoya işlenmez).
2. **claude.ai → Settings → Features** sayfasında **code execution**'ın açık olduğundan emin ol.
3. **Custom Skills** altında **Upload**'u seç ve zip'i yükle.
4. Bir sohbette *"şunun için hangi modeli kullanmalıyım: …"* diye sor ve görevini ekle.

Planında code execution yok mu? [`claude-ai/instructions.tr.md`](claude-ai/instructions.tr.md) içindeki düz metin yedeğini kullan.

</details>

<details>
<summary><b>④ OpenCode Go</b> — cevabı uygulamak</summary>

<br>

OpenCode tarafında skill mekanizması yok: router yalnızca bir `OpenCode:` satırı yazar, sen uygularsın.

1. Satırdaki `#1`'i al, örneğin `DeepSeek V4.1 Flash · effort: max`.
2. OpenCode'da modeli **`opencode-go/<model-id>`** olarak seç.
3. Router'ın yazdığı efor görünene kadar **`variant_cycle`** (`ctrl+t`) ile eforu değiştir — ya da doğrudan `#variant` ile seç: `opencode run --model opencode-go/deepseek-v4.1-flash#high "…"` (aynı `provider/model#variant` biçimi ajan ve komut `model` alanlarında da geçerli; kök `model` ayarı varyantı tutmaz).
   MiMo-V2.6'nın varyantı yoktur (düşünme hep açık), bu yüzden router `default` yazar ve çevrilecek bir şey olmaz.
4. `#1` hata verir ya da aşırı yüklüyse `#2`'yi kullan. Go bir limite ulaştığını söylerse ya da sonuç yetersiz kaldıysa router'a söyle ([Prompt nasıl yazılır](#prompt-nasıl-yazılır)): ücretli Go modellerinin hepsi aynı kotadan yer, bu yüzden hâlâ işe yarayanı söyler (bir Zen ücretsiz ikizi, Extra Usage ya da Claude); yetersizlikte yükseltir.

</details>

<details>
<summary><b>⑤ Claude Code — eklenti (marketplace) olarak</b></summary>

<br>

```text
/plugin marketplace add enzoo808/model-effort-router
/plugin install model-secici@model-effort-router
```

Eklenti skill'leri eklenti adıyla ad alanına girer; kurulumdan sonra skill yeni oturumda `/model-secici:model-secici` olarak çalışır.

</details>

### Güncelle · kaldır

**Güncelle** — kullandığın yolu tekrarla. Tek satırla mı kurdun? Hızlı başlangıçtaki komutu yeniden çalıştır. Klondan mı kurdun?

```bash
cd model-effort-router && git pull && ./install.sh
```

Windows'ta `git pull` yap, sonra `powershell -ExecutionPolicy Bypass -File .\install.ps1` komutunu yeniden çalıştır.

**Kaldır:**

```bash
rm -rf ~/.claude/skills/model-secici
```

Windows'ta `%USERPROFILE%\.claude\skills\model-secici` klasörünü sil.

### Sorun giderme

| Belirti | Çözüm |
|---|---|
| `/model-secici` listede yok | **Yeni** bir oturum başlat — skill'ler açılışta yüklenir. Sonra `~/.claude/skills/model-secici/SKILL.md` dosyasının var olduğunu kontrol et (`.../model-secici/skill/SKILL.md` değil). |
| Tek satır hiçbir şey çıkarmıyor | `curl` ve `tar` `PATH`'inde olmalı; Windows'ta PowerShell satırını ya da zip'i kullan. |
| `install.ps1` \"running scripts is disabled\" hatası veriyor | Bypass bayrağı olmadan çalıştırmışsın: `powershell -ExecutionPolicy Bypass -File .\install.ps1` |
| claude.ai yüklemeyi "invalid characters" diye reddediyor | Zip'i `build-claude-ai-zip.ps1` ile üret; düz bölü yazar. Windows'un kendi araçlarıyla yapılan zip'ler ters bölü kullanır. |
| Yalnızca bir `Clarify:` satırı yazıyor | Tasarım gereği: prompt belirsizdi. Soruyu cevapla ve yeniden sor — bkz. [prompt nasıl yazılır](#prompt-nasıl-yazılır). |
| Düz bir soruda tetiklenmiyor | Açık `/model-secici …` komutunu kullan. |

<br>

## 🔎 Cevabı okumak

```text
Claude:   Sonnet 5.5 · effort: xhigh
Antigravity: ✅ RECOMMENDED AI · Gemini 4 Hydrogen · effort: high
OpenCode: #1 DeepSeek V4.1 Flash · effort: max · #2 GLM-5.3-Flash · effort: max
Evidence: Tie within 1.05 on TB 4.0 and FrontierCode-AA 2.0: the fixed order OpenCode, Antigravity, Claude gives Antigravity (Gemini 4 Hydrogen high).
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); …
```

| Satır | Ne söyler |
|---|---|
| `Claude:` | Claude'u seçersen kullanacağın tek Claude modeli ve eforu (SUB1 altında `R ≤ 2`, `W ≥ 2`, `C ≥ 2` ile salt-okunur keşif fazı varsa `· subagents: Haiku 5.5 medium` ekler). |
| `Antigravity:` | Bir Gemini 4 modeli ve seçici kademesi (`Neon` / `Carbon` / `Hydrogen`); her zaman — yönlendirici yalnız önerir, bu yüzden satır prompt'un orada çalışamayacağı gibi okunmaz (`opusplan` görevlerinde SUB3 altında `· Orchestrator: planner Neon high, executor Hydrogen high` ekler). Bir kapı tetiklenirse (saldırgan güvenlik, biyoloji, bilgisayar kullanımı, gecikme-bağlı iş, 512k üstü bağlam ya da gizli işte `AG-OPT: unconfirmed`) satır `— not recommended: <gerekçe>` ile biter ve rozeti alamaz; yalnız yalnız-Claude araçları (TG1) `use Claude` yazar. `AG-OPT: confirmed` ile gelir — kolu gizli iş için yeniden önerilmez yapmak için `SKILL.md`'de `unconfirmed` yap. |
| `OpenCode:` | Sıralı **iki** Go modeli — `#1` seçimdir, `#2` yedek adaydır (`#1` hata verir ya da aşırı yüklüyse onu kullan) — her biri OpenCode'un o model için gerçekten sunduğu eforla (`low` / `high` / `max`, `xhigh` ya da `default`). |
| `✅ RECOMMENDED AI` | Bu prompt için modeli en iyi çalışan ekosistem (Kural CF1). Tam olarak bir rozet; **her cevap yine dört satırı da yazar ve durur** (Kural OUT1: son satırdan sonra öneri, yorum, çeviri veya soru yok). |
| `Evidence:` | Önde olan kolu ve benchmark'ı söyleyen tek cümle. `low-confidence` = `R = 3`'te tek uyumlu çıpa önceliği; `tie` = %5 içinde, puanlanmamış veya `R ≤ 2`'de tek/çelişen çıpa (sabit sıra OpenCode, Antigravity, Claude; `D = 3`'te Kural TL1 `perf < best / 1.5` kalan puanlanmış kolları eler; tek-çıpa liderini ≤ 12 kelimede adlandırır). |
| *Ek satırlar* | Yalnızca önemliyse eklenir: yüksek riskte insan inceleme notu, DeepSeek'in yoğun saat fiyatı, `/fast` uygunluğu, `Ultracode:` veya `Subagents:` ipucu, veri-politikası uyarıları. |
| `Clarify:` | Prompt yönlendirmek için fazla belirsizse yukarıdakilerin hepsinin yerine. |

*(Skill çıktısı İngilizcedir; promptu hangi dilde yazarsan yaz yönlendirir.)*

> **Claude satırı `· ultracode` ile bitiyorsa** router bir `Ultracode:` satırı ekler. Sonra Claude Code'da çalıştıracağın promptun başına `ultracode:` yaz; böylece *yalnızca o görev* iş akışı olarak çalışır. `/effort ultracode` ise oturum boyunca açık kalır ve limitlerini daha hızlı tüketir. Bayrak yalnız 30 dakikayı aşan ve ya 100+ birimin her biri yargı gerektiren ya da üç iş yükünün birbirini beslediği (bir derleme, bir veri backfill'i, dağıtılmış sonuca karşı bir kontrol) işlerde çıkar — değişiklikten sonra CI koşturmak ve README veya CHANGELOG güncellemek faz sayılmaz.

### Prompt nasıl yazılır

Router, sözlerinden dört şeyi puanlar: Risk (**R**), Derinlik (**D**), Genişlik (**W**) ve Bağlam (**C**). Bu yüzden şunları söyle:

- **Ne ve ne kadar büyük** — yalnızca "refactor" değil, "40 dosya", "400 sayfa", "200 yorum".
- **Bitmiş hali nasıl görünür** — "test paketi geçsin", "tek bir mutabakat tablosu".
- **Riskler** — "bu gece prod'a gidiyor", "etiketler baskıya gidiyor".

Cevabı değiştiren sözler:

| Söyle | Etki |
|---|---|
| *"bu iş gizli değil"* | İstemleri saklayan ya da eğitimde kullanan GPT 6 Luna, Muse Spark 1.3 ve Gemini 4 Argon'u açar. Üslupla asla varsayılmaz. |
| *"önceki bir OpenCode denemesi yetersiz kaldı"* | Yükseltir: `#2` premium bir OpenCode modeli olur. Rozet OpenCode'daysa ve `D ≥ 2`'yse Claude'a geçer; Antigravity ya da Claude önceliği değişmez. |
| *"Go kotam doldu"* (ya da dolmak üzere) | Go modelini değiştirmek işe yaramaz: hepsi tek kotadan yer. `Evidence:` işe yarayanı söyler — bir Zen ücretsiz ikizi, Extra Usage (krediden ödenir) ya da Claude satırı. |

<br>

## 🧭 Nasıl karar verir

```mermaid
flowchart LR
    P(["görevin"]) --> G0{"Adım 0<br/>kalite kapısı"}
    G0 -- belirsiz --> C[/"tek Clarify: satırı"/]
    G0 -- net --> G1["Adım 1<br/>sert kapılar"]
    G1 --> S["Adım 2–3<br/>yetenek profili<br/>+ R · D · W · C"]
    S --> A["Adım 4<br/>Claude model × efor"]
    S --> B["Adım 4-OC<br/>iki OpenCode modeli,<br/>her biri kendi eforuyla"]
    A --> E["Adım 5<br/>kanıt · denklik<br/>· baskınlık"]
    B --> E
    E --> R(["Adım 6 — tek ✅ rozet<br/>+ Evidence cümlesi"])
    R --> Q["Adım 7<br/>kota ve veri-politikası<br/>korumaları"]
```

Her görev dört eksende, 0–3 arası puanlanır:

| Eksen | Hangi soruyu cevaplar | Neyi belirler |
|---|---|---|
| **R** — Risk | Yanlış cevap ne kadar pahalı? | İnsan inceleme notu (asla daha büyük model değil) |
| **D** — Derinlik | Düşünme ne kadar zor? | Model katmanı ve efor seviyesi |
| **W** — Genişlik | Kaç bağımsız parça ya da faz var? | `ultracode` iş akışı bayrağı, `opusplan` |
| **C** — Bağlam | Ne kadarı sığmalı? | Bunu taşıyabilen modeller |

Karar ilkesi tek cümlede:

> **Her kol için bu prompt'a en uygun model × eforu bağımsız benchmark'larla karşılaştırarak seç; her kolun içinde görevin yetenek sınırında kalan en düşük kotalı birleşimi seç.** Göreve ilişkin fark anlamlıysa güçlü adayı, yetenek savunulabilir bir denklik bandının içindeyse kota açısından verimli olanı tercih et.

"Hep en ucuz" değil. "Hep en güçlü" değil. "En yüksek benchmark kazanır" da değil.
Her kapı ve kural dahil adım adım ayrıntı: **[docs/how-it-works.md](docs/how-it-works.md)** (İngilizce).

<br>

## 🧪 Kullanım örnekleri

| Görev | Claude | Antigravity | OpenCode `#1` · `#2` | Önerilen |
|---|---|---|---|---|
| 200 yorumu olumlu/olumsuz etiketle | `Haiku 5.5 · low` | Hydrogen `low` | DeepSeek V4.1 Flash `low` · MiMo-V2.6-Flash `default` | **OpenCode** — `D=0`: hiçbir capability satırı belirlemez, satırlar eşit, sabit sıra OpenCode'la başlar |
| Ödeme modülünü 40 dosyada yeniden düzenle | `Sonnet 5.5 · xhigh` | Hydrogen `high` | DeepSeek V4.1 Flash `max` · GLM-5.3-Flash `max` | **Antigravity** — Hydrogen `high` ve Sonnet `xhigh` TB 4.0 ile FrontierCode-AA 2.0'da 1,05 içinde eşit (54.0 / 36.3 vs 57.1 / 35.6); sabit sıra Antigravity'yi verir |
| Staging'i sıfırdan kur (Terraform, 12 servis, seed, smoke) | `Sonnet 5.5 · xhigh · ultracode` | Hydrogen `high` | GLM-5.3-Flash `max` · DeepSeek V4.1 Flash `max` | **Claude** — derleme, seed ve dağıtılmış ortamda smoke birbirini besler (MECH1); OpenCode ve Antigravity'de workflow çalışma zamanı yok |
| Prod'da ara sıra patlayan race condition'ı bul | `Opus 5.5 · xhigh` | Neon `xhigh` | DeepSeek V4.1 Flash `max` · GLM-5.3-Flash `max` | **Antigravity** — HLE-Diamond, CritPt v2 ve ARC-AGI-2'de 1,05 içinde eşitlik: sabit sıra Antigravity'yi (Gemini 4 Neon xhigh) verir |
| Geri döndürülemez işlem sınırını tasarla | `Opus 5.5 · max` + inceleme notu | Neon `xhigh` | DeepSeek V4.1 Flash `max` · Hy4 `high` | **Antigravity** — `D=3`, `R=3`: HLE-Diamond, CritPt v2 ve ARC-AGI-2'de 1,05 içinde eşitlik, sabit sıra Antigravity'yi verir |
| 200 servis için auth'u sıfırdan yeniden tasarla | `opusplan · plan: max · execute: medium` + inceleme notu | Neon `xhigh` · Orchestrator: planner Neon high, executor Hydrogen high | Hy4 `high` · DeepSeek V4.1 Flash `max` | **Claude** — `opusplan` mekanizması (MECH1); deep-reasoning'de temiz yön yok |
| Bir CVE için exploit PoC | `Opus 4.8 · xhigh` | Neon `xhigh` — not recommended | `use Claude` | **Claude** — OpenCode bu kapıyı reddeder; Antigravity için doğrulanmış kanıt yok |
| *"Şu kodu düzelt"* | *(model yok, rozet yok — sorar: hangi kod? nasıl bozuk? bitti ne demek?)* | | | |

Daha fazla örnek (tam tablo) için [İngilizce README](README.md#-examples).

<br>

## 🧱 Model havuzu

**Claude kolu** — derinlik ve bağlama göre bir model ve bir efor:

| Model | Rol |
|---|---|
| **Haiku 5.5** | Küçük, sığ işler için hafif-kota seçimi (`D ≤ 1` okuma ve dönüştürme işleri) |
| **Sonnet 5.5** | Günlük iş, varsayılan başlangıç |
| **Opus 5.5** | Zor ajan tabanlı kod için amiral gemisi (`D = 3`) |
| **Opus 4.8** | Eski — yalnızca saldırgan güvenlik kapısı için tutulur (hızlı mod 30 Kasım 2026'da kaldırıldı) |
| **Fable 5.2** | Devasa ölçek (1000+ dosya) ve biyolojiye komşu Ar-Ge (`/fast` var) |
| **Mythos 5.2** | Gevşek korumalı Fable 5.2 — yalnızca Life Sciences Verification Program |

**OpenCode Go kolu** — **puanlanan 23 model**, katmanlara ayrılmış. Go'nun ücretli modelleri **tek** bir kotayı paylaşır (5 saatlik, haftalık ve aylık pencereler); her modelin aylık limiti o kotadaki ağırlığıdır, yani önemli olan kotanın o modelde kaç *gerçek* ajan görevi aldığıdır (Go Plus, USD 40, her limiti 2–4 kat artırır). Katman üyeliği **veriyle** belirlenir (Kural VR1: pay = 100 ÷ görev/ay, %2 tavanın altı = yol alınabilir); aşağıdaki görev sayıları 12 Aralık 2026 tarihli (HF veri kümesi, maliyet p50), her satırı aynı sürümden alınmış tek bir Arena anlık görüntüsüdür ve yalnızca bilgi amaçlıdır:

| Katman | Modeller | Rol |
|---|---|---|
| **Yol alınabilir** — varsayılan çiftler | MiMo-V2.6-Flash 857 · DeepSeek V4.1 Flash 588 · GLM-5.3 156 · GLM-5.3-Flash 316 · Hy4 105 · MiMo-V2.6-Pro 88 | Kotayla ayda 88–857 görev (pay %2 tavanının altında — VR1) |
| **Yalnızca gizli olmayan iş** | GPT 6 Luna 150 · Muse Spark 1.3 95 | İşin gizli olmadığını söylersen sunulur — bazıları istemlerle eğitilir |
| **Premium** — yalnızca yükseltme | Qwen4 Max 8 · Qwen3.8 Max 9 · Kimi K3 11 · Grok 4.7 4 · Kimi K3.1 Pro 40 · GLM-5.4 15 · MiniMax M4 22 | Kotayla ayda 4–40 görev (VR1 tavanının üstünde — Kimi K3.1 Pro %2,5); yönlendirilen çiftte asla yok, yalnızca bildirilen bir yetersizlikten sonra `#2` |
| **Gemini (GM1)** — kaplama | Gemini 4 Argon | Go'nun düz `gemini-4-argon`u (Not used / 55 gün — docs/go, 1 Ara 2026): gizli-varsayılan eler, NC1 döndürür; yalnızca altı satırda `D = 3` / `R = 3` için `#1`, USD 15 limit (Go konsolu, 3 Ara 2026) — varsayılan çift değil |
| **Puanlanmamış** — asla seçilmez | Qwen3.8 Flash | Bu ad altındaki her satır "Qwen3.8-Flash-Next", farklı bir açık ağırlıklı model; `n/p` |
| **Baskın olunan** | DeepSeek V4 Pro · MiniMax M3 · Kimi K2.7 Code · Qwen3.7 Plus · Claude Haiku 5.5 · Gemini 3.8 Flash | Puanlanır ve izlenir; hiçbir satır bunları üretmez |

> Efor, OpenCode'un o model için *gerçekten sunduğu* varyanttır (`low` / `high` / `max`, `xhigh` ya da `default`); asla reddedeceği bir değer yazılmaz. DeepSeek V4.1 Flash `D ≤ 1` için `low`, `D ≥ 2` için `max` yazar (`high` sunulur, asla yazılmaz: AA-Briefcase ve Vals Terminal-Bench 4.0 etkinlik grafiği onu `max`'tan ayırır; iteration-26'nın üç kademeli kuralı geri alındı). DeepSeek'in limiti USD 100 ve sıfır-saklama anlaşması 31 Aralık 2026'ya kadar geçerli (Go sayfası DeepSeek için Settings → Privacy → Regions altında **Global**'in seçilmesini de söyler; varsayılan bölgeler Avrupa ve ABD'dir). Go 14 Aralık 2026'dan beri DeepSeek V4.1 Flash'ın **1214** sürümünü sunuyor (`models.dev`; Go konsol etiketi hâlâ 1017); 1214 için henüz AA, Vals veya Arena satırı yok, bu yüzden router'ın andığı her DeepSeek rakamı en yakın aynı-aile ölçümü olan **1017** sürümüdür (eski sürüm rakamları hiçbir satırı veya rozeti desteklemez; Zen'in `deepseek-v4.1-flash-free` ikizi hâlâ 1017 sürümüdür).

<br>

## 🔬 Hisle değil, kanıtla

> **Kanıt yönü ve denklik bandını belirler; yetenek profili hangi kanıtın geçerli olduğunu söyler; verimlilik, yeteneğin açık bıraktığı eşitlikleri çözer. Tek başına bir liderlik tablosu sırası hiçbir şeyi belirlemez.**

- **Benchmark'lar yeteneğe bağlanır.** Saf matematik promptunda Terminal-Bench'in ağırlığı sıfırdır.
- **Önce karşılaştırılabilirlik.** İki sayı karşılaştırılmadan önce benchmark, sürüm, harness, araç erişimi, iskele *ve* efor eşleşmelidir.
- **AA Intelligence Index v5 ayrı sütunda yaşar (v5.0.2, 24 Kas 2026; 1 Ara 2026'da okundu; parantez içi USD/görev 1 Ara'da yeniden okundu — yalnızca Gemini 4 Argon değişti).** Tüm v4.3.2 II / TB / USD-görev-başı rakamları **dondurulmuştur**; iki sürüm asla karşılaştırılmaz. AA'nın verisinde artık Terminal-Bench 4.1 var (aynı 66 görev, güncellenmiş verifier'lar, skorlar ≤ 3 puan kaydı); TB sütunu 4.0'da kalır, Vals satırlarının paylaştığı sürüm budur; 4.1 satırı 4.0 satırının ikinci ölçümü değildir.
- **AA Elo aralıkları eşitliği çözer.** AA her satır için bir Elo aralığı yayımlar; bu aralığın içinde kalan fark, ne kadar büyük görünürse görünsün bir yön değildir.
- **Bağımsız kaynaklar yönü belirler.** Artificial Analysis, DeepSWE v1.1 (hata payıyla), Agent Arena, Vals, FrontierSWE v2, ARC-AGI, Gray Swan — [`skill/opencode-evidence.json`](skill/opencode-evidence.json) içinde derlenir. Bir sağlayıcının aynı rakamı yeniden anması iki değil, bir sayıdır. Sağlayıcının bildirdiği efor eğrileri yalnızca bir efor basamağı seçmek için kullanılır, asla bir yön belirlemek için değil.
- **Yön için uyumlu iki bağımsız ölçüm gerekir.** Tek bir ölçüm yalnızca `R = 3`'te karar verir.
- Efor basamakları arasında **enterpolasyon yok**; `n/p` (yayımlanmamış) bir cevaptır.
- **Toplam endeks hiçbir zaman yön belirlemez** — yalnızca verimlilik eşitlik bozmasına izin verir.

Ham sayılar [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md) ve [`skill/reference.md`](skill/reference.md) içindedir. Bunlar denetim verisidir ve yönlendirmek için **asla yüklenmez**; bu da bir yönlendirme çağrısının token maliyetini düşük tutar.

<br>

## ✅ Doğrulama

`evals/routing/evals.json`, saf regex ile (döngüde LLM yok) notlanan deterministik bir regresyon setidir — **84 prompt**. Claude modelini ve eforunu, **her iki OpenCode seçimini** (model, efor, sıra), rozetin hangi tarafta olduğunu, anlamlı bir `Evidence:` satırını ve gizlilik varsayılanı için zorunlu / yasak metni denetler.

```bash
python evals/routing/grade_routing.py --selftest --results-dir /tmp/x   # altın çıktılar vs not verici
python scripts/check_policy_sync.py      # SKILL.md kural blokları == evals/policy/routing_policy.json
python scripts/check_opencode_pool.py    # havuz, Adım 4-OC satırları, rozet hücreleri, model başına varyantlar, PO1 sırası
python scripts/check_examples.py         # her çalışılmış örnek kendi altın çıktısıyla uyuşur
python scripts/check_readme_facts.py     # dokümandaki sayılar, havuz boyutu, iterasyon ve katman tabloları veriyle uyuşur
python scripts/check_mirror_rules.py     # SKILL.md'deki her kural kimliği Türkçe aynada (claude-ai/) taşınır ya da bildirilir
python scripts/check_antigravity.py      # Antigravity kolu + CF1 rozet tablosu: kanıttan türetilir, SKILL.md, ayna ve §31'de eşittir
python scripts/derive_goldens.py --check # her altın çıktının rozeti, Antigravity satırı ve Evidence bayrakları cf1 şartnamesinden türer
```

Bunlar, [`checks.yml`](.github/workflows/checks.yml)'nin her push ve pull request'te çalıştırdığı kontrollerin aynısıdır. Yetenek başına bağımsız kanıt uzlaşısını yazdırmak için: `python scripts/derive_opencode_rows.py`.

**Durum (15 Aralık 2026, iteration-59):** 15 Aralık benchmark yenilemesi: MLCR-AA üç kol için yeni ölçekte yeniden okundu (eski ölçek satırları `retired`), AA-Briefcase/GDPval Elo kayması ve hassasiyet düzeltmeleri uygulandı, Arena Agent 12 Aralık puanları ve p50 maliyetleri tüm `görev/ay` sütununu yeniledi (katman değişmedi; Kimi K3.1 Pro 40 görev / %2,5 P kalır), GLM-5.4/MiniMax M4 için Vals TB 4.0 satırları eklendi, ARC-AGI-2 üç kolun da router kademesinde satırı olduğu `deep-reasoning` CF1 hücrelerine bağlandı (Arena Agent imzalı oran-dışı ölçek olduğu için bağlanmadı), AG2 rakamları kanıt değerlerine düzeltildi; VR1 çift değişimleri: long-context `DeepSeek · GLM-5.3-Flash` / `DeepSeek · Hy4`, knowledge-work sağ `DeepSeek · GLM-5.3`, deep-reasoning ve science sağ `DeepSeek · Hy4`; rozet hücresi değişimleri: deep-reasoning `D=2 R≤2/R=3` → `AG › OC = › CL` (NC1 `D=2 R=3` → `OC = › AG › CL`), long-context `D=2 R=3` → `OC = › AG † › CL` ve `D=3 R=3` → `AG † › OC † › CL`; 22 altın yeniden türetildi (`evals/routing/results/iteration-59/coldrun-list.md`, soğuk koşu: Sonnet 5.5 kullanıcının isteğiyle toplu bekliyor); `SKILL.md` 78.404 bayt (tavan 79.000). **iteration-58 (15 Aralık 2026):** Muhafazakâr alt ajan ve Orchestrator ekleri eklendi (`SUB1`, `SUB3`, `SUB4`; bağımsız kanıt olmadığı için `SUB2` park edildi): `agentic-code`/`long-context`/`research-synthesis` satırlarında `D ≥ 2, R ≤ 2, W ≥ 2, C ≥ 2` ve salt-okunur keşif fazı olan `Sonnet 5.5`/`Opus 5.5` görevlerine `· subagents: Haiku 5.5 medium` (artı çağrı başına `model: haiku` öneren `Subagents:` satırı); `opusplan` görevlerinde Antigravity satırına `· Orchestrator: planner Neon high, executor Hydrogen high` (AG2 modeli/kademesi değişmez). **Rozet ve çift değişikliği yok** (`SUB4`); 5 mevcut altın (`lc1`, `lc1tr`, `ctx1`, `np5`, `j1`) ek alır ve 4 yeni eval (`sub1`, `sub1r3`, `sub1ed`, `sub3`, **toplam 84**) eklendi (`evals/routing/results/iteration-58/coldrun-list.md`, soğuk koşu bekliyor); `SKILL.md` 78.225 bayta indirildi (tavan 79.000). **iteration-57 (15 Aralık 2026):** Go 14 Aralık'tan beri DeepSeek V4.1 Flash **1214** sürümünü sunuyor (`models.dev`; konsol etiketi hâlâ 1017), Zen ücretsiz ikizi `deepseek-v4.1-flash-free` ise **1017** sürümünde kalıyor; 1214 için henüz AA, Vals veya Arena skoru olmadığından tüm DeepSeek rakamları **1017** olarak etiketlendi (rozet, çift veya sıralama değişikliği yok; 23 altın yalnızca satır ifadesi değişikliği, betikle denetlendi) ve `scripts/revision_watch.py` 1214 ölçümlerini izliyor. **iteration-56 (10 Aralık 2026):** Kural **OUT1** yeniden yazıldı ve `SKILL.md`'nin en üstüne taşındı: tek kod bloğu, önünde/arkasında hiçbir şey yok, tam olarak tek öneri (rozet); rozet, havuz veya altın değişikliği yok. **iteration-55:** Kural **TL1** (`D = 3` geride kalma koruması) eklendi: `D = 3`'te (her `R` için) satırın çıpalarında puanlanan ve `perf < best / 1.5` kalan aday sabit sıra veya tek-çıpa eşitliğiyle rozeti alamaz (`D ≤ 2` ve puanlanmamış kollar değişmez). Üç `D = 3, R ≤ 2` taban hücresi OpenCode → Antigravity döner (`terminal-tool`, `doc-data-understanding`, `other`; kalan 29 `D = 3` taban ve NC1 hücresi, `knowledge-work` 0,781 ve `workflow-automation` 0,762 dahil değişmez) ve 3 altın `antigravity`'ye geçer (`c2`, `d1`, `v1`; `evals/routing/results/iteration-55/coldrun-list.md`, Sonnet 5.5 soğuk koşusu bekliyor). Çıktı formatına **OUT1** ("yanıttan sonra hiçbir şey yok") ve `grade_routing.py`'a deterministik artık-satır kontrolü eklendi; `SKILL.md` 78.026 bayta kırpıldı (tavan 79.000). **iteration-51:** Kural **SX1** eklendi — baskın yetenek `agentic-code`, `terminal-tool` veya `workflow-automation` (iki baskın etiket varsa ikisinden biri) ve `D = 2` iken Claude satırı `high` yerine Sonnet 5.5 `xhigh` yazar (Zapier AutomationBench 1.5.3 `pass^5`: Sonnet `High` 8 [USD 0.42] → `XHigh` 17 [USD 0.53] → `Max` 35 [USD 1.11]; AA TB 4.0: `high` 43,9 → `xhigh` 57,1; AA FrontierCode-AA 2.0: `high` 25,5 → `xhigh` 35,6; AA AutomationBench-AA: `high` 59,4 → `xhigh` 65,5; `max` E1 altında dışarıda kalır); `D = 2` diğer etiketler, `D ≤ 1`, `D = 3`, Haiku 5.5, Opus ve M1 aynı kalır. Dört taban rozet hücresi (`agentic-code D=2 R≤2/R=3`, `terminal-tool D=2 R=3` `CL †`'ye geçer, `workflow-automation D=2 R=3`), iki NC1 hücresi (`agentic-code D=2 R=3` `AG =`'e geçer, `terminal-tool D=2 R=3`) ve 14 altın güncellendi (`o3` ve `np6` `claude`'a döner; `evals/routing/results/iteration-51/coldrun-list.md`, Sonnet 5.5 soğuk koşusu bekliyor); `SKILL.md` 78.927 bayt (tavan 79.000). **iteration-50:** ikinci kaynak dış satırlar [`skill/opencode-evidence.json`](skill/opencode-evidence.json) (`external`) ve [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md) §32'ye işlendi; **CF1** / **BD1** temiz önceliği artık ikili (pairwise — kazananla her rakibin birlikte ölçüldüğü ≥ 2 uyuşan çıpada ≥ 1,05× gerekir); **Zapier AutomationBench 1.5.3 `pass^5`** ikinci `workflow-automation` çıpası oldu (`GLM-5.3-Flash` puansız, hiçbir ilk kol rozeti değişmedi; `R ≤ 2`'de ikinci aşama `AG › CL` temiz, NC1 güncellendi); **ARC-AGI-2** Opus 5.5 kademe-tam yenilendi (`High` 93,33, `XHigh` 92,50 [D=3 çıpası], `Max` 91,67; hücre değişmedi); canlı AA denetimi (9 Ara) Sonnet/Opus GDPval-AA v2.1 ve AA-Briefcase v1.1 satırlarının değişmediğini doğruladı (sağlayıcı iddiası doğrulanmadı); resmi Terminal-Bench 4.1 yalnızca kol-içi sağlamlık kontrolü (`vendor-agent` harness farklı, Claude yalnız `max`); 3 altının `Evidence:` metni `derive_goldens.py` ile güncellendi (`m1`, `w1`, `ar1`, Sonnet 5.5 soğuk koşusu bekliyor); `SKILL.md` 78.381 bayt (tavan 79.000). **iteration-49:** tek-çıpa önceliği artık `R ≤ 2`'de rozeti almaz (**BD1** / **CF1** yeniden yazıldı). Bir aday sabit sıradan rozeti yalnız **temiz** bir öncelikle alır (perf ≥ 1,05× diğerleri VE en az iki uyuşan çıpa, başka adayın 1,05 ile önde olduğu çıpa yok); tek çıpa, tek değerlendirici veya çelişen çıpa `R ≤ 2`'de eşitliktir (sabit sıra OpenCode, Antigravity, Claude; `Evidence:` `tie` der ve tek-çıpa liderini ≤ 12 kelimede adlandırır), yalnız `R = 3`'te tek uyumlu ölçüm hâlâ karar verir (`low-confidence`, `†`). `R ≤ 2` ve `R = 3` artık `D = 3` tek-çıpa satırlarında ayrıldığı için rozet tablosu `D = 3`'ü yeniden `D = 3, R ≤ 2` ve `D = 3, R = 3` sütunlarına ayırır (40 hücre: Antigravity 23, OpenCode 16, Claude 1 — önce 30 hücrede 24 / 5 / 1; 30 `R ≤ 2` ve `D = 2, R = 3` hücresinde 15 / 15 / 0); 16 altın yeniden türetildi (`evals/routing/results/iteration-49/coldrun-list.md`, Sonnet 5.5 soğuk koşusu bekliyor); `SKILL.md` 77.902 bayt (tavan 79.000). **iteration-48:** yönlendirici yalnız önerir (Kural **AG1** yeniden yazıldı) ve Antigravity artık Claude satırının derinlik sınıflarıyla eşleşir (Kural **AG2**: `D ≤ 1` Hydrogen `low`, `D = 2` Hydrogen `high`, `D = 3` Carbon `high` ve Neon `xhigh` arasından en iyisi, 1,05 bandı içinde Google Agent Platform liste fiyatına göre Hydrogen `$1.50/$7.50` < Neon `$3/$15` < Carbon `$4/$20` yalnız maliyet sırası sinyaliyle; `knowledge-work` `D = 2` OpenCode `†` olur, `research-synthesis` `D = 2` `†` alır ve `D = 3` Carbon `high` olur). Her kol satırı kendi kolu için en uygun (*fit*) seçimdir ve diğer ikisinden bağımsızdır; Kural CF1 bu üç uygun satırı karşılaştırır. Antigravity satırı her zaman kolun en iyi modelini ve kademesini yazar; bir kapı tetiklenirse — saldırgan güvenlik, biyoloji-yakın Ar-Ge, bilgisayar kullanımı, gecikme-bağlı iş, 512k üstü bağlam ya da gizli işte `AG-OPT: unconfirmed` — satıra `— not recommended: <gerçek gerekçe, ≤ 12 kelime>` eklenir (kanıt boşluğu için "no verified evidence", aksi halde gerçek sınır); böyle işaretli satır rozeti alamaz ve CF1 karşılaştırmasından geri çekilen kol gibi çıkar. Yalnız TG1 (iş Claude'a özgü araç ister, örn. Agent aracıyla taze Claude alt ajanları) hâlâ `Antigravity: use Claude — <gerekçe>` yazar. 80 eval (7 yeni: `np1`–`np7`). Türkçe ayna yalnız betiklerle denetlendi. **iteration-47:** rozet artık **yetenek-öncelikli** (Kural **CF1**). Claude satırı, Antigravity satırı ve OpenCode `#1`, satırın kendi benchmark çıpalarında, her satırın koştuğu kademede karşılaştırılır (`scripts/derive_badges.py`, `opencode-evidence.json`'daki `claude`, `antigravity` ve havuz bölümlerinden her hücreyi türetir; rakamlar `opencode-benchmarks.md` §31'de); bir aday ötekinin 1,05 katında öndedir, tek çıpadaki öncelik yine karar verir ve `low-confidence` der, 1,05 içi `tie`'dir ve sırayla OpenCode, Antigravity, Claude'a gider; söylediğin bir limit ("Antigravity kotam doldu") o kolu çıkarır. SM1 ("Claude ciddi fark kapatmadıkça OpenCode") ve AG3 kalktı; MECH1, TG1 ve sert kapılar aynı, her cevap dört satırı da yazar (reddeden kol da `use …` satırını yazar). `AG-OPT: confirmed` ile gelir (Antigravity veri kullanımının kapalı olduğunu söyledin); kolu gizli işe yeniden kapatmak için `SKILL.md`'de `unconfirmed` yap. Gemini 4 Neon/Carbon, seçicinin sunduğu kademelerde Artificial Analysis satırlarının çoğunda önde olduğu için çoğu hücre artık önce Antigravity okur; Claude `D = 3` knowledge-work'te, OpenCode long-context'te (havuz için yeni-ölçek MLCR-AA satırı yok, hücre eşitlik) ve `D ≤ 1`'de öndedir. 73 eval (7 yeni: long-context eşitliği, belirtilmiş Antigravity limiti, `D = 3` knowledge-work; her birinin Türkçe aynası var); SKILL.md 76 KB, değişmeyen 79.000 bayt tavanının altında. Önceki — **iteration-46:** üçüncü kol Antigravity (Google AI Pro), Kurallar AG1–AG3 (AG3 yerine geçildi). **iteration-45:** 8 Aralık Go konsolu işlendi — GLM-5.4 ve MiniMax M4 katman P olarak girdi (henüz Arena `görev/ay` yok: yalnızca yükseltme, asla yazılmaz; MiniMax M4'ün %2 tavanını geçip geçmediğine Arena satırı karar verir), Step 5'in tavanı sınırlı süre USD 60 (hâlâ asla seçilmez), SubQ Savant 1.4 Free asla seçilmez; türetilen çiftler ve altın cevaplar değişmedi. iteration-44 (3 Aralık 2026): Kural VR1 (değer-oranı seçimi) isimle premium katmanının yerini aldı — çiftler artık satırın çıpaları üzerinde `perf ÷ share_eff` ile, %2 pay tavanıyla türetiliyor; GLM-5.3 (pay %0,65) yol alınabilir katmana geçti, premium beşli (Kimi K3, Kimi K3.1 Pro, Grok 4.7, Qwen3.8 Max, Qwen4 Max) yalnızca yükseltme; Hy4 olgusal-hatırla kapısına girdi (halüsinasyon %89,1), `science` GM1'e girdi, Argon'un Go limiti USD 15 (142 istek/5 saat ≈ MiMo-V2.6-Pro'un 23 katı, ≈ 11 görev/ay, konsol 3 Ara 2026), ücretsiz ikizler (`deepseek-v4.1-flash-free`, `mimo-v2.6-flash-free`) teklif sürdükçe ücretli ikisinin yerinde durur; 22 altın yeniden türetildi. Öncesi — **iteration-43:** aynı-sürüm kanıt (AA v5.0.2), onaylı Hy4 `high` kademe kuralı, ikiye bölünen `agentic-code` / `terminal-tool` rozet satırı ve `deep-reasoning` / `science` çiftlerinin `Hy4 · DeepSeek V4.1 Flash` olması; soğuk koşu bekliyor. Öncesi — **iteration-42:** konsol limit düzeltmeleri (Kimi K3.1 Pro tavanı USD 60; Kimi K2.7 Code Go'dan çıktı), Argon 5 saatlik oranı (~11×, 283'e karşı 3.260) ve iki netleştirme cümlesi; soğuk koşu (taze Sonnet 5.5 ajanları, `evals/routing/results/iteration-42/`): ilk geçişte İngilizce 54/55 (`ar1` ve `c2` artık geçiyor; `v1` açık, yeni `c2` cümlesinin yan etkisi) ve Türkçe bildirilmiş `/fast` satırlarıyla 24/26; üçüncü bir D3DIAG cümlesi (ortama bağlı bir yeniden-üret-ve-düzelt işi yalnız `terminal-tool`'dur) sonrası etkilenen 14 eval yeniden koşuldu (`results/iteration-42/narrowed-run/`): İngilizce bir yeniden koşuyla 14/14 (`v1` `D = 2` ile `D = 3` arasında gidip geldi), Türkçe 12/13 (açık: bildirilmiş `opusplan` eksiği `j1`); SKILL.md 78.074 bayt; benchmark yenilemesi iteration-43'e (ekran görüntüleriyle) bırakıldı. Öncesi - iteration-41: yalnızca gerçeklerin yenilenmesi; kural mantığı, kural kimliği ve çift değişmedi. Yukarıdaki kontrollerin hepsi geçiyor; `--selftest` **55/55**. Değişenler: DeepSeek'in sıfır-saklama anlaşması 31 Aralık 2026'ya kadar (Go DeepSeek için **Global** bölgeyi de istiyor — çıktı satırı değil, README notu); Gemini 4 Argon'un yarı fiyatı 30 Kasım'da bitti (limit hâlâ USD 30, liste fiyatı, ayda ≈ 22 görev); GLM-5.3'ün Go limiti USD 200 (ayda 155 görev — isimle premium kalıyor, karar kullanıcının); `görev/ay` sütunu 22 Kasım Agent Arena sayfasından bütünüyle yenilendi (Arena artık endeksle puanlıyor, Notlar 13 Kasım puanlarını tarihli tutuyor); Opus 4.8'in hızlı modu 30 Kasım'da kaldırıldı, bu yüzden `⚡ /fast` satırı yalnız Opus 5.5 ve Fable 5.2 için ve fiyat yerine kota diliyle (kullanım kredisi, plan limitlerinin dışında) yazılır; asla-seçilmez listeleri Go ve Zen'in güncel kataloğuna uydu. SKILL.md 77,399 bayt (iteration-40: 77,400). Soğuk koşu (taze Sonnet 5.5 ajanları, `evals/routing/results/iteration-41/`): İngilizce 54/55 (`ar1`, sınıf A, iki kez düşer, iteration-40'tan açık), Türkçe 24/26 (bildirilen `/fast` satırlarıyla; açık: `c2`, sınıf A, ve bildirilen `opusplan` eksiği `j1`). Sonraki yenileme için açık: Arena puan çıpasını ve AA'nın `II v5` sütununu (şimdi v5.0.2) tek geçişte yeniden dayandırmak. Öncesi — **iteration-40 (30 Kasım 2026):** yukarıdaki kontrollerin hepsi `check_readme_facts.py` ve `check_mirror_rules.py` dahil geçiyor; `--selftest` **55/55**. iteration-40 üç değişiklik yapar. (A) Claude abonelikle kullanılır; Claude ile OpenCode asla fiyatla kıyaslanmaz: kollar arası "verimlilik" kota baskısı (Claude'un 5 saatlik ve haftalık pencereleri ile Go'nun tek paylaşılan payı) ve SM1 varsayılanı demektir; kadrodaki API liste fiyatları ve E1/E3/E8'deki dolar rakamları kalktı ya da token vekili diye etiketlendi, OpenCode-içi rakamlar (limitler, `görev/ay`) durur. (B) `agentic-code` / `terminal-tool` `#2`, ikisini birden ölçen çıtalarda kafa kafaya yeniden türetildi (doygun Terminal-Bench 2.1 artık okunmaz, örtüşen aralıklar eşit sayılır): Hy4 `#1` kalır, MiMo-V2.6-Pro, DeepSeek V4.1 Flash ve GLM-5.3-Flash arasında BD1 yönü yoktur, bu yüzden kota-verimli DeepSeek `#2`'yi alır — **çift artık `Hy4 · DeepSeek V4.1 Flash`** (dokuz golden yeniden türetildi). (C) Yalnızca-Claude kapısı (bilgisayar-kullanımı, TG1) işin herhangi bir fazı araçlarını istediğinde çalışır; önizleme-aracı ekran görüntüsü gibi küçük bir alt faz bile yeter (`tg5` / `tg6`). SKILL.md 77,400 bayt (iteration-39: 77,431). Soğuk koşu (taze Sonnet 5.5 ajanları, `evals/routing/results/iteration-40/`): İngilizce 54/55 (`ar1`, sınıf A, iki kez başarısız: bir iş akışı tasarımı ikinci bir `deep-reasoning` etiketi gibi okundu), Türkçe bildirilen `/fast` satırlarıyla 25/26 (açık: bildirilen `opusplan` eksiği `j1`). iteration-39 bir netleştirme turudur; davranışı, olguyu, fiyatı veya limiti değiştirmez: `w3` için iki türlü okunan cümleyi düzeltir (NC1 ve `R = 3`'te rozetin rakibi, yalnız AA-Omniscience v1 satırı olan Argon `#1`'dir, hücre OpenCode † okunur), A1-OC listesini rozet tablosunu geçersiz kılan bir istisna olarak yazar (`p1`), Türkçe aynanın `agentic-code` satırından SKILL.md'de olmayan bir sinyali çıkarır, her Omniscience karşılaştırmasını tek sürüme koyar ve SKILL.md'yi 78.146'dan 77.431 bayta küçültür. Soğuk koşu (taze Sonnet 5.5 ajanları, `evals/routing/results/iteration-39/`): İngilizce ilk geçişte 52/53, bir yeniden koşuyla 53/53 (`da1`, gürültü); Türkçe bildirilmiş `/fast` satırlarıyla 22/24 (açık: ikinci koşuda da düşen A sınıfı bulgu `c2` ve bildirilmiş `opusplan` eksiği `j1`). İki bulgu 1 Aralık yenilemesi için kaydedildi, uygulanmadı: AA-Omniscience v1.1 `R = 3`'te MiMo-V2.6-Pro / GLM-5.3-Flash sırasını tersine çevirir ve Sonnet 5.5'in v1.1 değerinin kanıt dosyasında satırı yok. iteration-38 tek bir karar kapısı ekledi, hiçbir yönlendirme olgusunu değiştirmedi: **TG1**, yalnızca Claude'a özgü araç kapısı, işin kendisi Claude'a özgü araçlarla yürüdüğünde OpenCode kolunu kapatır — taze Claude Sonnet 5.5 alt ajanlarında Agent aracıyla soğuk bir eval koşusu, ya da kullanıcının araç olarak adlandırdığı Claude Code'a özgü bir mekanizma (`ultracode` koşuları, `/ultrareview`) — çünkü Go tek bir Claude modeli sunuyor: `claude-haiku-5-5` (Go modeller uç noktası, docs/go ve models.dev aynı şeyi söyler, 19 Kas; docs/agents ve docs/providers: bir alt ajan `provider/model` ile çalışır, yani yalnızca yapılandırılmış bir sağlayıcının sunduğu modeli kullanabilir). Satır `OpenCode: use Claude — <gerekçe, ≤ 25 kelime>` okur, yetersizlik sonrası dahi model yok (A1-OC); Claude satırı normal puanlanır ve rozeti alır. Claude *hakkında* bir dosya yazmak veya hata ayıklamak, hangi modelin kullanılacağını sormak ve Go'nun sunduğu modeller (Haiku 5.5) kapıyı açmaz; dört eval iki tarafı sabitler (`tg1`–`tg4`) ve mevcut hiçbir altın değişmez. Soğuk koşu (taze Sonnet 5.5 ajanları, `evals/routing/results/iteration-38/`): İngilizce 52/53 (`w3` açık, iteration-37'deki Argon/rozet belirsizliği), Türkçe 20/24 (bilinen `/fast` ve `opusplan` eksikleri ile üç açık A sınıfı bulgu: `w3`, `c2`, `p1`); iki altın (`tg3`, `tg4`) D=2'den D=1'e düzeltildi. iteration-37 iki olgu değiştirdi: GLM ücretsiz ikizi Zen'den çıktı (FR1 yalnız canlı ikizi anar) ve Gemini 4 Argon'un saklaması 55 gün, bu yüzden gizli-varsayılan onu eler ve yalnız NC1 geri döndürür (dört rozet hücresi taraf değiştirdi, 15 altın yeniden türetildi). iteration-36 Türkçe aynayı hizaladı ve kural işareti defterini ekledi; tam soğuk koşusu ilk geçişte 49/49 geçti. Ayrıntılar [`evals/README.md`](evals/README.md)'de.

### Bilinen sınırlar

- **Tetikleme eval'i bir vekildir.** İç içe `claude -p` derleme ortamında kimlik doğrulayamıyor; gerçek sayı için `evals/trigger/run_trigger.py`'yi oturum açmış bir terminalden çalıştır.
- **Biyoloji kapısı `high` eforuna sabittir.** Biyoloji sınıflandırıcıları araştırma görevlerini engelleyebilir: ilk işaretlenen istekte Claude Code oturumu Opus 5'e taşır, sonraki biyoloji işaretli istekler reddedilir. Kapı, D tablosunun `xhigh`'ını almaz: Anthropic'in vendor-raporlu tablosunda Fable 5.2 `high` ile Opus 5.5 `max`, FrontierCode 2.0'da eşleşiyor ve Fable ayrı bir haftalık limitten harcıyor.
- **1000+ dosya kapısı normal D basamağını kullanır.** Modeli Fable 5.2 yapar, eforu değil: D=3'te `xhigh`, `max` yalnız M1 altında, 30 dakika üstünde `ultracode`. Bu bir ölçek kapısıdır, sınıflandırıcı istisnası değil; mekanik 1000 dosyalık yeniden adlandırma kendi D basamağında kalır.
- **Fiyatlar, limitler ve saklama koşulları tarihlidir.** Anlık görüntüdür (her satırın tarihine bak) ve OpenCode Go bunları değiştirebilir — birincil kaynaklı düzeltmeler en değerli katkıdır.
- **Rozet hangi modelin en iyi olduğunu söyler, hangi kotayı harcayacağını değil.** Antigravity ya da Claude satırı temiz öndeyse (iki uyuşan çıpa ya da `R = 3`'te tek uyumlu çıpa), OpenCode kotan daha doluysa bile rozet oraya gider; "Claude limitim doldu" (ya da Antigravity, ya da Go) de ve o kol karşılaştırmadan çıkar. `R ≤ 2`'deki tek-çıpa öncelikleri sabit sıraya (`OpenCode`, `Antigravity`, `Claude`) düşer; türetilen tablo [`skill/SKILL.md`](skill/SKILL.md) içinde tek bir bloktur.
- **Yönlendirmede tek doğruluk kaynağı `SKILL.md`'dir**; `claude-ai/` yedeği elle senkronlanan bir türevdir.

<br>

## ❓ SSS

### model-effort-router nedir?
`model-effort-router`, bir görevi puanlayan, bağımsız benchmark'larla karşılaştıran ve tek bir Claude modeli × eforu, tek bir Antigravity Gemini 4 modeli ve kademesi, sıralı iki OpenCode Go seçimi döndüren bir Claude skill'idir — sonra bunlardan birini ✅ RECOMMENDED AI işaretler. Görevi asla çalıştırmaz. [Ne elde edersin](#-ne-elde-edersin) ve [Cevabı okumak](#-cevabı-okumak) ile başla.

### Claude Code'a ya da claude.ai'a nasıl kurarım?
Claude Code: [Hızlı başlangıç](#-hızlı-başlangıç)'taki tek satırı çalıştır ya da depoyu klonlayıp `./install.sh` (`Windows`'ta `install.ps1`) çalıştır. claude.ai: code execution'ı aç, sonra Settings → Custom Skills altında en yeni `model-secici.zip` dosyasını yükle. Her iki yol da doğrulama adımıyla [Kurulum](#-kurulum)'da anlatılır.

### Görevimi çalıştırır mı?
Hayır. Yalnızca yönlendirir: kullanılacak modeli ve eforu yazar, görevi Claude, Antigravity ya da OpenCode'da sen çalıştırırsın. Bkz. [Cevabı okumak](#-cevabı-okumak).

### API anahtarı gerektirir mi?
Hayır. Skill bir metin ve JSON dosyaları klasörüdür — Python, Node ya da API anahtarı gerekmez. OpenCode Go planı isteğe bağlıdır ve yalnızca `OpenCode:` satırına göre hareket etmek istersen gerekir; bkz. [Başlamadan önce](#başlamadan-önce).

### ✅ RECOMMENDED AI rozeti nasıl belirlenir?
Kural CF1, Claude satırını, Antigravity satırını ve OpenCode `#1`'i görevin kendi çıpalarında, her satırın koştuğu kademede karşılaştırır. Temiz bir öncelik için en az iki uyuşan çıpada her rakibe karşı performans ≥ 1,05× ve karşıt çıpa olmaması gerekir; aksi her durum OpenCode, sonra Antigravity, sonra Claude sırasına giden bir eşitliktir — bkz. [Nasıl karar verir](#-nasıl-karar-verir).

### Hangi modelleri kapsar?
Altı Claude modeli (Haiku 5.5, Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2, Mythos 5.2), katmanlara ayrılmış 23 puanlanan OpenCode Go modeli ve Antigravity'de Gemini 4 Neon / Carbon / Hydrogen. Tam liste [Model havuzu](#-model-havuzu)'nda.

### Claude'un 5 saatlik penceresini ve OpenCode Go kotasını nasıl korur?
Her kol için bu prompt'a en uygun modeli bağımsız benchmark'larla karşılaştırarak seçer; her kolun içinde görevin yetenek sınırında kalan en düşük kotalı model × eforla başlar ve premium modelleri yalnızca yükseltme olarak tutar. Go'nun ücretli modelleri tek bir kotayı paylaşır, bu yüzden model değiştirmek kotayı doldurmaz; bir limitin dolduğunu söyle, o kol karşılaştırmadan çıkar. Bkz. [Ne elde edersin](#-ne-elde-edersin) ve [Prompt nasıl yazılır](#prompt-nasıl-yazılır).

### Sohbetim yönlendiricinin cevabından sonra kendi önerisini ekliyor. Ne yapmalıyım?
Rozet yönlendiricinin önerisidir; sohbet modelleri bazen kendi yorumlarını ekler. claude.ai **Settings → Preferences** (veya Proje talimatları) bölümüne şu cümleyi ekle: *"model-secici cevabından sonra yorum, öneri ya da özet ekleme; yalnızca kod bloğunu ver ve başka bir model önerme."* Çelişki tekrarlarsa ekran görüntüsüyle issue olarak bildir.

### Alt ajanları (subagents) veya Orchestrator'ı önerir mi?
Evet, yalnızca mevcut satırların içinde isteğe bağlı kota/mekanizma ekleri olarak — kalite iddiası olarak değil; çünkü ana+ucuz-alt-ajan veya Orchestrator çiftleri için bağımsız ölçüm yoktur. Claude `Sonnet 5.5` veya `Opus 5.5` iken (`D >= 2`, `R <= 2`, `W >= 2`, `C >= 2`), `agentic-code`, `long-context` veya `research-synthesis` baskın ve salt-okunur keşif fazı varsa ` · subagents: Haiku 5.5 medium` ve `CLAUDE_CODE_SUBAGENT_MODEL` yerine çağrı başına `model: haiku` öneren `Subagents:` satırı eklenir (düzenleme, teşhis, doğrulama ve yargı ana modelde kalır). Görev `opusplan`'a yönlendirildiğinde Antigravity satırı AG2 model/kademesini değiştirmeden ` · Orchestrator: planner Neon high, executor Hydrogen high` ekler (Settings > Models > Orchestrator'daki belgelenmiş tek-ajan aktarım varsayılanları, paralel değil). Kural SUB4 her iki ekin de CF1 perf, eşitlik, rozet ve `Evidence:`'ı etkilemesini yasaklar; Opus+Sonnet yayılımı (`SUB2`) bağımsız benchmark çıkana dek parkta kalır.

### Benchmark verisi ne kadar güncel?
Yönlendirme politikası **iteration-59** (15 Aralık 2026) ve AA Intelligence Index sütunu **v5.0.2** (24 Kasım 2026, 1 Aralık 2026'da okundu); fiyatlar, limitler ve saklama koşulları satır bazında tarihlidir. Bkz. [Hisle değil, kanıtla](#-hisle-değil-kanıtla).

<br>

## 🗂 Depo haritası

```text
skill/                       Skill'in kendisi — yönlendirirken yalnızca SKILL.md okunur
  SKILL.md                   Yönlendirme kuralları (tek doğruluk kaynağı)
  opencode-benchmarks.md     OpenCode kanıtı, model başına, kaynaklarıyla
  opencode-evidence.json     Kontrollerin türetildiği makine-okunur kanıt
  reference.md               Claude fiyat, limit, benchmark notları (denetim verisi)
evals/                       Regresyon seti, not verici, politika aynası, son koşu geçmişi
scripts/                     Tutarlılık kontrolleri ve kanıt araçları
docs/                        Nasıl çalışır, görseller, lansman notları
dist/model-secici.zip        claude.ai'a yüklemeye hazır skill (yalnız release'de üretilir)
claude-ai/                   Code execution kapalıyken düz metin yedeği
install.sh · install.ps1     Claude Code için tek komutla kurulum
.github/workflows/          CI: yukarıdaki kontroller her push ve pull request'te
CHANGELOG.md                 Her politika iterasyonu, en yeni en üstte
```

## 🤝 Katkı

Model özelliklerinde, fiyatlarda, limitlerde, saklama koşullarında, efor varsayılanlarında ya da **benchmark kayıtlarında** düzeltmeler çok değerlidir — birincil kaynağı belirt, sayının yanına harness, efor ve tarihi yaz. Kural değişiklikleri yukarıdaki kontrolleri yeşil tutmalı. Bkz. **[CONTRIBUTING.md](CONTRIBUTING.md)**.

## 📄 Lisans

MIT — bkz. [LICENSE](LICENSE).

<div align="center">
<br>

*Üç yapay zekâ aboneliğini yeteneğe göre yönlendirir ve her birinin limitlerini korur.*

</div>
