# iteration-71 hedefli koşu (22 Aralık 2026)

**Durum: geçerli soğuk koşu DEĞİL; temiz yineleme bekliyor.** 12/12 geçti, ama alt ajanların başlangıç bağlamında yönetici oturumun görev metni vardı.

| Vaka | Sonuç | Bağlamda ipucu |
|---|---|---|
| `y1` `a4` `g1` `c1` | geçti | evet (ajan bildirdi) |
| `np4` `sub3` `big1` | geçti | evet (ajan bildirdi) |
| `o2` `a1` `o3` `ar1` `ter1` (komşular) | geçti | vakaya özgü ipucu bildirilmedi |

- Koşan: 2 taze alt ajan (`model: sonnet`), 6'şar vaka. Puanlayıcı değişmedi. Yineleme gerekmedi.
- `g1`: görev metni "işaretsiz hücrede `low-confidence` yazılmaz" diyordu; ajan yine de `low-confidence` yazdı, çünkü `SKILL.md` M1'in `max` hücresine `†` veriyor. Golden da artık M1 varyantından türetiliyor.
- İzole yineleme (`claude -p`, boş klasör, araçsız, hafızasız) denendi; CLI oturumunun süresi dolduğu için hiçbir vaka koşmadı.
- iteration-70 koşusunun aynı yolla kirlenip kirlenmediği denetlenmedi.
