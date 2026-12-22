# iteration-71 hedefli soğuk koşu (22 Aralık 2026)

**Geçerli koşu: `isolated-sonnet-5-6/`, 12/12 ilk koşuda geçti.** İki kez kalan vaka yok.

Hedefler: `y1` `a4` `np4` `g1` `c1` `sub3` `big1`. Komşular: `o2` `o3` `ar1` `ter1` `a1`.

| Klasör | Koşan | Sonuç | Geçerli mi |
|---|---|---|---|
| `isolated-sonnet-5-6/` | `claude -p`, `claude-sonnet-5-6` | 12/12 | **evet** |
| `isolated-sonnet-5-5/` | `claude -p`, `claude-sonnet-5-5` (`sonnet` takma adı bunu açtı) | 11/12; `np4` kaldı, `retry/`'de geçti | ek bilgi |
| `subagent-contaminated/` | Agent aracı, `model: sonnet` | 12/12 | **hayır** |

- **Kirlenme:** uygulama, yönetici oturumun görev metnini alt ajanların bağlamına kopyalıyor; iki ajan da 7 hedef vakada ipucu gördüğünü bildirdi.
- **İzole koşu:** boş klasör, araç yok, ayar ve hafıza yok; girdi yalnız `SKILL.md` + vaka kimliği + prompt. 6'şar vakalık iki süreç. Araç olmadığı için cevapları dosyaya betik ayırdı.
- **Sonnet 5.5 `np4` kalışı:** ilk-token şartını kaçırdı, vakayı düz `D ≤ 1` işi gibi yönlendirdi (kararsızlık).
- **`g1`:** golden artık M1'in `max` varyantından türetiliyor (`CL †`), bu yüzden `low-confidence` bekler.
- iteration-70 koşusu da Agent aracıyla yapıldı; aynı yolla kirlenip kirlenmediği denetlenmedi.
- Sonraki koşular için: alt ajan yerine `claude -p --model claude-sonnet-5-6` (takma ad değil, tam model kimliği).
