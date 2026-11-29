[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粤语](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# Generalized Riemann Hypothesis — Proof Diagram

## 🙏 Acknowledgements & Source

**Thank you to the upstream repository [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)** — and to the authors and contributors it builds on — **for converting the proof of the Generalized Riemann Hypothesis (GRH) into a self-contained, natural-language, human-readable form** (`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`, §§1–7), together with its Lean 4 correspondence guide. Without that readable natural-language proof, a one-page visual summary like this one would not be possible.

**This repository is based on that upstream work.** From the upstream natural-language proof we created **one single-page "proof diagram" (一图流证明图)**: the complete GRH proof flow — analytic reduction, admissible cyclotomic CM data, Theorems A / B / C, the master-inequality cancellation, and the final closure — drawn on one page, with **every part of the diagram linked to the corresponding section of the original proof**.

Upstream chain of credit: natural-language exposition by [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · streamlined Lean 4 source [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · original 2026-11-20 Lean 4 formalization by Levent Alpöge & Claude.

> **Correctness boundary (please read):** This diagram faithfully presents the proof chain *as claimed by the upstream repository*; it is not an independent verification. The upstream repository itself states that its natural-language text was LLM-generated, has **not** been reviewed by a human mathematician, and carries no guarantee; it states that the only rigorously checked part is the underlying Lean 4 code passing the Lean kernel (only the three standard axioms `propext`, `Classical.choice`, `Quot.sound`, no `sorry`), with independent `con-leche` kernel-replay and full from-source build records. Do not cite this diagram alone as evidence that GRH is settled in the traditional peer-reviewed sense.

## 🌐 The Diagram (website)

**Website:** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/ (also set in this repository's *About → Website*)

The hosted page presents the one-page proof diagram in **11 languages** — English, 简体中文, 繁體中文, 粤语, 日本語, Français, Deutsch, Español, العربية, עברית, ئۇيغۇرچە. The gateway routes each visitor automatically, in this priority order (client-side, because GitHub Pages is static):

1. **Saved manual choice** — a language the visitor previously picked always wins.
2. **Browser/device system language** — if any preferred system language is one of the languages offered for auto-routing (English, 中文, 粤语, 日本語, Français, Deutsch, Español, العربية, עברית), the visitor goes straight to it (简体 for `zh-CN`/`zh-Hans`, 繁體 for `zh-TW`/`zh-Hant`, 粤语 for `yue`/`zh-HK`/`zh-MO`, etc.) and the IP layer is skipped entirely. **Uyghur is the one exception: it is never auto-selected** — it is available only by manually clicking ئۇيغۇرچە.
3. **VPN detection** — if the connection is detected as VPN/proxy/Tor (IP-intelligence flags, or a mainland-China timezone combined with a non-China exit IP), the visitor is routed to **简体中文**, before any IP-country routing.
4. **IP country** — France → Français; Germany, Austria → Deutsch; Mainland China → 简体中文; Hong Kong, Macau → 粤语 (Cantonese, written in Traditional characters); Taiwan → 繁體中文; Japan → 日本語; Spain and South America except Brazil → Español; Israel → עברית; Arab-official countries of the Middle East and North Africa → العربية.
5. **Default** — all other cases → English.

A manual language switcher is on every page and always overrides the automatic routing (the choice is remembered). Note: on a purely static host, VPN detection is best-effort — a well-disguised VPN exit may not be flagged.

## 🗺️ What is on the diagram

0. **Goal & first reduction** — Theorem 1.1 (Dirichlet GRH), Theorem 1.2 (RH); Proposition 1.3 (functional equation) reduces everything to right half-plane non-vanishing `Re s > 1/2 ⟹ L(s, χ) ≠ 0`.
1. **Analytic reduction (§2)** — Mellin/Laplace representation (Thm 2.1), quadratic-twist separation + one-sided Landau lemma (Lemma 2.2), logarithmic decay (Thm 2.5), and the one-sided zero-free criterion (Thm 2.3).
2. **The arena (§3)** — admissible data over the cyclotomic CM field `E = K(ζ_{q₁})`, Behrend-sparse `Φ_b`, levels `M, N`, target space `V_Y`, and the twisted-lattice product formula (Thm 3.4); the remainder identity `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]` (Prop 4.1).
3. **Three pillars** — Theorem A (§5, spanning by short integral forms), Theorem B (§6, coverage `(1 − 4/b²)d_T` by few translates), Theorem C (§7, long-basis lower bound `d_T(ℳ − 3ℒ) ≤ c + 2δ`).
4. **The squeeze (§4.3)** — the huge height `d_Tℳ` cancels identically, giving the master inequality **Theorem 4.2: `m · rem ≤ f a log⁵ b`**.
5. **Power saving (§4.3)** — Theorem 4.3: one-sided bound `R_{q₀}(y) ≤ y^(−1/2+ε)`.
6. **Closure** — modulus upgrade `q₀ = 18480q`, Theorem 2.3, Euler factors, then Proposition 1.3 closes Theorems 1.1 & 1.2.

Every numbered part of the hosted diagram links directly to the matching section (§1–§7) of the upstream proof text.

## 🔎 Find this repository

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization

## 📁 Layout

- `docs/` — GitHub Pages site: `index.html` is the language gateway; `en/`, `zh-cn/`, `zh-tw/`, `yue/`, `ja/`, `fr/`, `de/`, `es/`, `ar/`, `he/`, `ug/` hold the eleven language versions of the diagram (Arabic, Hebrew and Uyghur are mirrored right-to-left).
- `tools/build_site.py` — the hand-written generator that builds the site (content, links, gateway) from one source, so all six languages stay in sync.

## License & attribution

Diagram text and site code in this repository are released for reading and sharing **with attribution to the upstream proof**: please credit and link [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) (and its own upstream, `lsernau/grh-lean` @ `72fead10`, Alpöge & Claude) whenever you reuse this diagram. The underlying proof exposition belongs to its respective authors.
