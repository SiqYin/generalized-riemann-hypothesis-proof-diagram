[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粤语](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# 廣義黎曼猜想 — 證明圖（粤语版）

## 🙏 多謝同來源

**多謝上游倉庫 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)**——同埋佢所基於嘅各位作者同貢獻者——**將廣義黎曼猜想（GRH）嘅證明轉換成自包含、自然語言、人類睇得明嘅形式**（`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`，§§1–7），仲配埋 Lean 4 對照指南。冇呢份睇得明嘅自然語言證明，就唔會有呢張一頁睇晒嘅圖。

**呢個倉庫正正係基於上面嘅上游工作生成嘅。** 我哋由上游自然語言證明提煉出呢張**單頁「一圖流證明圖」**：成個 GRH 證明流程——解析歸約、分圓 CM 域上面嘅容許數據、定理 A / B / C、主不等式嘅對消同最終閉合——全部畫喺一張圖上面，而且**圖上面每一部分都直接連結去原證明嘅對應文段**。

多謝鏈：自然語言整理 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · 精簡可讀 Lean 4 源碼 [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · 原始 2026-11-20 Lean 4 形式化：Levent Alpöge 同 Claude。

> **正確性邊界（請先睇）：** 呢張圖忠實呈現嘅係*上游倉庫所聲稱嘅*證明鏈，唔等於獨立複核。上游倉庫自己講明：佢嘅自然語言文本係由 LLM 生成、**未經人類數學家審校、唔作任何保證**；佢話唯一經嚴格檢驗嘅，係底層 Lean 4 代碼通過 Lean 內核（只用三條標準公理 `propext`、`Classical.choice`、`Quot.sound`，無 `sorry`），仲有獨立嘅 `con-leche` 內核重放同全源碼構建記錄。唔好淨係憑呢張圖就斷言 GRH 喺傳統同行評審意義上已經證明咗。

## 🌐 證明圖（網站）

**網址：** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/（亦見呢個倉庫 About → Website）

網站以 **11 種語言**呈現呢張一頁證明圖——English、简体中文、繁體中文、粤语、日本語、Français、Deutsch、Español、العربية、עברית、ئۇيغۇرچە（阿拉伯語、希伯來語、維吾爾語介面係由右到左鏡像）。網關按以下優先級自動分流（GitHub Pages 係靜態託管，所以係客戶端檢測）：

1. **已保存嘅手動選擇**優先；
2. **瀏覽器/設備系統語言**：若果系統首選語言喺自動分流支持嘅語言之內，就直接跳去對應語言，跳過 IP 層（維吾爾語例外：永不自動選擇，只可以手動撳 ئۇيغۇرچە）；
3. **VPN 檢測**：若果檢測到 VPN/代理/Tor（IP 情報標記，或者中國大陸時區 + 非中國出口 IP），喺 IP 國家識別之前先跳**简体中文**；
4. **IP 國家**：法國 → 法語；德國、奧地利 → 德語；中國大陸 → 简体中文；**香港、澳門 → 粤语（用繁體字書寫）**；台灣 → 繁體中文；日本 → 日語；西班牙同南美洲（巴西除外）→ 西班牙語；以色列 → 希伯來語；中東、北非阿拉伯語官方國家 → 阿拉伯語；
5. **默認**：其他情況 → 英語。

每頁都有手動語言切換，會覆蓋自動分流（選擇會被記住）。注：靜態託管之下 VPN 檢測只可以盡力而為，偽裝得好嘅 VPN 出口可能標記唔到。

## 🗺️ 圖上面有乜

0. **目標同第一次歸約**——定理 1.1（Dirichlet GRH）、定理 1.2（RH）；命題 1.3（函數方程）將一切歸結為右半平面非零 `Re s > 1/2 ⟹ L(s, χ) ≠ 0`。
1. **解析歸約（§2）**——Mellin/Laplace 表示（定理 2.1）、二次扭轉分離 + 單側 Landau 引理（引理 2.2）、對數衰減（定理 2.5）、單側無零點判準（定理 2.3）。
2. **競技場（§3）**——分圓 CM 域 `E = K(ζ_{q₁})` 上面嘅容許數據、Behrend 稀疏集 `Φ_b`、級 `M, N`、目標空間 `V_Y`、扭轉格乘積公式（定理 3.4）；餘項恆等式 `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]`（命題 4.1）。
3. **三大支柱**——定理 A（§5，短整形式張成）、定理 B（§6，少數平移覆蓋 `(1 − 4/b²)d_T`）、定理 C（§7，長基下界 `d_T(ℳ − 3ℒ) ≤ c + 2δ`）。
4. **夾逼（§4.3）**——巨項 `d_Tℳ` 精確對消，得出主不等式**定理 4.2：`m · rem ≤ f a log⁵ b`**。
5. **冪節省（§4.3）**——定理 4.3：單側界 `R_{q₀}(y) ≤ y^(−1/2+ε)`。
6. **閉合**——模升級 `q₀ = 18480q`、定理 2.3、Euler 因子，再由命題 1.3 閉合定理 1.1 同 1.2。

圖上面每個編號部分都直接連結去上游證明文本嘅對應章節（§1–§7）；成個方框就係連結，鼠標移上去會變深。

## 🔎 搵到呢個倉庫

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization · 黎曼猜想證明 · 廣義黎曼猜想

## 📁 結構

- `docs/`——GitHub Pages 站點：`index.html` 係語言網關；`en/`、`zh-cn/`、`zh-tw/`、`yue/`、`ja/`、`fr/`、`de/`、`es/`、`ar/`、`he/`、`ug/` 係十一種語言嘅證明圖。
- `tools/build_site.py`——手寫嘅站點生成器，十一種語言由同一源碼生成、保持同步。

## 許可同署名

呢個倉庫嘅圖同站點代碼可以閱讀同分享，但**要署名上游證明**：複用呢張圖嗰陣請註明並連結 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)（同佢嘅上游 `lsernau/grh-lean` @ `72fead10`、Alpöge 同 Claude）。底層證明文本歸佢哋各自嘅作者所有。
