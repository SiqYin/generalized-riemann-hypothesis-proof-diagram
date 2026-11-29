[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粤语](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# 广义黎曼猜想 — 证明图

## 🙏 致谢与来源

**感谢上游仓库 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)**——以及它所基于的各位作者与贡献者——**将广义黎曼猜想（GRH）的证明转换成了自包含、自然语言、人类可读的形式**（`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`，§§1–7），并配有 Lean 4 对照指南。没有这份可读的自然语言证明，就不可能有这样一张一页看完的图。

**本仓库正是基于上述上游工作生成的。** 我们从上游自然语言证明中提炼出这张**单页「一图流证明图」**：完整的 GRH 证明流程——解析归约、分圆 CM 域上的容许数据、定理 A / B / C、主不等式的对消与最终闭合——全部画在一张图上，且**图上的每一部分都直接链接到原证明的对应文段**。

致谢链：自然语言整理 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · 精简可读 Lean 4 源码 [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · 原始 2026-11-20 Lean 4 形式化：Levent Alpöge 与 Claude。

> **正确性边界（请先读）：** 本图忠实呈现的是*上游仓库所声称的*证明链，并非独立复核。上游仓库自己声明：其自然语言文本由 LLM 生成、**未经人类数学家审校、不作任何保证**；其称唯一经严格检验的是底层 Lean 4 代码通过 Lean 内核（仅用三条标准公理 `propext`、`Classical.choice`、`Quot.sound`，无 `sorry`），并有独立的 `con-leche` 内核重放与全源码构建记录。请勿仅凭本图断言 GRH 在传统同行评审意义上已被证明。

## 🌐 证明图（网站）

**网址：** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/（亦见本仓库 About → Website）

网站以 **11 种语言**呈现这张一页证明图——English、简体中文、繁體中文、粤语、日本語、Français、Deutsch、Español、العربية、עברית、ئۇيغۇرچە（阿拉伯语、希伯来语、维吾尔语界面为从右到左镜像）。网关按以下优先级自动分流（GitHub Pages 为静态托管，故为客户端检测）：

1. **已保存的手动选择**优先；
2. **浏览器/设备系统语言**：若系统首选语言在自动分流支持的语言之内，直接跳对应语言，跳过 IP 层（维吾尔语例外：永不自动选择，只能手动点击 ئۇيغۇرچە）；
3. **VPN 检测**：若检测到 VPN/代理/Tor（IP 情报标记，或中国大陆时区 + 非中国出口 IP），在 IP 国家识别之前先跳**简体中文**；
4. **IP 国家**：法国 → 法语；德国、奥地利 → 德语；中国大陆 → 简体中文；香港、澳门 → 粤语（繁体字书写）；台湾 → 繁體中文；日本 → 日语；西班牙及南美洲（巴西除外）→ 西班牙语；以色列 → 希伯来语；中东、北非阿拉伯语官方国家 → 阿拉伯语；
5. **默认**：其他情况 → 英语。

每页都有手动语言切换，并会覆盖自动分流（选择会被记住）。注：静态托管下 VPN 检测只能尽力而为，伪装良好的 VPN 出口可能无法被标记。

## 🗺️ 图上有什么

0. **目标与第一次归约**——定理 1.1（Dirichlet GRH）、定理 1.2（RH）；命题 1.3（函数方程）把一切归结为右半平面非零 `Re s > 1/2 ⟹ L(s, χ) ≠ 0`。
1. **解析归约（§2）**——Mellin/Laplace 表示（定理 2.1）、二次扭转分离 + 单侧 Landau 引理（引理 2.2）、对数衰减（定理 2.5）、单侧无零点判准（定理 2.3）。
2. **竞技场（§3）**——分圆 CM 域 `E = K(ζ_{q₁})` 上的容许数据、Behrend 稀疏集 `Φ_b`、级 `M, N`、目标空间 `V_Y`、扭转格乘积公式（定理 3.4）；余项恒等式 `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]`（命题 4.1）。
3. **三大支柱**——定理 A（§5，短整形式张成）、定理 B（§6，少数平移覆盖 `(1 − 4/b²)d_T`）、定理 C（§7，长基下界 `d_T(ℳ − 3ℒ) ≤ c + 2δ`）。
4. **夹逼（§4.3）**——巨项 `d_Tℳ` 精确对消，得主不等式**定理 4.2：`m · rem ≤ f a log⁵ b`**。
5. **幂节省（§4.3）**——定理 4.3：单侧界 `R_{q₀}(y) ≤ y^(−1/2+ε)`。
6. **闭合**——模升级 `q₀ = 18480q`、定理 2.3、Euler 因子，再由命题 1.3 闭合定理 1.1 与 1.2。

图上每个编号部分都直接链接到上游证明文本的对应章节（§1–§7）。

## 🔎 找到本仓库

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization · 黎曼猜想证明 · 广义黎曼猜想

## 📁 结构

- `docs/`——GitHub Pages 站点：`index.html` 为语言网关；`en/`、`zh-cn/`、`zh-tw/`、`yue/`、`ja/`、`fr/`、`de/`、`es/`、`ar/`、`he/`、`ug/` 为十一种语言的证明图。
- `tools/build_site.py`——手写的站点生成器，十一种语言由同一源码生成、保持同步。

## 许可与署名

本仓库的图与站点代码可供阅读与分享，但**须署名上游证明**：复用本图时请注明并链接 [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)（及其上游 `lsernau/grh-lean` @ `72fead10`、Alpöge 与 Claude）。底层证明文本归其各自作者所有。
