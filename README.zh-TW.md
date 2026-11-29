[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粵語](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# 廣義黎曼猜想 — 證明圖

## 🙏 致謝與來源

**感謝上游倉庫 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)**——以及它所基於的各位作者與貢獻者——**將廣義黎曼猜想（GRH）的證明轉換成了自包含、自然語言、人類可讀的形式**（`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`，§§1–7），並配有 Lean 4 對照指南。沒有這份可讀的自然語言證明，就不可能有這樣一張一頁看完的圖。

**本倉庫正是基於上述上游工作生成的。** 我們從上游自然語言證明中提煉出這張**單頁「一圖流證明圖」**：完整的 GRH 證明流程——解析歸約、分圓 CM 域上的容許數據、定理 A / B / C、主不等式的對消與最終閉合——全部畫在一張圖上，且**圖上的每一部分都直接連結到原證明的對應文段**。

致謝鏈：自然語言整理 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · 精簡可讀 Lean 4 源碼 [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · 原始 2026-11-20 Lean 4 形式化：Levent Alpöge 與 Claude。

> **正確性邊界（請先讀）：** 本圖忠實呈現的是*上游倉庫所聲稱的*證明鏈，並非獨立複核。上游倉庫自己聲明：其自然語言文本由 LLM 生成、**未經人類數學家審校、不作任何保證**；其稱唯一經嚴格檢驗的是底層 Lean 4 代碼通過 Lean 內核（僅用三條標準公理 `propext`、`Classical.choice`、`Quot.sound`，無 `sorry`），並有獨立的 `con-leche` 內核重放與全源碼構建記錄。請勿僅憑本圖斷言 GRH 在傳統同行評審意義上已被證明。

## 🌐 證明圖（網站）

**網址：** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/（亦見本倉庫 About → Website）

網站以 **11 種語言**呈現這張一頁證明圖——English、简体中文、繁體中文、粵語、日本語、Français、Deutsch、Español、العربية、עברית、ئۇيغۇرچە（阿拉伯語、希伯來語、維吾爾語介面為由右到左鏡像）。網關按以下優先級自動分流（GitHub Pages 為靜態託管，故為客戶端檢測）：

1. **已保存的手動選擇**優先；
2. **瀏覽器/設備系統語言**：若系統首選語言在自動分流支持的語言之內，直接跳對應語言，跳過 IP 層（維吾爾語例外：永不自動選擇，只能手動點擊 ئۇيغۇرچە）；
3. **VPN 檢測**：若檢測到 VPN/代理/Tor（IP 情報標記，或中國大陸時區 + 非中國出口 IP），在 IP 國家識別之前先跳**简体中文**；
4. **IP 國家**：法國 → 法語；德國、奧地利 → 德語；中國大陸 → 简体中文；香港、澳門 → 粵語（繁體字書寫）；台灣 → 繁體中文；日本 → 日語；西班牙及南美洲（巴西除外）→ 西班牙語；以色列 → 希伯來語；中東、北非阿拉伯語官方國家 → 阿拉伯語；
5. **默認**：其他情況 → 英語。

每頁都有手動語言切換，並會覆蓋自動分流（選擇會被記住）。注：靜態託管下 VPN 檢測只能盡力而為，偽裝良好的 VPN 出口可能無法被標記。

## 🗺️ 圖上有什麼

0. **目標與第一次歸約**——定理 1.1（Dirichlet GRH）、定理 1.2（RH）；命題 1.3（函數方程）把一切歸結為右半平面非零 `Re s > 1/2 ⟹ L(s, χ) ≠ 0`。
1. **解析歸約（§2）**——Mellin/Laplace 表示（定理 2.1）、二次扭轉分離 + 單側 Landau 引理（引理 2.2）、對數衰減（定理 2.5）、單側無零點判準（定理 2.3）。
2. **競技場（§3）**——分圓 CM 域 `E = K(ζ_{q₁})` 上的容許數據、Behrend 稀疏集 `Φ_b`、級 `M, N`、目標空間 `V_Y`、扭轉格乘積公式（定理 3.4）；餘項恆等式 `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]`（命題 4.1）。
3. **三大支柱**——定理 A（§5，短整形式張成）、定理 B（§6，少數平移覆蓋 `(1 − 4/b²)d_T`）、定理 C（§7，長基下界 `d_T(ℳ − 3ℒ) ≤ c + 2δ`）。
4. **夾逼（§4.3）**——巨項 `d_Tℳ` 精確對消，得主不等式**定理 4.2：`m · rem ≤ f a log⁵ b`**。
5. **冪節省（§4.3）**——定理 4.3：單側界 `R_{q₀}(y) ≤ y^(−1/2+ε)`。
6. **閉合**——模升級 `q₀ = 18480q`、定理 2.3、Euler 因子，再由命題 1.3 閉合定理 1.1 與 1.2。

圖上每個編號部分都直接連結到上游證明文本的對應章節（§1–§7）。

## 🔎 找到本倉庫

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization · 黎曼猜想證明 · 廣義黎曼猜想

## 📁 結構

- `docs/`——GitHub Pages 站點：`index.html` 為語言網關；`en/`、`zh-cn/`、`zh-tw/`、`yue/`、`ja/`、`fr/`、`de/`、`es/`、`ar/`、`he/`、`ug/` 為十一種語言的證明圖。
- `tools/build_site.py`——手寫的站點生成器，十一種語言由同一源碼生成、保持同步。

## 許可與署名

本倉庫的圖與站點代碼可供閱讀與分享，但**須署名上游證明**：複用本圖時請註明並連結 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)（及其上游 `lsernau/grh-lean` @ `72fead10`、Alpöge 與 Claude）。底層證明文本歸其各自作者所有。
