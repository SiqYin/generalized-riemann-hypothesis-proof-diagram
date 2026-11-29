[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粵語](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# Verallgemeinerte Riemannsche Vermutung — Beweisdiagramm

## 🙏 Danksagung und Quelle

**Danke an das vorgelagerte Repository [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)** — und an die Autorinnen, Autoren und Beitragenden, auf denen es aufbaut — **dafür, den Beweis der Verallgemeinerten Riemannschen Vermutung (GRH) in eine eigenständige, natürlichsprachige, für Menschen lesbare Form überführt zu haben** (`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`, §§1–7), samt Lean-4-Entsprechungsführer. Ohne diesen lesbaren natürlichsprachigen Beweis wäre ein einseitiges Diagramm wie dieses nicht möglich.

**Dieses Repository baut auf jener vorgelagerten Arbeit auf.** Aus dem natürlichsprachigen Beweis haben wir **ein einseitiges Beweisdiagramm** erstellt: der vollständige GRH-Beweisablauf — analytische Reduktion, zulässige Daten über einem zyklotomischen CM-Körper, die Sätze A / B / C, die Kürzung in der Hauptungleichung und der Abschluss — auf einer Seite gezeichnet, wobei **jeder Teil des Diagramms direkt auf den entsprechenden Abschnitt des Originalbeweises verlinkt**.

Danksagungskette: natürlichsprachige Darstellung [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · gestraffte Lean-4-Quelle [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · ursprüngliche Lean-4-Formalisierung vom 2026-11-20: Levent Alpöge & Claude.

> **Gültigkeitsgrenze (bitte zuerst lesen):** Dieses Diagramm stellt die Beweiskette getreu so dar, *wie das vorgelagerte Repository sie behauptet*; es ist keine unabhängige Prüfung. Das vorgelagerte Repository erklärt selbst, sein natürlichsprachiger Text sei LLM-generiert, **von keinem menschlichen Mathematiker geprüft und ohne Gewähr**; streng geprüft sei nur der Lean-4-Code, der den Lean-Kernel passiert (nur die drei Standardaxiome `propext`, `Classical.choice`, `Quot.sound`, kein `sorry`), mit unabhängigem `con-leche`-Replay und vollständigem Neubau aus den Quellen. Schließen Sie aus diesem Diagramm allein nicht, dass die GRH im Sinne der Fachbegutachtung als bewiesen gilt.

## 🌐 Das Diagramm (Website)

**Website:** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/ (auch unter *About → Website* dieses Repositorys)

Die Seite präsentiert das einseitige Diagramm in **11 Sprachen** — English, 简体中文, 繁體中文, 粵語, 日本語, Français, Deutsch, Español, العربية, עברית, ئۇيغۇرچە (Arabisch, Hebräisch und Uigurisch werden gespiegelt, von rechts nach links, dargestellt). Das Gateway leitet jede Besucherin und jeden Besucher automatisch weiter, in dieser Prioritätsreihenfolge (clientseitig, da GitHub Pages statisch ist):

1. **Gespeicherte manuelle Wahl** — immer vorrangig;
2. **Browser-/Gerätesprache** — gehört eine bevorzugte Systemsprache zu den sechs angebotenen, geht es direkt dorthin, die IP-Ebene wird übersprungen;
3. **VPN-Erkennung** — wird die Verbindung als VPN/Proxy/Tor erkannt (IP-Intelligenz-Markierungen oder Festlandchina-Zeitzone kombiniert mit einer Nicht-China-Ausgangs-IP), geht es vor jeder IP-Länderweiterleitung zu **简体中文**;
4. **IP-Land** — Frankreich → Français; Deutschland, Österreich → Deutsch; Festlandchina → 简体中文; Hongkong, Macau → 粵語 (Kantonesisch, in traditionellen Zeichen); Taiwan → 繁體中文; Japan → 日本語; Spanien und Südamerika (außer Brasilien) → Español; Israel → עברית; arabischsprachige Länder des Nahen Ostens und Nordafrikas → العربية;
5. **Standard** — alle übrigen Fälle → English.

Der manuelle Sprachumschalter auf jeder Seite hat immer Vorrang vor der automatischen Weiterleitung (die Wahl wird gespeichert). Hinweis: Bei rein statischem Hosting ist die VPN-Erkennung nur bestmöglich — ein gut getarnter VPN-Ausgang wird möglicherweise nicht markiert.

## 🗺️ Was das Diagramm zeigt

0. **Ziel und erste Reduktion** — Satz 1.1 (Dirichlet-GRH), Satz 1.2 (RV); Proposition 1.3 (Funktionalgleichung) reduziert alles auf das Nichtnullsein in der rechten Halbebene `Re s > 1/2 ⟹ L(s, χ) ≠ 0`.
1. **Analytische Reduktion (§2)** — Mellin/Laplace-Darstellung (Satz 2.1), quadratische Twist-Trennung + einseitiges Landau-Lemma (Lemma 2.2), logarithmischer Abfall (Satz 2.5), einseitiges nullstellenfreies Kriterium (Satz 2.3).
2. **Die Arena (§3)** — zulässige Daten über dem zyklotomischen CM-Körper `E = K(ζ_{q₁})`, Behrends dünne Menge `Φ_b`, Stufen `M, N`, Zielraum `V_Y`, Produktformel des getwisteten Gitters (Satz 3.4); Restidentität `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]` (Prop 4.1).
3. **Die drei Säulen** — Satz A (§5, Aufspannen durch kurze ganze Formen), Satz B (§6, Überdeckung `(1 − 4/b²)d_T` durch wenige Translate), Satz C (§7, untere Schranke `d_T(ℳ − 3ℒ) ≤ c + 2δ` für lange Basen).
4. **Die Zange (§4.3)** — der Riesenterm `d_Tℳ` kürzt sich exakt weg und liefert die Hauptungleichung **Satz 4.2: `m · rem ≤ f a log⁵ b`**.
5. **Potenzersparnis (§4.3)** — Satz 4.3: einseitige Schranke `R_{q₀}(y) ≤ y^(−1/2+ε)`.
6. **Abschluss** — Modul-Anhebung `q₀ = 18480q`, Satz 2.3, Euler-Faktoren, dann schließt Proposition 1.3 die Sätze 1.1 und 1.2.

Jeder nummerierte Teil des Diagramms verlinkt direkt auf den entsprechenden Abschnitt (§1–§7) des vorgelagerten Beweistextes.

## 🔎 Dieses Repository finden

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization · Riemannsche Vermutung Beweis

## 📁 Aufbau

- `docs/` — GitHub-Pages-Seite: `index.html` ist das Sprach-Gateway; `en/`, `zh-cn/`, `zh-tw/`, `yue/`, `ja/`, `fr/`, `de/`, `es/`, `ar/`, `he/`, `ug/` enthalten die elf Sprachversionen des Diagramms.
- `tools/build_site.py` — der handgeschriebene Seitengenerator; alle elf Sprachen werden aus einer Quelle erzeugt und bleiben synchron.

## Lizenz und Zuschreibung

Diagramm und Seitencode dieses Repositorys dürfen **mit Zuschreibung an den vorgelagerten Beweis** gelesen und geteilt werden: Bitte nennen und verlinken Sie bei Wiederverwendung [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) (und dessen eigene Vorgänger, `lsernau/grh-lean` @ `72fead10`, Alpöge & Claude). Der zugrunde liegende Beweistext gehört seinen jeweiligen Autoren.
