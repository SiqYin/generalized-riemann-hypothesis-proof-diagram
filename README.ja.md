[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粵語](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# 一般化リーマン予想 — 証明図

## 🙏 謝辞と出典

**上流リポジトリ [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)**、ならびにその基盤となった著者・貢献者の皆様に感謝します。**一般化リーマン予想（GRH）の証明を、自己完結した自然言語の、人間が読める形に変換**してくれたからです（`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`、§§1–7、Lean 4 対応ガイド付き）。この読みやすい自然言語証明がなければ、一枚で読める本図は作れませんでした。

**本リポジトリは、その上流の成果に基づいて作られています。** 上流の自然言語証明から、**一枚の「一図流」証明図**を抽出しました：GRH 証明の全流程——解析的帰着、円分 CM 体上の許容データ、定理 A / B / C、主不等式の相殺、最終閉合——を一枚に描き、**図の各部分が原証明の対応する節へ直接リンク**しています。

謝辞の連鎖：自然言語整理 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · 精簡 Lean 4 ソース [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · 原初の 2026-11-20 Lean 4 形式化：Levent Alpöge & Claude。

> **正しさの境界（最初にお読みください）：** 本図は*上流リポジトリが主張する*証明の連鎖を忠実に示すもので、独立した検証ではありません。上流自身が明記するとおり、自然言語テキストは LLM 生成で、**人間の数学者の査読を受けておらず、保証もありません**。厳密に確認されたのは Lean 4 コードがカーネルを通ること（公理は `propext`、`Classical.choice`、`Quot.sound` のみ、sorry なし）だけだとされ、con-leche 再生と全ソース構築の記録があります。本図だけで、GRH が同査読の意味で証明済みと断言しないでください。

## 🌐 証明図（ウェブサイト）

**URL：** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/（本リポジトリの About → Website にも掲載）

サイトは証明図を **11 言語**で提供します——English、简体中文、繁體中文、粵語、日本語、Français、Deutsch、Español、العربية、עברית、ئۇيغۇرچە（アラビア語・ヘブライ語・ウイグル語は右から左の鏡像表示）。ゲートウェイは次の優先順位で自動振り分けします（GitHub Pages は静的ホスティングのためクライアント側判定）：

1. **保存済みの手動選択**が最優先；
2. **ブラウザ／端末のシステム言語**：自動振り分け対象の言語のいずれかなら IP 層を飛ばして直接その言語へ（ウイグル語だけは自動選択されず、手動クリック専用）；
3. **VPN 検出**：VPN／プロキシ／Tor と検出された場合（IP 情報フラグ、または中国大陸タイムゾーン＋非中国出口 IP）は、IP 国判定より前に**简体中文**へ；
4. **IP の国**：フランス→フランス語；ドイツ、オーストリア→ドイツ語；中国大陸→简体中文；香港、マカオ→粵語（繁体字表記）；台湾→繁體中文；日本→日本語；スペインと南米（ブラジル除く）→スペイン語；イスラエル→ヘブライ語；中東・北アフリカのアラビア語公用国→アラビア語；
5. **既定**：その他→英語。

各ページの手動切替が常に自動振り分けより優先されます（選択は記憶されます）。注：静的ホスティングでの VPN 検出は最善努力であり、巧妙に偽装された出口は検出できない場合があります。

## 🗺️ 図の内容

0. **目標と最初の帰着**——定理 1.1（Dirichlet GRH）、定理 1.2（RH）；命題 1.3（関数等式）により右半平面非零 `Re s > 1/2 ⟹ L(s, χ) ≠ 0` に帰着。
1. **解析的帰着（§2）**——Mellin/Laplace 表示（定理 2.1）、二次ねじれ分離＋片側 Landau 補題（補題 2.2）、対数減衰（定理 2.5）、片側零点判定法（定理 2.3）。
2. **舞台（§3）**——円分 CM 体 `E = K(ζ_{q₁})` 上の許容データ、Behrend 疎集合 `Φ_b`、レベル `M, N`、目標空間 `V_Y`、ねじれ格子積公式（定理 3.4）；剰余恒等式 `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]`（命題 4.1）。
3. **三つの柱**——定理 A（§5、短い整形式の張る性）、定理 B（§6、少数平行移動による被覆 `(1 − 4/b²)d_T`）、定理 C（§7、長基の下界 `d_T(ℳ − 3ℒ) ≤ c + 2δ`）。
4. **挟み撃ち（§4.3）**——巨大項 `d_Tℳ` がちょうど相殺し、主不等式**定理 4.2：`m · rem ≤ f a log⁵ b`**。
5. **冪の節約（§4.3）**——定理 4.3：片側界 `R_{q₀}(y) ≤ y^(−1/2+ε)`。
6. **閉合**——法の格上げ `q₀ = 18480q`、定理 2.3、Euler 因子、命題 1.3 で定理 1.1・1.2 が閉じる。

図の各番号部分は、上流証明テキストの対応節（§1–§7）へ直接リンクしています。

## 🔎 このリポジトリを見つける

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization · リーマン予想 証明

## 📁 構成

- `docs/`——GitHub Pages サイト：`index.html` が言語ゲートウェイ；`en/`、`zh-cn/`、`zh-tw/`、`yue/`、`ja/`、`fr/`、`de/`、`es/`、`ar/`、`he/`、`ug/` が 11 言語版。
- `tools/build_site.py`——手書きのサイト生成器。11 言語を同一ソースから生成し同期を保つ。

## ライセンスと帰属

本リポジトリの図とサイトコードは、**上流証明への帰属表示付き**で閲覧・共有できます。再利用の際は [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)（およびその上流 `lsernau/grh-lean` @ `72fead10`、Alpöge & Claude）へのリンクとクレジットをお願いします。基盤となる証明テキストの権利は各著者に帰属します。
