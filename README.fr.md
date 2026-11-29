[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粵語](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# Hypothèse de Riemann généralisée — Schéma de preuve

## 🙏 Remerciements et source

**Merci au dépôt en amont [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)** — et aux auteurs et contributeurs sur lesquels il repose — **pour avoir converti la preuve de l’hypothèse de Riemann généralisée (GRH) en une forme autonome, en langage naturel, lisible par un humain** (`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`, §§1–7), accompagnée d’un guide de correspondance Lean 4. Sans cette preuve lisible en langage naturel, un schéma d’une page comme celui-ci serait impossible.

**Ce dépôt est fondé sur ce travail en amont.** À partir de la preuve en langage naturel, nous avons créé **un schéma de preuve d’une seule page** : tout le déroulement de la preuve de la GRH — réduction analytique, données admissibles sur un corps CM cyclotomique, théorèmes A / B / C, annulation dans l’inégalité maîtresse et clôture finale — dessiné sur une page, **chaque partie du schéma étant liée directement à la section correspondante de la preuve originale**.

Chaîne de crédit : exposition en langage naturel [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · source Lean 4 simplifiée [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · formalisation Lean 4 originale du 2026-11-20 : Levent Alpöge & Claude.

> **Limite de validité (à lire d’abord) :** ce schéma présente fidèlement la chaîne de preuve *telle que le dépôt en amont la revendique* ; ce n’est pas une vérification indépendante. Le dépôt en amont déclare lui-même que son texte en langage naturel a été généré par un LLM, **sans relecture par un mathématicien humain et sans garantie** ; selon lui, la seule partie rigoureusement vérifiée est le code Lean 4 passant le noyau Lean (trois axiomes standard seulement : `propext`, `Classical.choice`, `Quot.sound`, aucun `sorry`), avec rejeu indépendant `con-leche` et reconstruction complète depuis les sources. Ne concluez pas, sur ce seul schéma, que la GRH est établie au sens de l’évaluation par les pairs.

## 🌐 Le schéma (site web)

**Site :** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/ (aussi dans *About → Website* de ce dépôt)

Le site présente le schéma en **11 langues** — English, 简体中文, 繁體中文, 粵語, 日本語, Français, Deutsch, Español, العربية, עברית, ئۇيغۇرچە (l’arabe, l’hébreu et l’ouïghour sont affichés en miroir, de droite à gauche). La passerelle aiguille chaque visiteur automatiquement, dans cet ordre de priorité (côté client, GitHub Pages étant statique) :

1. **Choix manuel enregistré** — toujours prioritaire ;
2. **Langue du navigateur / de l’appareil** — si l’une des langues système préférées fait partie des six proposées, le visiteur y va directement et la couche IP est sautée ;
3. **Détection VPN** — si la connexion est détectée comme VPN/proxy/Tor (marqueurs d’intelligence IP, ou fuseau horaire de Chine continentale combiné à une IP de sortie hors de Chine), le visiteur est dirigé vers le **chinois simplifié**, avant tout aiguillage par pays IP ;
4. **Pays IP** — France → Français ; Allemagne, Autriche → Deutsch ; Chine continentale → 简体中文 ; Hong Kong, Macao → 粵語 (cantonais, en caractères traditionnels) ; Taïwan → 繁體中文 ; Japon → 日本語 ; Espagne et Amérique du Sud (hors Brésil) → Español ; Israël → עברית ; pays arabophones du Moyen-Orient et d’Afrique du Nord → العربية ;
5. **Par défaut** — tous les autres cas → English.

Le sélecteur manuel présent sur chaque page l’emporte toujours sur l’aiguillage automatique (le choix est mémorisé). Remarque : sur un hébergement purement statique, la détection VPN est au mieux des efforts — une sortie VPN bien déguisée peut ne pas être marquée.

## 🗺️ Contenu du schéma

0. **Objectif et première réduction** — Théorème 1.1 (GRH de Dirichlet), Théorème 1.2 (HR) ; la Proposition 1.3 (équation fonctionnelle) réduit tout à la non-annulation dans le demi-plan droit `Re s > 1/2 ⟹ L(s, χ) ≠ 0`.
1. **Réduction analytique (§2)** — représentation de Mellin/Laplace (Thm 2.1), séparation des twists quadratiques + lemme unilatéral de Landau (Lemme 2.2), décroissance logarithmique (Thm 2.5), critère unilatéral sans zéro (Thm 2.3).
2. **L’arène (§3)** — données admissibles sur le corps CM cyclotomique `E = K(ζ_{q₁})`, ensemble creux de Behrend `Φ_b`, niveaux `M, N`, espace cible `V_Y`, formule du produit du réseau tordu (Thm 3.4) ; identité du reste `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]` (Prop 4.1).
3. **Les trois piliers** — Théorème A (§5, engendrement par les formes entières courtes), Théorème B (§6, couverture `(1 − 4/b²)d_T` par peu de translatés), Théorème C (§7, borne inférieure `d_T(ℳ − 3ℒ) ≤ c + 2δ` pour les longues bases).
4. **L’étau (§4.3)** — le terme énorme `d_Tℳ` s’annule exactement, donnant l’inégalité maîtresse **Théorème 4.2 : `m · rem ≤ f a log⁵ b`**.
5. **Gain en puissance (§4.3)** — Théorème 4.3 : borne unilatérale `R_{q₀}(y) ≤ y^(−1/2+ε)`.
6. **Clôture** — relèvement du module `q₀ = 18480q`, Théorème 2.3, facteurs d’Euler, puis la Proposition 1.3 conclut les Théorèmes 1.1 et 1.2.

Chaque partie numérotée du schéma renvoie directement à la section correspondante (§1–§7) du texte de preuve en amont.

## 🔎 Trouver ce dépôt

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization · hypothèse de Riemann preuve

## 📁 Structure

- `docs/` — site GitHub Pages : `index.html` est la passerelle de langue ; `en/`, `zh-cn/`, `zh-tw/`, `yue/`, `ja/`, `fr/`, `de/`, `es/`, `ar/`, `he/`, `ug/` contiennent les onze versions.
- `tools/build_site.py` — générateur de site écrit à la main ; les onze langues sont produites depuis une seule source et restent synchronisées.

## Licence et attribution

Le schéma et le code du site de ce dépôt peuvent être lus et partagés **avec attribution à la preuve en amont** : veuillez créditer et lier [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) (et son propre amont, `lsernau/grh-lean` @ `72fead10`, Alpöge & Claude) lors de toute réutilisation. Le texte de preuve sous-jacent appartient à ses auteurs respectifs.
