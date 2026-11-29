#!/usr/bin/env python3
# Hand-written generator: one source -> gateway + 6 language diagram pages.
# Links: every diagram part links to the matching section of the upstream proof
# (sdyy1990/riemann-hypothesis, GRH_Proof_EN.md / GRH_Proof_ZH.md).
import os, json, re

ROOT = os.path.join(os.path.dirname(__file__), "..", "docs")
UP = "https://github.com/sdyy1990/riemann-hypothesis/blob/main/"
EN_DOC = UP + "GRH_Proof_EN.md"
ZH_DOC = UP + "GRH_Proof_ZH.md"

ANCH = {
 "en": {"s1":"#1-introduction-and-main-results",
        "s2":"#2-analytic-reduction-weighted-prime-power-remainders-and-the-one-sided-zero-free-criterion",
        "s3":"#3-admissible-data-cyclotomic-cm-fields-and-twisted-lattice-height-theory",
        "s4":"#4-the-three-core-arithmetic-theorems-and-closure-of-the-main-proof",
        "s5":"#5-proof-of-theorem-a-derivative-divisibility-seesaw-identity-elementary-divisors-and-archimedean-size",
        "s6":"#6-proof-of-theorem-b-spectral-second-moment-and-global-large-sieve",
        "s7":"#7-proof-of-theorem-c-chain-determinant-single-step-comparison-operators-and-galois-congruences"},
 "zh": {"s1":"#1-引言与主要结果",
        "s2":"#2-解析归约加权素数幂余项与单侧零点判准",
        "s3":"#3-容许数据分圆-cm-域与扭转格高度理论",
        "s4":"#4-三大核心算术定理与主证明闭合",
        "s5":"#5-定理-a-的证明导数整除跷跷板恒等式初等因子与阿基米德尺寸",
        "s6":"#6-定理-b-的证明谱二阶矩与整体大筛法",
        "s7":"#7-定理-c-的证明链行列式单步比较算子与伽罗瓦同余"},
}
# which proof doc each site language links to
DOCLANG = {"en":"en","fr":"en","de":"en","ja":"en","es":"en","ar":"en","he":"en","ug":"en","zh-cn":"zh","zh-tw":"zh","yue":"zh"}
RTL = {"ar","he","ug"}  # mirrored (right-to-left) interfaces
LANGS = [("en","English"),("zh-cn","简体中文"),("zh-tw","繁體中文"),("yue","粵語"),("ja","日本語"),("fr","Français"),("de","Deutsch"),("es","Español"),("ar","العربية"),("he","עברית"),("ug","ئۇيغۇرچە")]

CSS = """
*{box-sizing:border-box;margin:0;padding:0}body{background:#eef1f5;font-family:system-ui,'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif;color:#17202b}
.page{max-width:1560px;margin:0 auto;background:#fbfcfe;padding:28px 30px 22px}h1{font-size:32px}.sub{color:#526173;font-size:15px;margin-top:4px}
.warn{margin-top:12px;background:#fff4e5;border:1.5px solid #d9930d;border-radius:10px;padding:10px 14px;font-size:14.5px;line-height:1.55}
.nav{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}.nav a{border:1.5px solid #7ea6d8;background:#e8f0fb;color:#17202b;border-radius:20px;padding:4px 13px;text-decoration:none;font-size:14px}.nav a.on{background:#24425f;color:#fff}
.dual{display:grid;grid-template-columns:1fr 1fr;gap:14px}.tri{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}@media(max-width:900px){.dual,.tri{grid-template-columns:1fr}}
.box{border-radius:10px;padding:12px 14px;border:1.5px solid}.box h3{font-size:19px;margin-bottom:6px}.box p,.box li{font-size:14.5px;line-height:1.5}.box ul{padding-left:18px}
.known{background:#e8f0fb;border-color:#7ea6d8}.build{background:#fff3d6;border-color:#d9a83e}.mid{background:#e2f4e6;border-color:#5da873;text-align:center}.final{background:#efe7fb;border:2.5px solid #7a5fc0;border-radius:12px;padding:14px;text-align:center}.final h3{font-size:22px}
.arrow{text-align:center;font-size:22px;color:#5b718c;padding:5px 0}.stage{display:flex;align-items:center;gap:10px;margin:14px 0 8px}.stage .no{background:#24425f;color:#fff;border-radius:50%;width:30px;height:30px;display:flex;align-items:center;justify-content:center;font-weight:700;flex:none}.stage h2{font-size:21px}.stage .line{flex:1;height:2px;background:#b9c7d8}
.formula{font-family:Georgia,serif;background:#fff;border:1px dashed #93a9c4;border-radius:8px;padding:7px 10px;margin:7px 0;font-size:15px;text-align:center}
.src{display:inline-block;margin-top:8px;font-size:13px}.foot{margin-top:12px;font-size:12.5px;color:#5a6a7f;line-height:1.6;border-top:1px solid #ccd6e2;padding-top:8px}a{color:#1b5cb8}
a.boxlink{display:block;text-decoration:none;color:inherit;cursor:pointer}
a.boxlink>.box{height:100%;transition:filter .15s ease,box-shadow .15s ease}
a.boxlink>.final{transition:filter .15s ease,box-shadow .15s ease}
a.boxlink:hover>.box,a.boxlink:hover>.final{filter:brightness(.93);box-shadow:0 3px 12px rgba(23,32,43,.20)}
a.boxlink:focus-visible>.box,a.boxlink:focus-visible>.final{outline:2.5px solid #1b5cb8;outline-offset:2px}
html[dir="rtl"] .formula{direction:ltr;unicode-bidi:embed}
html[dir="rtl"] .box ul{padding-left:0;padding-right:18px}
html[dir="rtl"] .foot{direction:rtl}
"""

def wrap_boxes(html, urls, label):
    """Wrap each top-level .box element in an anchor to its proof section:
    the whole box is the link (no separate 'read this section' line)."""
    out = []; i = 0; n = len(html); bi = 0
    while True:
        j = html.find('<div class="box', i)
        if j < 0:
            out.append(html[i:]); break
        out.append(html[i:j])
        depth = 0; k = j
        while k < n:  # find the matching </div> by depth counting
            o = html.find('<div', k); c = html.find('</div>', k)
            if c < 0: k = n; break
            if 0 <= o < c: depth += 1; k = o + 4
            else:
                depth -= 1; k = c + 6
                if depth == 0: break
        url = urls[min(bi, len(urls) - 1)]; bi += 1
        out.append(f'<a class="boxlink" href="{url}" target="_blank" rel="noopener" title="📖 {label}">{html[j:k]}</a>')
        i = k
    return "".join(out)

def strip_rtl_h3(html):
    """RTL pages: drop the leading section-number prefix of a box heading when the
    heading already carries the number in its theorem label (e.g. '2.1 Mellin ·
    Thm 2.1'), so the number is not shown twice at both ends of the RTL line."""
    def rep(m):
        inner = m.group(1)
        mm = re.match(r'^\s*(\d+(?:[.–\-]\d+)*)\s+', inner)
        if mm and re.search(r'\d', inner[mm.end():]):
            return '<h3>' + inner[mm.end():] + '</h3>'
        return m.group(0)
    return re.sub(r'<h3>(.*?)</h3>', rep, html)

def page(lang, L):
    doc = EN_DOC if DOCLANG[lang]=="en" else ZH_DOC
    A = ANCH[DOCLANG[lang]]
    nav = "".join(f'<a class="{"on" if c==lang else ""}" href="../{c}/" data-lang="{c}">{n}</a>' for c,n in LANGS)
    steps = L["steps"]  # list of (sec, title, html)
    blocks = []
    for i,(sec,title,html) in enumerate(steps):
        secs = ["s5","s6","s7"] if sec == "s5" else [sec]  # pillars step: box A->§5, B->§6, C->§7
        urls = [f"{doc}{A[s]}" for s in secs]
        if lang in RTL: html = strip_rtl_h3(html)
        blocks.append(f'<div class="stage"><div class="no">{i}</div><h2>{title}</h2><div class="line"></div></div>' + wrap_boxes(html, urls, L["src"]))
    body = '\n<div class="arrow">▼</div>\n'.join(blocks) + f'\n<div class="arrow">▼</div>\n<a class="boxlink" href="{doc}{A["s4"]}" target="_blank" rel="noopener" title="📖 {L["src"]}"><div class="final"><h3>{L["final_t"]}</h3><p>{L["final"]}</p></div></a>'
    dirattr = ' dir="rtl"' if lang in RTL else ''
    return f"""<!DOCTYPE html><html lang="{lang}"{dirattr}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{L['title']}</title><meta name="description" content="{L['desc']}"><link rel="stylesheet" href="../assets/style.css"></head><body><div class="page">
<nav class="nav">{nav}</nav><h1>{L['title']}</h1><div class="sub">{L['sub']}</div><div class="warn">{L['warn']}</div>
{body}<div class="foot">{L['foot']}</div></div>
<script>document.querySelectorAll('[data-lang]').forEach(a=>a.addEventListener('click',()=>localStorage.setItem('grh-lang',a.dataset.lang)));</script>
</body></html>"""

GATEWAY = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Generalized Riemann Hypothesis — Proof Diagram</title><meta name="description" content="Riemann hypothesis proof, in natural language and readable on one page: a one-page diagram of the Generalized Riemann Hypothesis proof, linked section by section to the source proof.">
<style>body{font-family:system-ui,sans-serif;background:#fbfcfe;color:#17202b;text-align:center;padding:48px 20px}a{display:inline-block;margin:6px;border:1.5px solid #7ea6d8;background:#e8f0fb;border-radius:20px;padding:8px 18px;color:#17202b;text-decoration:none}</style></head>
<body><h1>Generalized Riemann Hypothesis — Proof Diagram</h1><p>Detecting your region to choose a language… / 正在根据你的 IP 选择语言…</p>
<p><a href="en/" data-lang="en">English</a><a href="zh-cn/" data-lang="zh-cn">简体中文</a><a href="zh-tw/" data-lang="zh-tw">繁體中文</a><a href="yue/" data-lang="yue">粵語</a><a href="ja/" data-lang="ja">日本語</a><a href="fr/" data-lang="fr">Français</a><a href="de/" data-lang="de">Deutsch</a><a href="es/" data-lang="es">Español</a><a href="ar/" data-lang="ar">العربية</a><a href="he/" data-lang="he">עברית</a><a href="ug/" data-lang="ug">ئۇيغۇرچە</a></p>
<p style="font-size:13px;color:#526173">Routing order: ① your saved choice &nbsp;② your browser/device language &nbsp;③ VPN detected → 简体中文 &nbsp;④ IP country (FR→fr, DE/AT→de, CN→简体, HK/MO→粵語, TW→繁體, JP→ja, ES + South America (except Brazil)→es, Israel→he, MENA Arab countries→ar) &nbsp;⑤ English &nbsp;·&nbsp; Uyghur (ئۇيغۇرچە) is manual-only, never auto-selected</p>
<script>
(function(){
 function go(l){location.replace(l+'/');}
 document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){localStorage.setItem('grh-lang',a.dataset.lang);});});
 // 1) Saved manual choice wins.
 var saved=localStorage.getItem('grh-lang'); if(saved){go(saved);return;}
 // 2) Browser/device system language: first listed language that we offer wins, IP layer is skipped.
 function sysLang(l){l=(l||'').toLowerCase(); if(!l)return null;
   if(l.startsWith('yue'))return 'yue';
   if(l==='zh-cn'||l==='zh-sg'||l==='zh-my'||l.startsWith('zh-hans'))return 'zh-cn';
   if(l==='zh-hk'||l==='zh-mo')return 'yue';
   if(l==='zh-tw'||l.startsWith('zh-hant'))return 'zh-tw';
   if(l==='zh')return 'zh-cn';
   if(l.startsWith('ja'))return 'ja'; if(l.startsWith('fr'))return 'fr';
   if(l.startsWith('de'))return 'de'; if(l.startsWith('es'))return 'es';
   if(l.startsWith('ar'))return 'ar'; if(l.startsWith('he')||l.startsWith('iw'))return 'he';
   if(l.startsWith('en'))return 'en'; return null;} // note: 'ug' is deliberately absent — Uyghur is manual-only
 var langs=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language];
 for(var i=0;i<langs.length;i++){var m=sysLang(langs[i]); if(m){go(m);return;}}
 // 3) VPN check (before IP-country routing): a flagged VPN/proxy/Tor exit, or a China timezone
 //    combined with a non-China exit IP, routes to Simplified Chinese.
 // 4) Otherwise route by IP country; 5) default English.
 var MAP={FR:'fr',DE:'de',AT:'de',CN:'zh-cn',HK:'yue',MO:'yue',TW:'zh-tw',JP:'ja',IL:'he',
   ES:'es',AR:'es',BO:'es',CL:'es',CO:'es',EC:'es',GF:'es',GY:'es',PY:'es',PE:'es',SR:'es',UY:'es',VE:'es',
   SA:'ar',AE:'ar',QA:'ar',KW:'ar',OM:'ar',BH:'ar',IQ:'ar',JO:'ar',LB:'ar',SY:'ar',YE:'ar',EG:'ar',LY:'ar',TN:'ar',DZ:'ar',MA:'ar',MR:'ar',SD:'ar',SO:'ar',DJ:'ar',KM:'ar',TD:'ar',PS:'ar'};
 var done=false; function once(f){if(!done){done=true;f();}}
 var t=setTimeout(function(){once(function(){go('en');});},4000);
 function byCountry(cc){go(MAP[cc]||'en');}
 function tzSuspect(cc){try{var tz=Intl.DateTimeFormat().resolvedOptions().timeZone;
   return tz==='Asia/Shanghai'&&cc&&['CN','HK','MO','TW'].indexOf(cc)<0;}catch(e){return false;}}
 fetch('https://ipwho.is/').then(function(r){return r.json();}).then(function(d){
   var cc=d.country_code||''; var sec=d.security||{};
   if(sec.vpn||sec.proxy||sec.tor||tzSuspect(cc)){once(function(){clearTimeout(t);go('zh-cn');});}
   else{once(function(){clearTimeout(t);byCountry(cc);});}
 }).catch(function(){
   fetch('https://ipapi.co/json/').then(function(r){return r.json();}).then(function(d){
     var cc=d.country_code||'';
     if(tzSuspect(cc)){once(function(){clearTimeout(t);go('zh-cn');});}
     else{once(function(){clearTimeout(t);byCountry(cc);});}
   }).catch(function(){once(function(){clearTimeout(t);go('en');});});
 });
})();
</script><noscript><p>Please choose a language above.</p></noscript></body></html>"""

LOCALES = {}
LOCALES["en"] = {
 "title":"Generalized Riemann Hypothesis (GRH) — One-Page Proof Diagram",
 "desc":"Riemann hypothesis proof in readable natural language: a one-page diagram of the full GRH proof, every part linked to the source proof section.",
 "sub":"Rebuilt from sdyy1990/riemann-hypothesis (natural-language proof §§1–7) · upstream formalization: lsernau/grh-lean @ 72fead10 · arrows = logical dependence, read top to bottom",
 "warn":"<b>Correctness boundary:</b> this diagram presents the proof chain <b>as claimed by the upstream repository</b>; it is not an independent verification. The upstream repo states its natural-language text is LLM-generated, <b>not reviewed by a human mathematician, with no guarantee</b>; it states the only rigorously checked part is the underlying Lean 4 code passing the Lean kernel (only propext, Classical.choice, Quot.sound; no sorry), with con-leche replay and 803-file from-source build records. Do not treat this page alone as proof that GRH is settled in the peer-reviewed sense.",
 "src":"Read this section in the original proof",
 "steps":[
  ("s1","Goal & first reduction: critical line ⇐ right half-plane non-vanishing",
   '<div class="dual"><div class="box known"><h3>Theorem 1.1 · Dirichlet GRH</h3><p>For every N≥1 and every character χ mod N, every zero of L(s,χ) in 0&lt;Re s&lt;1 has Re s = 1/2.</p><h3>Theorem 1.2 · Riemann RH</h3><p>ζ(s)=0, s≠1, s≠−2n ⟹ Re s = 1/2.</p></div><div class="box known"><h3>Proposition 1.3 · Functional equation</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0, so non-vanishing for both Re s&gt;1/2 and Re(1−s)&gt;1/2 squeezes Re s = 1/2. ζ is the L-function of the trivial character mod 1.</p><div class="formula">Suffices to prove ★: Re s &gt; 1/2, (χ≠1 or s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","Analytic reduction (§2): zeros ⟹ a one-sided bound on a prime remainder",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · Thm 2.1</h3><p>λ<sub>d,q</sub>(n)=Λ(n)(1−χ<sub>K</sub>(n))·1<sub>n≡1(q)</sub>; R<sub>q</sub> is the weighted prime-power remainder. The Laplace transform of R<sub>q</sub> has at most simple poles whose residues are differences of zero-orders of the entire L-functions E<sub>ψ</sub> and E<sub>ψχ<sub>K</sub></sub>.</p></div><div class="box build"><h3>2.2 Twist separation + Landau · Lemma 2.2</h3><p>A large-sieve zero-density estimate lets one choose d so that all twists E<sub>χχ<sub>K</sub></sub> are zero-free in the rectangle — residues become ≥0 with <b>no prior “no real zero” assumption</b>. Landau’s one-sided lemma then turns a one-sided bound into holomorphicity.</p></div><div class="box build"><h3>2.4–2.5 Baseline decay · Thm 2.5</h3><p>|R<sub>q</sub>(e<sup>v</sup>)−R<sub>q</sub>(e<sup>u</sup>)|≤26(v−u) and |R<sub>q</sub>(y)|≤(log y)<sup>−B</sup> for every B — only logarithmic, <b>not enough</b>; a power saving is needed.</p></div></div><div class="box mid"><p><b>Theorem 2.3 · One-sided criterion:</b> if R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> eventually for <b>every</b> prime d≡d₀ (mod q₀), then L(ρ,ψ)≠0 for Re ρ&gt;β. So everything reduces to proving R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>.</p></div>'),
  ("s3","The arena (§3): admissible data over a cyclotomic CM field",
   '<div class="tri"><div class="box build"><h3>3.1 Parameters & scales · Thm 3.1</h3><div class="formula">18480∣q₀, d≡7 (mod 8), K=ℚ(√−d), E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x, x<sup>10⁶</sup>≤x₁, x₁<sup>10⁶</sup>≤b, a=xb<br>m∈[√x,2√x], r∈[x⁵,3x⁵], M=p₀p₁∈[b²⁰,b²²]</div><p>Behrend’s spherical construction gives the sparse set Φ<sub>b</sub>; Siegel–Walfisz window primes + class-group pigeonhole give the levels M and N.</p></div><div class="box known"><h3>Spaces, group, and where R hides · §4.1</h3><p>Source V<sub>X</sub>, ramified V<sub>X</sub><sup>ram</sup>, integral V<sub>X</sub><sup>int</sup>; target V<sub>Y</sub>, d<sub>T</sub>=dim V<sub>Y</sub>; G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>; normalized Poincaré maps 𝒫<sub>s</sub>.</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ], ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 Twisted-lattice product formula</h3><p>Colength calculus + Hadamard/Fischer bounds give, for any completed basis (y,z):</p><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>Error scales: ℰ=fa log³b, ℒ=fa log⁴b.</p></div></div>'),
  ("s5","The three pillars (§§5–7)",
   '<div class="tri"><div class="box build"><h3>Theorem A · §5 — Spanning (upper bound)</h3><p>Integral forms with ‖Θ₁(𝒫<sub>s</sub>φ)‖² ≤ exp(ℳ − m·rem + ℒ) span V<sub>X</sub><sup>ram</sup>; ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ. Via CM formal-group derivative divisibility (gains γ<sub>ℓ</sub>), the iterated seesaw identity (gains cancel exactly), elementary divisors of scaled Hecke operators, and Archimedean size.</p></div><div class="box build"><h3>Theorem B · §6 — Coverage</h3><p>d<sub>T</sub>&gt;0 and some S⊂G has |S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) while covering ≥ (1 − 4/b²)d<sub>T</sub> dimensions. Via multiplicity equality, large spectral gap + Bessel packing, Petersson unfolding, the Kloosterman/Poisson large sieve, near-isometry and Wolsey greedy covering (2/b² greedy + 2/b² restriction to ram).</p></div><div class="box build"><h3>Theorem C · §7 — Lower bound</h3><p>Independent y with n ≥ (1−4/b²)d<sub>T</sub>, cov(y)≤c, ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ. Via Siegel–Weil exchange + chain-determinant factorization, comparison operators U<sub>ϑ</sub> killing false lifts and injecting −dir, Galois trace splitting, the Ribet/Taylor–Wiles denominator bridge (Thm 7.4) and Selmer descent + Kisin modules giving a regular twist family (Thm 7.5).</p></div></div>'),
  ("s4","The squeeze (§4.3): the huge height ℳ cancels identically",
   '<div class="box build"><div class="formula">A+B basis: cov(y) ≤ n(ℳ − m·rem + ℒ), ind(y) ≤ d<sub>T</sub>I₀, I₀=10 log(1+2b²)ℰ<br>C: d<sub>T</sub>(ℳ−3ℒ) ≤ n(ℳ+ℒ) − n(m·rem) + 2d<sub>T</sub>I₀ ⟹ d<sub>T</sub>ℳ cancels</div><p style="text-align:center"><b>Theorem 4.2 · Master inequality (*): m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","Recovering the remainder (§4.3): power saving",
   '<div class="box build"><h3>Theorem 4.3 · One-sided prime remainder bound</h3><p>With δ=min(1/200, ε/7) and B≥24/δ in Thm 2.5, the terms at x₁ are ≤x<sup>−2</sup>; Prop 4.1 + (*) give at integers R<sub>q₀</sub>(x) ≤ C x<sup>−1/2+6δ</sup>, and Lipschitz slow variation extends it to real y:</p><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b> for all large y (one-sided — all Thm 2.3 needs)</div></div>'),
  ("s1","Final closure (§§4.3 + 1.2)",
   '<div class="box build"><p>Modulus upgrade q₀=18480q, d₀=q₀/2−1: Thm 4.3 gives R<sub>q₀</sub>(y)≤y<sup>β−1</sup> for every d≡d₀ (mod q₀) ⟹ Thm 2.3 gives L(ρ,χ̃)≠0 ⟹ Euler factors give L(ρ,χ)≠0, i.e. ★. Then Proposition 1.3 closes both theorems.</p></div>'),
 ],
 "final_t":"Final goal · Theorem 1.1 Dirichlet GRH + Theorem 1.2 Riemann RH",
 "final":"★ + Proposition 1.3 (functional-equation squeeze) ⟹ every critical-strip zero satisfies Re s = 1/2, including the RH for ζ(s).",
 "foot":"Sources & verification: theorem numbers, formulas and constants checked against sdyy1990/riemann-hypothesis, GRH_Proof_EN.md / GRH_Proof_ZH.md §§1–7 and its README; upstream lsernau/grh-lean @ 72fead102f663d5c7a407964a13dc0cf9d977207. Common traps avoided: the master inequality is m·rem (not mS); coverage is (1−4/b²); Theorem 4.3 is one-sided only. This page’s layout and text are an original hand-written reconstruction.",
}
LOCALES["zh-cn"] = {
 "title":"广义黎曼猜想（GRH）· 一图流证明图",
 "desc":"黎曼猜想证明的自然语言可读版：一张图看完广义黎曼猜想证明全流程，每一部分都链接到原证明对应文段。",
 "sub":"依 sdyy1990/riemann-hypothesis（自然语言证明 §§1–7）重构 · 上游形式化：lsernau/grh-lean @ 72fead10 · 箭头 = 逻辑依赖，自上而下读完即全链",
 "warn":"<b>正确性边界（必读）：</b>本图忠实呈现<b>该仓库所声称的证明链</b>，不等于独立复核。仓库自带声明：自然语言文本由 LLM 生成、<b>未经人类数学家审校、不作任何保证</b>；仓库称唯一经严格检验的是底层 Lean 4 代码通过 Lean 内核（仅用 propext、Classical.choice、Quot.sound 三公理，无 sorry）——含独立 con-leche 重放与 803 文件从源码构建两条记录。传统同行评审意义上的「已证明」状态，请勿仅凭本图断言。",
 "src":"在原证明中阅读这一节",
 "steps":[
  ("s1","目标与第一次归约：临界线 ⟸ 右半平面非零",
   '<div class="dual"><div class="box known"><h3>定理 1.1 · Dirichlet GRH</h3><p>∀ N≥1、∀ 模 N 特征 χ：L(s,χ) 在 0&lt;Re s&lt;1 内的零点必有 Re s = 1/2；本原 χ 同。</p><h3>定理 1.2 · Riemann RH</h3><p>ζ(s)=0、s≠1、s≠−2n ⟹ Re s = 1/2。</p></div><div class="box known"><h3>命题 1.3 · 函数方程归约</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0；Re s 与 Re(1−s) 两侧非零夹逼 Re s = 1/2。ζ 是模 1 平凡特征的 L 函数。</p><div class="formula">只需证 ★：Re s &gt; 1/2，(χ≠1 或 s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","解析归约（§2）：零点问题 ⟹ 素数余项的单侧上界",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · 定理 2.1</h3><p>λ<sub>d,q</sub>(n)=Λ(n)(1−χ<sub>K</sub>(n))·1<sub>n≡1(q)</sub>；R<sub>q</sub> 为加权素数幂余项。其 Laplace 变换至多单极点，留数是整 L 函数 E<sub>ψ</sub> 与 E<sub>ψχ<sub>K</sub></sub> 的零点阶数之差。</p></div><div class="box build"><h3>2.2 扭转分离 + Landau · 引理 2.2</h3><p>大筛零点密度可选 d 使全部扭转 E<sub>χχ<sub>K</sub></sub> 在矩形内非零，留数自动 ≥0，<b>免除「无实零点」先验假设</b>；单侧 Landau 引理把单侧界变成全纯性。</p></div><div class="box build"><h3>2.4–2.5 底线衰减 · 定理 2.5</h3><p>|R<sub>q</sub>(e<sup>v</sup>)−R<sub>q</sub>(e<sup>u</sup>)|≤26(v−u)，且 ∀B：|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup>——只是对数衰减，<b>不够</b>，必须升级为幂节省。</p></div></div><div class="box mid"><p><b>定理 2.3 · 单侧判准：</b>若对每个 d≡d₀ (mod q₀) 最终都有 R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup>，则 L(ρ,ψ)≠0（Re ρ&gt;β）。全案归结为证 R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>。</p></div>'),
  ("s3","竞技场（§3）：分圆 CM 域上的容许数据",
   '<div class="tri"><div class="box build"><h3>3.1 参数与尺度 · 定理 3.1</h3><div class="formula">18480∣q₀，d≡7 (mod 8)，K=ℚ(√−d)，E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x，x<sup>10⁶</sup>≤x₁，x₁<sup>10⁶</sup>≤b，a=xb<br>m∈[√x,2√x]，r∈[x⁵,3x⁵]，M=p₀p₁∈[b²⁰,b²²]</div><p>Behrend 球面构造给出稀疏集 Φ<sub>b</sub>；Siegel–Walfisz 窗口素数 + 类群抽屉给出级 M 与 N。</p></div><div class="box known"><h3>空间、群与余项的藏身处 · §4.1</h3><p>源 V<sub>X</sub>、分歧 V<sub>X</sub><sup>ram</sup>、处处整 V<sub>X</sub><sup>int</sup>；目标 V<sub>Y</sub>，d<sub>T</sub>=dim V<sub>Y</sub>；G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>；归一化 Poincaré 映射 𝒫<sub>s</sub>。</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ]，ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 扭转格乘积公式</h3><p>余长微积分 + Hadamard/Fischer 界，对任意补全基 (y,z)：</p><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>误差尺度：ℰ=fa log³b，ℒ=fa log⁴b。</p></div></div>'),
  ("s5","三大支柱（§§5–7）",
   '<div class="tri"><div class="box build"><h3>定理 A · §5 — 张成（上界）</h3><p>满足 ‖Θ₁(𝒫<sub>s</sub>φ)‖² ≤ exp(ℳ − m·rem + ℒ) 的整形式张成 V<sub>X</sub><sup>ram</sup>；ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ。机制：CM 形式群导数整除（增益 γ<sub>ℓ</sub>）、迭代跷跷板恒等式（增益精确抵消）、缩放 Hecke 算子初等因子、阿基米德尺寸。</p></div><div class="box build"><h3>定理 B · §6 — 覆盖</h3><p>d<sub>T</sub>&gt;0，且 ∃S⊂G：|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²)，覆盖 ≥ (1 − 4/b²)d<sub>T</sub>。机制：重数相等、大谱隙 + Bessel 填充、Petersson 展开、Kloosterman/Poisson 大筛、近等距 + Wolsey 贪心（2/b² 贪心 + 2/b² 限至 ram）。</p></div><div class="box build"><h3>定理 C · §7 — 下界</h3><p>线性无关 y，n ≥ (1−4/b²)d<sub>T</sub>，cov(y)≤c、ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ。机制：Siegel–Weil 交换 + 链行列式分解、比较算子 U<sub>ϑ</sub> 消伪提升并注入 −dir、Galois 迹分裂、Ribet/Taylor–Wiles 分母桥（定理 7.4）、Selmer 下降 + Kisin 模给出正则扭转族（定理 7.5）。</p></div></div>'),
  ("s4","夹逼与对消（§4.3）：主高度 ℳ 精确消失",
   '<div class="box build"><div class="formula">A+B 选基：cov(y) ≤ n(ℳ − m·rem + ℒ)，ind(y) ≤ d<sub>T</sub>I₀，I₀=10 log(1+2b²)ℰ<br>代入 C：d<sub>T</sub>(ℳ−3ℒ) ≤ n(ℳ+ℒ) − n(m·rem) + 2d<sub>T</sub>I₀ ⟹ d<sub>T</sub>ℳ 对消</div><p style="text-align:center"><b>定理 4.2 · 主不等式 (*)：m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","回收余项（§4.3）：幂节省",
   '<div class="box build"><h3>定理 4.3 · 单侧素数余项界</h3><p>取 δ=min(1/200, ε/7)，定理 2.5 取 B≥24/δ 使 x₁ 处余项 ≤x<sup>−2</sup>；命题 4.1 分解 + (*) 得整数点 R<sub>q₀</sub>(x) ≤ C x<sup>−1/2+6δ</sup>，再用 Lipschitz 缓变性延至实变量：</p><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b>（y 充分大；单侧上界——判准 2.3 只需单侧）</div></div>'),
  ("s1","最终闭合（§§4.3 + 1.2）",
   '<div class="box build"><p>模升级 q₀=18480q、d₀=q₀/2−1：对每个 d≡d₀ (mod q₀)，定理 4.3 给 R<sub>q₀</sub>(y)≤y<sup>β−1</sup> ⟹ 定理 2.3 给 L(ρ,χ̃)≠0 ⟹ Euler 因子逐个非零 ⟹ L(ρ,χ)≠0，即 ★。最后命题 1.3 闭合两大定理。</p></div>'),
 ],
 "final_t":"最终目标 · 定理 1.1 Dirichlet GRH ＋ 定理 1.2 Riemann RH",
 "final":"★ ＋ 命题 1.3（函数方程夹逼）⟹ 一切临界带零点满足 Re s = 1/2，包含 ζ(s) 的 RH。",
 "foot":"出处与查证：定理编号、公式与常数均按 sdyy1990/riemann-hypothesis 的 GRH_Proof_ZH.md §§1–7 与 README 核对；上游 lsernau/grh-lean 固定提交 72fead102f663d5c7a407964a13dc0cf9d977207。易错点已校正：主不等式是 m·rem（非 mS）；覆盖是 (1−4/b²)；定理 4.3 只给单侧上界。本图版式与文字为原创手写重构。",
}

# zh-tw: concise Traditional-Chinese version (same structure and formulas)
LOCALES["zh-tw"] = {
 "title":"廣義黎曼猜想（GRH）· 一圖流證明圖",
 "desc":"黎曼猜想證明的自然語言可讀版：一張圖看完廣義黎曼猜想證明全流程，每一部分都連結到原證明對應文段。",
 "sub":"依 sdyy1990/riemann-hypothesis（自然語言證明 §§1–7）重構 · 上游形式化：lsernau/grh-lean @ 72fead10 · 箭頭 = 邏輯依賴，自上而下讀完即全鏈",
 "warn":"<b>正確性邊界（必讀）：</b>本圖忠實呈現<b>該倉庫所聲稱的證明鏈</b>，不等於獨立複核。倉庫自帶聲明：自然語言文本由 LLM 生成、<b>未經人類數學家審校、不作任何保證</b>；倉庫稱唯一經嚴格檢驗的是底層 Lean 4 代碼通過 Lean 內核（僅用 propext、Classical.choice、Quot.sound 三公理，無 sorry），含 con-leche 重放與 803 檔案從源碼構建記錄。傳統同行評審意義上的「已證明」，請勿僅憑本圖斷言。",
 "src":"在原證明中閱讀這一節",
 "steps":[
  ("s1","目標與第一次歸約：臨界線 ⟸ 右半平面非零",
   '<div class="dual"><div class="box known"><h3>定理 1.1 · Dirichlet GRH</h3><p>∀ N≥1、∀ 模 N 特徵 χ：L(s,χ) 在 0&lt;Re s&lt;1 內的零點必有 Re s = 1/2。</p><h3>定理 1.2 · Riemann RH</h3><p>ζ(s)=0、s≠1、s≠−2n ⟹ Re s = 1/2。</p></div><div class="box known"><h3>命題 1.3 · 函數方程歸約</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0；兩側非零夾逼 Re s = 1/2。ζ 是模 1 平凡特徵的 L 函數。</p><div class="formula">只需證 ★：Re s &gt; 1/2，(χ≠1 或 s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","解析歸約（§2）：零點問題 ⟹ 素數餘項的單側上界",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · 定理 2.1</h3><p>R<sub>q</sub> 為加權素數冪餘項；其 Laplace 變換至多單極點，留數是整 L 函數 E<sub>ψ</sub> 與 E<sub>ψχ<sub>K</sub></sub> 的零點階數之差。</p></div><div class="box build"><h3>2.2 扭轉分離 + Landau · 引理 2.2</h3><p>大篩零點密度可選 d 使全部扭轉在矩形內非零，留數自動 ≥0，<b>免除「無實零點」先驗假設</b>；單側 Landau 引理把單側界變成全純性。</p></div><div class="box build"><h3>2.4–2.5 底線衰減 · 定理 2.5</h3><p>∀B：|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup>——只是對數衰減，<b>不夠</b>，必須升級為冪節省。</p></div></div><div class="box mid"><p><b>定理 2.3 · 單側判準：</b>若對每個 d≡d₀ (mod q₀) 最終都有 R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup>，則 L(ρ,ψ)≠0。全案歸結為證 R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>。</p></div>'),
  ("s3","競技場（§3）：分圓 CM 域上的容許數據",
   '<div class="tri"><div class="box build"><h3>3.1 參數與尺度 · 定理 3.1</h3><div class="formula">18480∣q₀，d≡7 (mod 8)，K=ℚ(√−d)，E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x，x<sup>10⁶</sup>≤x₁，x₁<sup>10⁶</sup>≤b，a=xb<br>m∈[√x,2√x]，r∈[x⁵,3x⁵]，M=p₀p₁∈[b²⁰,b²²]</div><p>Behrend 球面構造給出稀疏集 Φ<sub>b</sub>；Siegel–Walfisz 窗口素數 + 類群抽屜給出級 M 與 N。</p></div><div class="box known"><h3>空間、群與餘項 · §4.1</h3><p>目標 V<sub>Y</sub>，d<sub>T</sub>=dim V<sub>Y</sub>；G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>；Poincaré 映射 𝒫<sub>s</sub>。</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ]，ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 扭轉格乘積公式</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>誤差尺度：ℰ=fa log³b，ℒ=fa log⁴b。</p></div></div>'),
  ("s5","三大支柱（§§5–7）",
   '<div class="tri"><div class="box build"><h3>定理 A · §5 — 張成（上界）</h3><p>短整形式張成 V<sub>X</sub><sup>ram</sup>，ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ。機制：形式群導數整除、迭代蹺蹺板恆等式、初等因子、阿基米德尺寸。</p></div><div class="box build"><h3>定理 B · §6 — 覆蓋</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²)，覆蓋 ≥ (1 − 4/b²)d<sub>T</sub>。機制：重數相等、大譜隙、Petersson 展開、大篩、近等距 + Wolsey 貪心。</p></div><div class="box build"><h3>定理 C · §7 — 下界</h3><p>n ≥ (1−4/b²)d<sub>T</sub>，cov(y)≤c、ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ。機制：鏈行列式分解、比較算子 U<sub>ϑ</sub>、Galois 跡分裂、Taylor–Wiles 分母橋、Selmer 下降 + Kisin 模。</p></div></div>'),
  ("s4","夾逼與對消（§4.3）：主高度 ℳ 精確消失",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ)，ind(y) ≤ d<sub>T</sub>I₀ ⟹ 代入 C 後 d<sub>T</sub>ℳ 對消</div><p style="text-align:center"><b>定理 4.2 · 主不等式 (*)：m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","回收餘項（§4.3）：冪節省",
   '<div class="box build"><h3>定理 4.3 · 單側素數餘項界</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b>（y 充分大；單側上界——判準 2.3 只需單側）</div><p>取 δ=min(1/200, ε/7)、B≥24/δ，整數點界 C x<sup>−1/2+6δ</sup> 再以 Lipschitz 緩變性延至實變量。</p></div>'),
  ("s1","最終閉合（§§4.3 + 1.2）",
   '<div class="box build"><p>模升級 q₀=18480q、d₀=q₀/2−1 ⟹ 定理 2.3 給 L(ρ,χ̃)≠0 ⟹ Euler 因子 ⟹ L(ρ,χ)≠0，即 ★；命題 1.3 閉合兩大定理。</p></div>'),
 ],
 "final_t":"最終目標 · 定理 1.1 Dirichlet GRH ＋ 定理 1.2 Riemann RH",
 "final":"★ ＋ 命題 1.3 ⟹ 一切臨界帶零點滿足 Re s = 1/2，包含 ζ(s) 的 RH。",
 "foot":"出處：定理編號、公式與常數按 sdyy1990/riemann-hypothesis 的 GRH_Proof_ZH.md §§1–7 核對；上游 lsernau/grh-lean @ 72fead10。易錯點：主不等式是 m·rem（非 mS）；覆蓋是 (1−4/b²)。本圖為原創手寫重構。",
}
LOCALES["ja"] = {
 "title":"一般化リーマン予想（GRH）· 一枚証明図",
 "desc":"リーマン予想の証明を自然言語で読める形に：一枚で GRH 証明全体をたどり、各部が原証明の対応節へリンク。",
 "sub":"sdyy1990/riemann-hypothesis（自然言語証明 §§1–7）に基づく再構成 · 上流形式化：lsernau/grh-lean @ 72fead10 · 矢印＝論理的依存、上から下へ",
 "warn":"<b>正しさの境界（必読）：</b>本図は<b>上流リポジトリが主張する証明の連鎖</b>を忠実に示すもので、独立した検証ではありません。上流は、自然言語テキストは LLM 生成で<b>人間の数学者の査読を受けておらず保証もない</b>こと、厳密に確認されたのは Lean 4 コードがカーネルを通ること（公理は propext、Classical.choice、Quot.sound のみ、sorry なし）だけだと明記しています。同査読の意味で「証明済み」と本図だけで断言しないでください。",
 "src":"原証明のこの節を読む",
 "steps":[
  ("s1","目標と最初の帰着：臨界線 ⇐ 右半平面での非零",
   '<div class="dual"><div class="box known"><h3>定理 1.1 · Dirichlet GRH</h3><p>任意の N≥1 と指標 χ mod N に対し、L(s,χ) の 0&lt;Re s&lt;1 での零点は Re s = 1/2。</p><h3>定理 1.2 · Riemann RH</h3><p>ζ(s)=0、s≠1、s≠−2n ⟹ Re s = 1/2。</p></div><div class="box known"><h3>命題 1.3 · 関数等式</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0。両側の非零で Re s = 1/2 に挟む。ζ は mod 1 の自明指標の L 関数。</p><div class="formula">示すべきは ★：Re s &gt; 1/2、(χ≠1 または s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","解析的帰着（§2）：零点 ⟹ 素数剰余の片側上界",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · 定理 2.1</h3><p>重み付き素数冪剰余 R<sub>q</sub> の Laplace 変換は高々単純極を持ち、留数は整 L 関数 E<sub>ψ</sub> と E<sub>ψχ<sub>K</sub></sub> の零点位数の差。</p></div><div class="box build"><h3>2.2 ねじれ分離＋Landau · 補題 2.2</h3><p>大篩の零点密度で d を選び、全てのねじれを矩形内で非零にでき、留数 ≥0 が<b>「実零点なし」の事前仮定なし</b>に得られる。片側 Landau 補題が片側界を正則性に変える。</p></div><div class="box build"><h3>2.4–2.5 下限の減衰 · 定理 2.5</h3><p>任意の B で |R<sub>q</sub>(y)|≤(log y)<sup>−B</sup>——対数減衰のみで<b>不十分</b>。冪の節約が必要。</p></div></div><div class="box mid"><p><b>定理 2.3 · 片側判定法：</b>全ての d≡d₀ (mod q₀) に対し最終的に R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> なら L(ρ,ψ)≠0。課題は R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup> の証明に帰着。</p></div>'),
  ("s3","舞台（§3）：円分 CM 体上の許容データ",
   '<div class="tri"><div class="box build"><h3>3.1 パラメータとスケール · 定理 3.1</h3><div class="formula">18480∣q₀、d≡7 (mod 8)、K=ℚ(√−d)、E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x、x<sup>10⁶</sup>≤x₁、x₁<sup>10⁶</sup>≤b、a=xb<br>m∈[√x,2√x]、r∈[x⁵,3x⁵]、M=p₀p₁∈[b²⁰,b²²]</div><p>Behrend の球面構成が疎な集合 Φ<sub>b</sub> を、Siegel–Walfisz の窓素数＋類群の鳩の巣がレベル M, N を与える。</p></div><div class="box known"><h3>空間・群・剰余の在り処 · §4.1</h3><p>目標 V<sub>Y</sub>、d<sub>T</sub>=dim V<sub>Y</sub>；G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>；Poincaré 写像 𝒫<sub>s</sub>。</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ]、ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 ねじれ格子の積公式</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>誤差スケール：ℰ=fa log³b、ℒ=fa log⁴b。</p></div></div>'),
  ("s5","三つの柱（§§5–7）",
   '<div class="tri"><div class="box build"><h3>定理 A · §5 — 張る（上界）</h3><p>短い整形式が V<sub>X</sub><sup>ram</sup> を張り、ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ。機構：形式群の微分整除、反復シーソー恒等式、初等因子、アルキメデス的サイズ。</p></div><div class="box build"><h3>定理 B · §6 — 被覆</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) で (1 − 4/b²)d<sub>T</sub> 以上を被覆。機構：重複度の一致、大スペクトル間隙、Petersson 展開、大篩、近等長＋Wolsey 貪欲。</p></div><div class="box build"><h3>定理 C · §7 — 下界</h3><p>n ≥ (1−4/b²)d<sub>T</sub>、cov(y)≤c、ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ。機構：鎖行列式分解、比較作用素 U<sub>ϑ</sub>、Galois 跡分裂、Taylor–Wiles 分母橋、Selmer 下降＋Kisin 加群。</p></div></div>'),
  ("s4","挟み撃ちと相殺（§4.3）：主高さ ℳ がちょうど消える",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ)、ind(y) ≤ d<sub>T</sub>I₀ ⟹ C に代入すると d<sub>T</sub>ℳ が相殺</div><p style="text-align:center"><b>定理 4.2 · 主不等式 (*)：m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","剰余の回収（§4.3）：冪の節約",
   '<div class="box build"><h3>定理 4.3 · 片側素数剰余界</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b>（大きな y；片側で十分——判定法 2.3 は片側のみ要求）</div><p>δ=min(1/200, ε/7)、B≥24/δ とし、整数点の界を Lipschitz 緩変性で実変数へ。</p></div>'),
  ("s1","最終閉合（§§4.3 + 1.2）",
   '<div class="box build"><p>法の格上げ q₀=18480q、d₀=q₀/2−1 ⟹ 定理 2.3 で L(ρ,χ̃)≠0 ⟹ Euler 因子 ⟹ L(ρ,χ)≠0、すなわち ★。命題 1.3 で両定理が閉じる。</p></div>'),
 ],
 "final_t":"最終目標 · 定理 1.1 Dirichlet GRH ＋ 定理 1.2 Riemann RH",
 "final":"★ ＋ 命題 1.3 ⟹ 臨界帯の零点はすべて Re s = 1/2、ζ(s) の RH を含む。",
 "foot":"出典：定理番号・公式・定数は sdyy1990/riemann-hypothesis の GRH_Proof_EN.md §§1–7 と照合。上流 lsernau/grh-lean @ 72fead10。注意点：主不等式は m·rem（mS ではない）；被覆は (1−4/b²)。本図は手書きの再構成。",
}
LOCALES["fr"] = {
 "title":"Hypothèse de Riemann généralisée (GRH) — Schéma de preuve en une page",
 "desc":"La preuve de l’hypothèse de Riemann en langage naturel lisible : tout le schéma de la preuve de la GRH sur une page, chaque partie liée à la section correspondante de la preuve originale.",
 "sub":"Reconstruit d’après sdyy1990/riemann-hypothesis (preuve en langage naturel, §§1–7) · formalisation en amont : lsernau/grh-lean @ 72fead10 · flèches = dépendance logique, de haut en bas",
 "warn":"<b>Limite de validité :</b> ce schéma présente la chaîne de preuve <b>telle que le dépôt en amont la revendique</b> ; ce n’est pas une vérification indépendante. Le dépôt précise que son texte en langage naturel a été généré par un LLM, <b>sans relecture par un mathématicien humain et sans garantie</b> ; seule la partie formelle Lean 4 aurait passé le noyau Lean (trois axiomes standard seulement, aucun sorry), avec rejeu con-leche et reconstruction complète des 803 fichiers. Ne concluez pas, sur cette seule page, que la GRH est établie au sens de l’évaluation par les pairs.",
 "src":"Lire cette section dans la preuve originale",
 "steps":[
  ("s1","Objectif et première réduction : ligne critique ⇐ non-annulation à droite",
   '<div class="dual"><div class="box known"><h3>Théorème 1.1 · GRH de Dirichlet</h3><p>Pour tout N≥1 et tout caractère χ mod N, tout zéro de L(s,χ) dans 0&lt;Re s&lt;1 vérifie Re s = 1/2.</p><h3>Théorème 1.2 · HR de Riemann</h3><p>ζ(s)=0, s≠1, s≠−2n ⟹ Re s = 1/2.</p></div><div class="box known"><h3>Proposition 1.3 · Équation fonctionnelle</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0 ; la non-annulation des deux côtés force Re s = 1/2. ζ est la fonction L du caractère trivial mod 1.</p><div class="formula">Il suffit de prouver ★ : Re s &gt; 1/2, (χ≠1 ou s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","Réduction analytique (§2) : les zéros ⟹ une borne unilatérale sur un reste premier",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · Thm 2.1</h3><p>La transformée de Laplace du reste pondéré R<sub>q</sub> a au plus des pôles simples, de résidus égaux aux différences d’ordres de zéros des fonctions entières E<sub>ψ</sub> et E<sub>ψχ<sub>K</sub></sub>.</p></div><div class="box build"><h3>2.2 Séparation des twists + Landau · Lemme 2.2</h3><p>Une estimation de densité de zéros (grand crible) permet de choisir d tel qu’aucun twist ne s’annule dans le rectangle : résidus ≥0 <b>sans hypothèse préalable « pas de zéro réel »</b>. Le lemme unilatéral de Landau convertit ensuite la borne en holomorphie.</p></div><div class="box build"><h3>2.4–2.5 Décroissance de base · Thm 2.5</h3><p>|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup> pour tout B — seulement logarithmique, <b>insuffisant</b> ; il faut un gain en puissance.</p></div></div><div class="box mid"><p><b>Théorème 2.3 · Critère unilatéral :</b> si R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> finalement pour <b>chaque</b> d≡d₀ (mod q₀), alors L(ρ,ψ)≠0 pour Re ρ&gt;β. Tout se réduit à R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>.</p></div>'),
  ("s3","L’arène (§3) : données admissibles sur un corps CM cyclotomique",
   '<div class="tri"><div class="box build"><h3>3.1 Paramètres et échelles · Thm 3.1</h3><div class="formula">18480∣q₀, d≡7 (mod 8), K=ℚ(√−d), E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x, x<sup>10⁶</sup>≤x₁, x₁<sup>10⁶</sup>≤b, a=xb<br>m∈[√x,2√x], r∈[x⁵,3x⁵], M=p₀p₁∈[b²⁰,b²²]</div><p>La construction sphérique de Behrend donne l’ensemble creux Φ<sub>b</sub> ; les premiers-fenêtres de Siegel–Walfisz et le tiroir des classes donnent les niveaux M et N.</p></div><div class="box known"><h3>Espaces, groupe, reste · §4.1</h3><p>Cible V<sub>Y</sub>, d<sub>T</sub>=dim V<sub>Y</sub> ; G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup> ; applications de Poincaré 𝒫<sub>s</sub>.</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ], ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 Formule du produit (réseau tordu)</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>Échelles d’erreur : ℰ=fa log³b, ℒ=fa log⁴b.</p></div></div>'),
  ("s5","Les trois piliers (§§5–7)",
   '<div class="tri"><div class="box build"><h3>Théorème A · §5 — Engendrement (borne sup.)</h3><p>Les formes entières courtes engendrent V<sub>X</sub><sup>ram</sup> ; ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ. Mécanismes : divisibilité des dérivées du groupe formel CM, identité balançoire itérée, diviseurs élémentaires, taille archimédienne.</p></div><div class="box build"><h3>Théorème B · §6 — Couverture</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) en couvrant ≥ (1 − 4/b²)d<sub>T</sub>. Mécanismes : égalité des multiplicités, grand trou spectral, dépliement de Petersson, grand crible, quasi-isométrie + glouton de Wolsey.</p></div><div class="box build"><h3>Théorème C · §7 — Borne inférieure</h3><p>n ≥ (1−4/b²)d<sub>T</sub>, cov(y)≤c, ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ. Mécanismes : factorisation du déterminant en chaîne, opérateurs de comparaison U<sub>ϑ</sub>, scission de trace galoisienne, pont de dénominateurs Ribet/Taylor–Wiles, descente de Selmer + modules de Kisin.</p></div></div>'),
  ("s4","L’étau (§4.3) : la hauteur ℳ s’annule exactement",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ), ind(y) ≤ d<sub>T</sub>I₀ ⟹ en injectant dans C, d<sub>T</sub>ℳ s’annule</div><p style="text-align:center"><b>Théorème 4.2 · Inégalité maîtresse (*) : m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","Récupération du reste (§4.3) : gain en puissance",
   '<div class="box build"><h3>Théorème 4.3 · Borne unilatérale du reste premier</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b> (y grand ; unilatéral — le critère 2.3 n’exige que cela)</div><p>δ=min(1/200, ε/7), B≥24/δ ; borne aux entiers puis extension aux réels par variation lente lipschitzienne.</p></div>'),
  ("s1","Clôture finale (§§4.3 + 1.2)",
   '<div class="box build"><p>Relèvement du module q₀=18480q, d₀=q₀/2−1 ⟹ le théorème 2.3 donne L(ρ,χ̃)≠0 ⟹ facteurs d’Euler ⟹ L(ρ,χ)≠0, c’est ★ ; la proposition 1.3 conclut.</p></div>'),
 ],
 "final_t":"Objectif final · Théorème 1.1 GRH de Dirichlet + Théorème 1.2 HR de Riemann",
 "final":"★ + Proposition 1.3 ⟹ tout zéro dans la bande critique vérifie Re s = 1/2, y compris l’HR pour ζ(s).",
 "foot":"Sources : numéros de théorèmes, formules et constantes vérifiés contre sdyy1990/riemann-hypothesis, GRH_Proof_EN.md §§1–7 ; amont lsernau/grh-lean @ 72fead10. Pièges évités : l’inégalité maîtresse est m·rem (non mS) ; la couverture est (1−4/b²). Page reconstruite à la main.",
}
LOCALES["de"] = {
 "title":"Verallgemeinerte Riemannsche Vermutung (GRH) — Beweisdiagramm auf einer Seite",
 "desc":"Der Beweis der Riemannschen Vermutung in lesbarer natürlicher Sprache: das gesamte GRH-Beweisdiagramm auf einer Seite, jeder Teil mit dem entsprechenden Abschnitt des Originalbeweises verlinkt.",
 "sub":"Rekonstruiert aus sdyy1990/riemann-hypothesis (natürlichsprachiger Beweis, §§1–7) · vorgelagerte Formalisierung: lsernau/grh-lean @ 72fead10 · Pfeile = logische Abhängigkeit, von oben nach unten",
 "warn":"<b>Gültigkeitsgrenze:</b> Dieses Diagramm stellt die Beweiskette so dar, <b>wie das vorgelagerte Repository sie behauptet</b>; es ist keine unabhängige Prüfung. Das Repository erklärt selbst, sein natürlichsprachiger Text sei LLM-generiert, <b>von keinem menschlichen Mathematiker geprüft und ohne Gewähr</b>; streng geprüft sei nur der Lean-4-Code, der den Lean-Kernel passiert (nur die drei Standardaxiome, kein sorry), mit con-leche-Replay und vollständigem Neubau aller 803 Dateien. Schließen Sie aus dieser Seite allein nicht, dass die GRH im Sinne der Fachbegutachtung als bewiesen gilt.",
 "src":"Diesen Abschnitt im Originalbeweis lesen",
 "steps":[
  ("s1","Ziel und erste Reduktion: kritische Gerade ⇐ Nichtnullsein rechts",
   '<div class="dual"><div class="box known"><h3>Satz 1.1 · Dirichlet-GRH</h3><p>Für jedes N≥1 und jeden Charakter χ mod N hat jede Nullstelle von L(s,χ) in 0&lt;Re s&lt;1 den Realteil 1/2.</p><h3>Satz 1.2 · Riemannsche Vermutung</h3><p>ζ(s)=0, s≠1, s≠−2n ⟹ Re s = 1/2.</p></div><div class="box known"><h3>Proposition 1.3 · Funktionalgleichung</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0; Nichtnullsein auf beiden Seiten zwingt Re s = 1/2. ζ ist die L-Funktion des trivialen Charakters mod 1.</p><div class="formula">Zu zeigen genügt ★: Re s &gt; 1/2, (χ≠1 oder s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","Analytische Reduktion (§2): Nullstellen ⟹ einseitige Schranke für einen Primzahlrest",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · Satz 2.1</h3><p>Die Laplace-Transformierte des gewichteten Primzahlpotenz-Rests R<sub>q</sub> hat höchstens einfache Pole; die Residuen sind Differenzen der Nullstellenordnungen der ganzen L-Funktionen E<sub>ψ</sub> und E<sub>ψχ<sub>K</sub></sub>.</p></div><div class="box build"><h3>2.2 Twist-Trennung + Landau · Lemma 2.2</h3><p>Eine Nullstellendichte-Abschätzung (großes Sieb) erlaubt die Wahl von d, sodass alle Twists im Rechteck nullstellenfrei sind: Residuen ≥0 <b>ohne vorherige Annahme „keine reelle Nullstelle“</b>. Landaus einseitiges Lemma macht aus der einseitigen Schranke Holomorphie.</p></div><div class="box build"><h3>2.4–2.5 Basisabfall · Satz 2.5</h3><p>|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup> für jedes B — nur logarithmisch, <b>nicht genug</b>; eine Potenzersparnis ist nötig.</p></div></div><div class="box mid"><p><b>Satz 2.3 · Einseitiges Kriterium:</b> Gilt R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> schließlich für <b>jedes</b> d≡d₀ (mod q₀), so ist L(ρ,ψ)≠0 für Re ρ&gt;β. Alles reduziert sich auf R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>.</p></div>'),
  ("s3","Die Arena (§3): zulässige Daten über einem zyklotomischen CM-Körper",
   '<div class="tri"><div class="box build"><h3>3.1 Parameter und Skalen · Satz 3.1</h3><div class="formula">18480∣q₀, d≡7 (mod 8), K=ℚ(√−d), E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x, x<sup>10⁶</sup>≤x₁, x₁<sup>10⁶</sup>≤b, a=xb<br>m∈[√x,2√x], r∈[x⁵,3x⁵], M=p₀p₁∈[b²⁰,b²²]</div><p>Behrends Kugelkonstruktion liefert die dünne Menge Φ<sub>b</sub>; Siegel–Walfisz-Fensterprimzahlen und das Klassengruppen-Schubfachprinzip liefern die Stufen M und N.</p></div><div class="box known"><h3>Räume, Gruppe, Rest · §4.1</h3><p>Ziel V<sub>Y</sub>, d<sub>T</sub>=dim V<sub>Y</sub>; G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>; Poincaré-Abbildungen 𝒫<sub>s</sub>.</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ], ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 Produktformel des getwisteten Gitters</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>Fehlerskalen: ℰ=fa log³b, ℒ=fa log⁴b.</p></div></div>'),
  ("s5","Die drei Säulen (§§5–7)",
   '<div class="tri"><div class="box build"><h3>Satz A · §5 — Aufspannen (obere Schranke)</h3><p>Kurze ganze Formen spannen V<sub>X</sub><sup>ram</sup> auf; ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ. Mechanismen: Ableitungsteilbarkeit der CM-Formengruppe, iterierte Seesaw-Identität, Elementarteiler, archimedische Größe.</p></div><div class="box build"><h3>Satz B · §6 — Überdeckung</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) bei Überdeckung ≥ (1 − 4/b²)d<sub>T</sub>. Mechanismen: Multiplizitätengleichheit, große Spektrallücke, Petersson-Entfaltung, großes Sieb, Fast-Isometrie + Wolsey-Greedy.</p></div><div class="box build"><h3>Satz C · §7 — Untere Schranke</h3><p>n ≥ (1−4/b²)d<sub>T</sub>, cov(y)≤c, ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ. Mechanismen: Ketten-Determinanten-Zerlegung, Vergleichsoperatoren U<sub>ϑ</sub>, Galois-Spurspaltung, Ribet/Taylor–Wiles-Nennerbrücke, Selmer-Abstieg + Kisin-Moduln.</p></div></div>'),
  ("s4","Die Zange (§4.3): Die Haupthöhe ℳ kürzt sich exakt weg",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ), ind(y) ≤ d<sub>T</sub>I₀ ⟹ Einsetzen in C: d<sub>T</sub>ℳ kürzt sich</div><p style="text-align:center"><b>Satz 4.2 · Hauptungleichung (*): m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","Rückgewinnung des Rests (§4.3): Potenzersparnis",
   '<div class="box build"><h3>Satz 4.3 · Einseitige Primzahlrest-Schranke</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b> (große y; einseitig — Kriterium 2.3 braucht nur dies)</div><p>δ=min(1/200, ε/7), B≥24/δ; Ganzzahl-Schranke, dann Lipschitz-langsame Variation für reelle y.</p></div>'),
  ("s1","Abschluss (§§4.3 + 1.2)",
   '<div class="box build"><p>Modul-Anhebung q₀=18480q, d₀=q₀/2−1 ⟹ Satz 2.3 gibt L(ρ,χ̃)≠0 ⟹ Euler-Faktoren ⟹ L(ρ,χ)≠0, also ★; Proposition 1.3 schließt beide Sätze.</p></div>'),
 ],
 "final_t":"Endziel · Satz 1.1 Dirichlet-GRH + Satz 1.2 Riemannsche Vermutung",
 "final":"★ + Proposition 1.3 ⟹ jede Nullstelle im kritischen Streifen erfüllt Re s = 1/2, einschließlich der RV für ζ(s).",
 "foot":"Quellen: Satzzählung, Formeln und Konstanten gegen sdyy1990/riemann-hypothesis, GRH_Proof_EN.md §§1–7, geprüft; vorgelagert lsernau/grh-lean @ 72fead10. Fallen vermieden: Hauptungleichung ist m·rem (nicht mS); Überdeckung ist (1−4/b²). Diese Seite ist eine handgeschriebene Rekonstruktion.",
}

LOCALES["es"] = {
 "title":"Hipótesis de Riemann generalizada (GRH) — Diagrama de la prueba en una página",
 "desc":"La prueba de la hipótesis de Riemann en lenguaje natural legible: todo el diagrama de la prueba de la GRH en una página, cada parte enlazada a la sección correspondiente de la prueba original.",
 "sub":"Reconstruido a partir de sdyy1990/riemann-hypothesis (prueba en lenguaje natural, §§1–7) · formalización previa: lsernau/grh-lean @ 72fead10 · flechas = dependencia lógica, de arriba abajo",
 "warn":"<b>Límite de validez:</b> este diagrama presenta la cadena de prueba <b>tal como la afirma el repositorio original</b>; no es una verificación independiente. El propio repositorio declara que su texto en lenguaje natural fue generado por un LLM, <b>sin revisión de ningún matemático humano y sin garantía</b>; según afirma, lo único rigurosamente comprobado es el código Lean 4 que pasa el núcleo de Lean (solo los tres axiomas estándar, sin sorry), con reproducción independiente con-leche y reconstrucción completa desde el código fuente. No concluya, solo por esta página, que la GRH esté establecida en el sentido de la revisión por pares.",
 "src":"Leer esta sección en la prueba original",
 "steps":[
  ("s1","Objetivo y primera reducción: línea crítica ⇐ no anulación a la derecha",
   '<div class="dual"><div class="box known"><h3>Teorema 1.1 · GRH de Dirichlet</h3><p>Para todo N≥1 y todo carácter χ mód N, todo cero de L(s,χ) en 0&lt;Re s&lt;1 cumple Re s = 1/2.</p><h3>Teorema 1.2 · HR de Riemann</h3><p>ζ(s)=0, s≠1, s≠−2n ⟹ Re s = 1/2.</p></div><div class="box known"><h3>Proposición 1.3 · Ecuación funcional</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0; la no anulación en ambos lados fuerza Re s = 1/2. ζ es la función L del carácter trivial mód 1.</p><div class="formula">Basta probar ★: Re s &gt; 1/2, (χ≠1 o s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","Reducción analítica (§2): ceros ⟹ una cota unilateral para un resto primo",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · Teo. 2.1</h3><p>La transformada de Laplace del resto ponderado R<sub>q</sub> tiene a lo sumo polos simples, con residuos iguales a diferencias de órdenes de ceros de las funciones enteras E<sub>ψ</sub> y E<sub>ψχ<sub>K</sub></sub>.</p></div><div class="box build"><h3>2.2 Separación de twists + Landau · Lema 2.2</h3><p>Una estimación de densidad de ceros (criba grande) permite elegir d de modo que ningún twist se anule en el rectángulo: residuos ≥0 <b>sin suponer antes «ningún cero real»</b>. El lema unilateral de Landau convierte la cota en holomorfía.</p></div><div class="box build"><h3>2.4–2.5 Decaimiento base · Teo. 2.5</h3><p>|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup> para todo B — solo logarítmico, <b>insuficiente</b>; hace falta un ahorro en potencia.</p></div></div><div class="box mid"><p><b>Teorema 2.3 · Criterio unilateral:</b> si R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> finalmente para <b>cada</b> d≡d₀ (mód q₀), entonces L(ρ,ψ)≠0 para Re ρ&gt;β. Todo se reduce a R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>.</p></div>'),
  ("s3","La arena (§3): datos admisibles sobre un cuerpo CM ciclotómico",
   '<div class="tri"><div class="box build"><h3>3.1 Parámetros y escalas · Teo. 3.1</h3><div class="formula">18480∣q₀, d≡7 (mod 8), K=ℚ(√−d), E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x, x<sup>10⁶</sup>≤x₁, x₁<sup>10⁶</sup>≤b, a=xb<br>m∈[√x,2√x], r∈[x⁵,3x⁵], M=p₀p₁∈[b²⁰,b²²]</div><p>La construcción esférica de Behrend da el conjunto disperso Φ<sub>b</sub>; los primos ventana de Siegel–Walfisz y el palomar del grupo de clases dan los niveles M y N.</p></div><div class="box known"><h3>Espacios, grupo y el resto · §4.1</h3><p>Objetivo V<sub>Y</sub>, d<sub>T</sub>=dim V<sub>Y</sub>; G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>; aplicaciones de Poincaré 𝒫<sub>s</sub>.</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ], ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 Fórmula del producto (retículo torcido)</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>Escalas de error: ℰ=fa log³b, ℒ=fa log⁴b.</p></div></div>'),
  ("s5","Los tres pilares (§§5–7)",
   '<div class="tri"><div class="box build"><h3>Teorema A · §5 — Generación (cota superior)</h3><p>Las formas enteras cortas generan V<sub>X</sub><sup>ram</sup>; ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ. Mecanismos: divisibilidad de derivadas del grupo formal CM, identidad balancín iterada, divisores elementales, tamaño arquimediano.</p></div><div class="box build"><h3>Teorema B · §6 — Cobertura</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) cubriendo ≥ (1 − 4/b²)d<sub>T</sub>. Mecanismos: igualdad de multiplicidades, gran brecha espectral, despliegue de Petersson, criba grande, casi isometría + voraz de Wolsey.</p></div><div class="box build"><h3>Teorema C · §7 — Cota inferior</h3><p>n ≥ (1−4/b²)d<sub>T</sub>, cov(y)≤c, ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ. Mecanismos: factorización del determinante en cadena, operadores de comparación U<sub>ϑ</sub>, escisión de la traza de Galois, puente de denominadores Ribet/Taylor–Wiles, descenso de Selmer + módulos de Kisin.</p></div></div>'),
  ("s4","La pinza (§4.3): la altura ℳ se cancela exactamente",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ), ind(y) ≤ d<sub>T</sub>I₀ ⟹ al sustituir en C, d<sub>T</sub>ℳ se cancela</div><p style="text-align:center"><b>Teorema 4.2 · Desigualdad maestra (*): m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","Recuperación del resto (§4.3): ahorro en potencia",
   '<div class="box build"><h3>Teorema 4.3 · Cota unilateral del resto primo</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b> (y grande; unilateral — el criterio 2.3 solo exige eso)</div><p>δ=min(1/200, ε/7), B≥24/δ; cota en enteros y extensión a reales por variación lenta lipschitziana.</p></div>'),
  ("s1","Cierre final (§§4.3 + 1.2)",
   '<div class="box build"><p>Elevación del módulo q₀=18480q, d₀=q₀/2−1 ⟹ el Teorema 2.3 da L(ρ,χ̃)≠0 ⟹ factores de Euler ⟹ L(ρ,χ)≠0, es decir ★; la Proposición 1.3 concluye.</p></div>'),
 ],
 "final_t":"Objetivo final · Teorema 1.1 GRH de Dirichlet + Teorema 1.2 HR de Riemann",
 "final":"★ + Proposición 1.3 ⟹ todo cero en la banda crítica cumple Re s = 1/2, incluida la HR para ζ(s).",
 "foot":"Fuentes: números de teoremas, fórmulas y constantes verificados contra sdyy1990/riemann-hypothesis, GRH_Proof_EN.md §§1–7; origen lsernau/grh-lean @ 72fead10. Errores evitados: la desigualdad maestra es m·rem (no mS); la cobertura es (1−4/b²). Página reconstruida a mano.",
}
LOCALES["yue"] = {
 "title":"廣義黎曼猜想（GRH）· 一圖流證明圖",
 "desc":"黎曼猜想證明嘅自然語言可讀版：一張圖睇晒廣義黎曼猜想證明全流程，每一部分都連結去原證明對應文段。",
 "sub":"依 sdyy1990/riemann-hypothesis（自然語言證明 §§1–7）重構 · 上游形式化：lsernau/grh-lean @ 72fead10 · 箭頭 = 邏輯依賴，由上到下讀晒就係成條鏈",
 "warn":"<b>正確性邊界（請先睇）：</b>呢張圖忠實呈現嘅係<b>嗰個倉庫所聲稱嘅證明鏈</b>，唔等於獨立複核。倉庫自己講明：自然語言文本係由 LLM 生成、<b>未經人類數學家審校、唔作任何保證</b>；佢話唯一經嚴格檢驗嘅，係底層 Lean 4 代碼通過 Lean 內核（只用 propext、Classical.choice、Quot.sound 三條公理，無 sorry），仲有 con-leche 重放同 803 檔案從源碼構建記錄。唔好淨係憑呢張圖就斷言 GRH 喺傳統同行評審意義上已經證明咗。",
 "src":"喺原證明入面睇呢一節",
 "steps":[
  ("s1","目標同第一次歸約：臨界線 ⟸ 右半平面非零",
   '<div class="dual"><div class="box known"><h3>定理 1.1 · Dirichlet GRH</h3><p>∀ N≥1、∀ 模 N 特徵 χ：L(s,χ) 喺 0&lt;Re s&lt;1 入面嘅零點，一定有 Re s = 1/2。</p><h3>定理 1.2 · Riemann RH</h3><p>ζ(s)=0、s≠1、s≠−2n ⟹ Re s = 1/2。</p></div><div class="box known"><h3>命題 1.3 · 函數方程歸約</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0；兩邊非零夾住 Re s = 1/2。ζ 係模 1 平凡特徵嘅 L 函數。</p><div class="formula">只需要證 ★：Re s &gt; 1/2，(χ≠1 或 s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","解析歸約（§2）：零點問題 ⟹ 素數餘項嘅單側上界",
   '<div class="tri"><div class="box known"><h3>2.1 Mellin / Laplace · 定理 2.1</h3><p>R<sub>q</sub> 係加權素數冪餘項；佢嘅 Laplace 變換最多得單極點，留數係整 L 函數 E<sub>ψ</sub> 同 E<sub>ψχ<sub>K</sub></sub> 嘅零點階數之差。</p></div><div class="box build"><h3>2.2 扭轉分離 + Landau · 引理 2.2</h3><p>大篩零點密度可以揀 d，令全部扭轉喺矩形入面非零，留數自動 ≥0，<b>唔使預先假設「無實零點」</b>；單側 Landau 引理將單側界變成全純性。</p></div><div class="box build"><h3>2.4–2.5 底線衰減 · 定理 2.5</h3><p>∀B：|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup>——只係對數衰減，<b>唔夠</b>，一定要升級做冪節省。</p></div></div><div class="box mid"><p><b>定理 2.3 · 單側判準：</b>若果對每個 d≡d₀ (mod q₀) 最終都有 R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup>，咁 L(ρ,ψ)≠0。成件事歸結為證 R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>。</p></div>'),
  ("s3","競技場（§3）：分圓 CM 域上面嘅容許數據",
   '<div class="tri"><div class="box build"><h3>3.1 參數同尺度 · 定理 3.1</h3><div class="formula">18480∣q₀，d≡7 (mod 8)，K=ℚ(√−d)，E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x，x<sup>10⁶</sup>≤x₁，x₁<sup>10⁶</sup>≤b，a=xb<br>m∈[√x,2√x]，r∈[x⁵,3x⁵]，M=p₀p₁∈[b²⁰,b²²]</div><p>Behrend 球面構造俾出稀疏集 Φ<sub>b</sub>；Siegel–Walfisz 窗口素數 + 類群抽屜俾出級 M 同 N。</p></div><div class="box known"><h3>空間、群同餘項 · §4.1</h3><p>目標 V<sub>Y</sub>，d<sub>T</sub>=dim V<sub>Y</sub>；G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>；Poincaré 映射 𝒫<sub>s</sub>。</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ]，ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 扭轉格乘積公式</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>誤差尺度：ℰ=fa log³b，ℒ=fa log⁴b。</p></div></div>'),
  ("s5","三大支柱（§§5–7）",
   '<div class="tri"><div class="box build"><h3>定理 A · §5 — 張成（上界）</h3><p>短整形式張成 V<sub>X</sub><sup>ram</sup>，ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ。機制：形式群導數整除、迭代蹺蹺板恆等式、初等因子、阿基米德尺寸。</p></div><div class="box build"><h3>定理 B · §6 — 覆蓋</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²)，覆蓋 ≥ (1 − 4/b²)d<sub>T</sub>。機制：重數相等、大譜隙、Petersson 展開、大篩、近等距 + Wolsey 貪心。</p></div><div class="box build"><h3>定理 C · §7 — 下界</h3><p>n ≥ (1−4/b²)d<sub>T</sub>，cov(y)≤c、ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ。機制：鏈行列式分解、比較算子 U<sub>ϑ</sub>、Galois 跡分裂、Taylor–Wiles 分母橋、Selmer 下降 + Kisin 模。</p></div></div>'),
  ("s4","夾逼同對消（§4.3）：主高度 ℳ 精確消失",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ)，ind(y) ≤ d<sub>T</sub>I₀ ⟹ 代入 C 之後 d<sub>T</sub>ℳ 對消</div><p style="text-align:center"><b>定理 4.2 · 主不等式 (*)：m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","回收餘項（§4.3）：冪節省",
   '<div class="box build"><h3>定理 4.3 · 單側素數餘項界</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b>（y 夠大；單側上界——判準 2.3 只需要單側）</div><p>攞 δ=min(1/200, ε/7)、B≥24/δ，整數點界 C x<sup>−1/2+6δ</sup> 再用 Lipschitz 緩變性延到實變量。</p></div>'),
  ("s1","最終閉合（§§4.3 + 1.2）",
   '<div class="box build"><p>模升級 q₀=18480q、d₀=q₀/2−1 ⟹ 定理 2.3 俾 L(ρ,χ̃)≠0 ⟹ Euler 因子 ⟹ L(ρ,χ)≠0，即係 ★；命題 1.3 閉合兩大定理。</p></div>'),
 ],
 "final_t":"最終目標 · 定理 1.1 Dirichlet GRH ＋ 定理 1.2 Riemann RH",
 "final":"★ ＋ 命題 1.3 ⟹ 所有臨界帶零點都滿足 Re s = 1/2，包括 ζ(s) 嘅 RH。",
 "foot":"出處：定理編號、公式同常數按 sdyy1990/riemann-hypothesis 嘅 GRH_Proof_ZH.md §§1–7 核對；上游 lsernau/grh-lean @ 72fead10。易錯點：主不等式係 m·rem（唔係 mS）；覆蓋係 (1−4/b²)。本圖係原創手寫重構。",
}

LOCALES["ar"] = {
 "title":"فرضية ريمان المعممة (GRH) — مخطط البرهان في صفحة واحدة",
 "desc":"برهان فرضية ريمان بلغة طبيعية مقروءة: مخطط برهان فرضية ريمان المعممة كاملاً في صفحة واحدة، وكل جزء فيه مرتبط بالقسم المقابل من البرهان الأصلي.",
 "sub":"أُعيد بناؤه من sdyy1990/riemann-hypothesis (البرهان باللغة الطبيعية، §§1–7) · الصياغة الرسمية الأصلية: lsernau/grh-lean @ 72fead10 · الأسهم = التبعية المنطقية، يُقرأ من الأعلى إلى الأسفل",
 "warn":"<b>حدّ الصحة (يُرجى قراءته أولاً):</b> يعرض هذا المخطط سلسلة البرهان <b>كما يدّعيها المستودع الأصلي</b>؛ وهو ليس تحققاً مستقلاً. يصرّح المستودع الأصلي نفسه بأن نصّه باللغة الطبيعية مولّد بواسطة نموذج لغوي، <b>ولم يراجعه أي رياضي بشري ولا يقدّم أي ضمان</b>؛ ويدّعي أن الجزء الوحيد المفحوص بدقة هو كود Lean 4 الذي يجتاز نواة Lean (ثلاث بديهيات قياسية فقط، ودون sorry)، مع إعادة تشغيل مستقلة عبر con-leche وسجل بناء كامل من المصدر. لا تستنتج من هذه الصفحة وحدها أن فرضية ريمان المعممة قد حُسمت بمعنى مراجعة الأقران.",
 "src":"اقرأ هذا القسم في البرهان الأصلي",
 "steps":[
  ("s1","الهدف والاختزال الأول: الخط الحرج ⇐ عدم الانعدام في النصف الأيمن",
   '<div class="dual"><div class="box known"><h3>المبرهنة 1.1 · GRH لديريشليه</h3><p>لكل N≥1 ولكل حرف χ modulo N، كل صفر لـ L(s,χ) في 0&lt;Re s&lt;1 يحقق Re s = 1/2.</p><h3>المبرهنة 1.2 · فرضية ريمان</h3><p>ζ(s)=0، s≠1، s≠−2n ⟹ Re s = 1/2.</p></div><div class="box known"><h3>القضية 1.3 · المعادلة الدالية</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0؛ عدم الانعدام على الجانبين يضغط Re s إلى 1/2. وζ هي دالة L للحرف التافه modulo 1.</p><div class="formula">يكفي إثبات ★: Re s &gt; 1/2، (χ≠1 أو s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","الاختزال التحليلي (§2): الأصفار ⟹ حدّ أحادي الجانب لباقي الأعداد الأولية",
   '<div class="tri"><div class="box known"><h3>2.1 ميلين / لابلاس · مبرهنة 2.1</h3><p>تحويل لابلاس للباقي الموزون R<sub>q</sub> له أقطاب بسيطة على الأكثر، وبقاياه فروق رتب أصفار الدالتين الكليتين E<sub>ψ</sub> و E<sub>ψχ<sub>K</sub></sub>.</p></div><div class="box build"><h3>2.2 فصل الالتواءات + لانداو · ليمّا 2.2</h3><p>تقدير كثافة الأصفار (الغربال الكبير) يتيح اختيار d بحيث لا ينعدم أي التواء داخل المستطيل: البقايا ≥0 <b>دون افتراض مسبق «لا صفر حقيقي»</b>. ثم يحوّل ليما لانداو أحادي الجانب الحدَّ إلى كليّة التحليل.</p></div><div class="box build"><h3>2.4–2.5 التناقص الأساسي · مبرهنة 2.5</h3><p>|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup> لكل B — لوغاريتمي فقط، <b>لا يكفي</b>؛ لا بد من توفير قوة.</p></div></div><div class="box mid"><p><b>المبرهنة 2.3 · المعيار أحادي الجانب:</b> إذا كان R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> في النهاية لكل d≡d₀ (mod q₀)، فإن L(ρ,ψ)≠0 عند Re ρ&gt;β. فينحصر كل شيء في إثبات R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>.</p></div>'),
  ("s3","الساحة (§3): بيانات مقبولة فوق حقل CM سيكلوتومي",
   '<div class="tri"><div class="box build"><h3>3.1 المعلمات والمقاييس · مبرهنة 3.1</h3><div class="formula">18480∣q₀, d≡7 (mod 8), K=ℚ(√−d), E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x, x<sup>10⁶</sup>≤x₁, x₁<sup>10⁶</sup>≤b, a=xb<br>m∈[√x,2√x], r∈[x⁵,3x⁵], M=p₀p₁∈[b²⁰,b²²]</div><p>بناء بيرند الكروي يعطي المجموعة المتفرقة Φ<sub>b</sub>؛ وأعداد سيغل–والفيش النافذية وحجرة الحمام لمجموعة الأصناف يعطيان المستويين M و N.</p></div><div class="box known"><h3>الفضاءات والمجموعة والباقي · §4.1</h3><p>الهدف V<sub>Y</sub>، d<sub>T</sub>=dim V<sub>Y</sub>؛ G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>؛ تطبيقات بوانكاريه 𝒫<sub>s</sub>.</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ], ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 صيغة الجداء للشبكة الملتوية</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>مقاييس الخطأ: ℰ=fa log³b، ℒ=fa log⁴b.</p></div></div>'),
  ("s5","الركائز الثلاث (§§5–7)",
   '<div class="tri"><div class="box build"><h3>المبرهنة A · §5 — التوليد (حد أعلى)</h3><p>الأشكال الصحيحة القصيرة تولّد V<sub>X</sub><sup>ram</sup>؛ ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ. الآليات: قابلية قسمة مشتقات المجموعة الصورية CM، متطابقة الأرجوحة المتكررة، المقسمات الأولية، الحجم الأرخميدي.</p></div><div class="box build"><h3>المبرهنة B · §6 — التغطية</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) مع تغطية ≥ (1 − 4/b²)d<sub>T</sub>. الآليات: تساوي التعدديات، فجوة طيفية كبيرة، بسط بيترسون، الغربال الكبير، شبه القياس المتساوي + جشع وولسي.</p></div><div class="box build"><h3>المبرهنة C · §7 — الحد الأدنى</h3><p>n ≥ (1−4/b²)d<sub>T</sub>، cov(y)≤c، ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ. الآليات: تحليل محدد السلسلة، عوامل المقارنة U<sub>ϑ</sub>، انقسام أثر غالوا، جسر المقامات ريبيه/تايلور–وايلز، هبوط سيلمر + وحدات كيسين.</p></div></div>'),
  ("s4","الضغط والإلغاء (§4.3): الارتفاع الضخم ℳ يختفي تماماً",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ), ind(y) ≤ d<sub>T</sub>I₀ ⟹ عند التعويض في C يختفي d<sub>T</sub>ℳ</div><p style="text-align:center"><b>المبرهنة 4.2 · المتراجحة الرئيسية (*): m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","استرداد الباقي (§4.3): توفير القوة",
   '<div class="box build"><h3>المبرهنة 4.3 · حد أحادي الجانب لباقي الأعداد الأولية</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b> (لـ y كبيرة؛ أحادي الجانب — المعيار 2.3 لا يحتاج إلا ذلك)</div><p>δ=min(1/200, ε/7)، B≥24/δ؛ حد عند الأعداد الصحيحة ثم تمديد إلى الحقيقي بالتغير البطيء الليبشيتزي.</p></div>'),
  ("s1","الإغلاق النهائي (§§4.3 + 1.2)",
   '<div class="box build"><p>رفع المقاس q₀=18480q، d₀=q₀/2−1 ⟹ المبرهنة 2.3 تعطي L(ρ,χ̃)≠0 ⟹ عوامل أويلر ⟹ L(ρ,χ)≠0، أي ★؛ والقضية 1.3 تُغلق المبرهنتين.</p></div>'),
 ],
 "final_t":"الهدف النهائي · المبرهنة 1.1 GRH لديريشليه + المبرهنة 1.2 فرضية ريمان",
 "final":"★ + القضية 1.3 ⟹ كل صفر في الشريط الحرج يحقق Re s = 1/2، بما فيها فرضية ريمان لـ ζ(s).",
 "foot":"المصادر: رُوجعت أرقام المبرهنات والصيغ والثوابت مقابل sdyy1990/riemann-hypothesis، GRH_Proof_EN.md §§1–7؛ الأصل lsernau/grh-lean @ 72fead10. أخطاء تم تجنبها: المتراجحة الرئيسية هي m·rem (وليست mS)؛ التغطية هي (1−4/b²). هذه الصفحة إعادة بناء مكتوبة يدوياً.",
}
LOCALES["he"] = {
 "title":"השערת רימן המוכללת (GRH) — תרשים ההוכחה בעמוד אחד",
 "desc":"הוכחת השערת רימן בשפה טבעית קריאה: כל תרשים הוכחת ה־GRH בעמוד אחד, וכל חלק מקושר לסעיף המתאים בהוכחה המקורית.",
 "sub":"שוחזר מתוך sdyy1990/riemann-hypothesis (ההוכחה בשפה טבעית, §§1–7) · הפורמליזציה במעלה הזרם: lsernau/grh-lean @ 72fead10 · חצים = תלות לוגית, מלמעלה למטה",
 "warn":"<b>גבול הנכונות (קראו תחילה):</b> תרשים זה מציג בנאמנות את שרשרת ההוכחה <b>כפי שהמאגר שבמעלה הזרם טוען לה</b>; אין זה אימות עצמאי. המאגר עצמו מצהיר שהטקסט בשפה הטבעית נוצר בידי מודל שפה, <b>לא נבדק בידי מתמטיקאי אנושי ואין עליו כל אחריות</b>; לטענתו, החלק היחיד שנבדק בקפדנות הוא קוד ה־Lean 4 העובר את גרעין Lean (שלוש אקסיומות תקניות בלבד, ללא sorry), עם שידור חוזר עצמאי ב־con-leche ויומני בנייה מלאים מהמקור. אל תסיקו מעמוד זה בלבד שה־GRH הוכרעה במובן של ביקורת עמיתים.",
 "src":"לקרוא סעיף זה בהוכחה המקורית",
 "steps":[
  ("s1","המטרה והצמצום הראשון: הישר הקריטי ⇐ אי־התאפסות מימין",
   '<div class="dual"><div class="box known"><h3>משפט 1.1 · GRH של דיריכלה</h3><p>לכל N≥1 ולכל תו χ מוד N, כל אפס של L(s,χ) בתחום 0&lt;Re s&lt;1 מקיים Re s = 1/2.</p><h3>משפט 1.2 · השערת רימן</h3><p>ζ(s)=0, s≠1, s≠−2n ⟹ Re s = 1/2.</p></div><div class="box known"><h3>טענה 1.3 · המשוואה הפונקציונלית</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0; אי־התאפסות משני הצדדים לוחצת את Re s ל־1/2. ו־ζ היא פונקציית ה־L של התו הטריוויאלי מוד 1.</p><div class="formula">די להוכיח ★: Re s &gt; 1/2, (χ≠1 או s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","צמצום אנליטי (§2): אפסים ⟹ חסם חד־צדדי לשארית ראשוניים",
   '<div class="tri"><div class="box known"><h3>2.1 מלין / לפלס · משפט 2.1</h3><p>להתמרת לפלס של השארית המשוקללת R<sub>q</sub> יש לכל היותר קטבים פשוטים, והשאריות הן הפרשי סדרי האפסים של הפונקציות השלמות E<sub>ψ</sub> ו־E<sub>ψχ<sub>K</sub></sub>.</p></div><div class="box build"><h3>2.2 הפרדת פיתולים + לנדאו · למה 2.2</h3><p>אומדן צפיפות אפסים (נפה גדולה) מאפשר לבחור d כך שאף פיתול לא יתאפס במלבן: שאריות ≥0 <b>בלי הנחה מוקדמת «אין אפס ממשי»</b>. למת לנדאו החד־צדדית הופכת אז חסם להולומורפיות.</p></div><div class="box build"><h3>2.4–2.5 דעיכת בסיס · משפט 2.5</h3><p>|R<sub>q</sub>(y)|≤(log y)<sup>−B</sup> לכל B — לוגריתמי בלבד, <b>לא מספיק</b>; נדרש חיסכון בחזקה.</p></div></div><div class="box mid"><p><b>משפט 2.3 · קריטריון חד־צדדי:</b> אם R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> לבסוף לכל d≡d₀ (mod q₀), אז L(ρ,ψ)≠0 עבור Re ρ&gt;β. הכול מצטמצם להוכחת R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup>.</p></div>'),
  ("s3","הזירה (§3): נתונים קבילים מעל שדה CM ציקלוטומי",
   '<div class="tri"><div class="box build"><h3>3.1 פרמטרים וסקלות · משפט 3.1</h3><div class="formula">18480∣q₀, d≡7 (mod 8), K=ℚ(√−d), E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x, x<sup>10⁶</sup>≤x₁, x₁<sup>10⁶</sup>≤b, a=xb<br>m∈[√x,2√x], r∈[x⁵,3x⁵], M=p₀p₁∈[b²⁰,b²²]</div><p>בניית הכדור של ברנד נותנת את הקבוצה הדלילה Φ<sub>b</sub>; ראשוני החלון של זיגל–וולפיש ועקרון שובך היונים של חבורת המחלקות נותנים את הרמות M ו־N.</p></div><div class="box known"><h3>מרחבים, חבורה והשארית · §4.1</h3><p>היעד V<sub>Y</sub>, d<sub>T</sub>=dim V<sub>Y</sub>; G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>; מיפויי פואנקרה 𝒫<sub>s</sub>.</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ], ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 נוסחת המכפלה של הסריג המפותל</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>סקלות שגיאה: ℰ=fa log³b, ℒ=fa log⁴b.</p></div></div>'),
  ("s5","שלושת העמודים (§§5–7)",
   '<div class="tri"><div class="box build"><h3>משפט A · §5 — פרישה (חסם עליון)</h3><p>הצורות השלמות הקצרות פורשות את V<sub>X</sub><sup>ram</sup>; ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ. מנגנונים: חלוקיות נגזרות של החבורה הפורמלית CM, זהות הנדנדה החוזרת, מחלקים אלמנטריים, גודל ארכימדי.</p></div><div class="box build"><h3>משפט B · §6 — כיסוי</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) תוך כיסוי ≥ (1 − 4/b²)d<sub>T</sub>. מנגנונים: שוויון ריבויים, פער ספקטרלי גדול, פרישת פטרסון, נפה גדולה, כמעט־איזומטריה + חמדנות וולסי.</p></div><div class="box build"><h3>משפט C · §7 — חסם תחתון</h3><p>n ≥ (1−4/b²)d<sub>T</sub>, cov(y)≤c, ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ. מנגנונים: פירוק דטרמיננטת שרשרת, אופרטורי השוואה U<sub>ϑ</sub>, פיצול עקבת גלואה, גשר המכנים ריבה/טיילור–ויילס, ירידת סלמר + מודולי קיסין.</p></div></div>'),
  ("s4","הלחיצה (§4.3): הגובה העצום ℳ מתבטל בדיוק",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ), ind(y) ≤ d<sub>T</sub>I₀ ⟹ בהצבה ב־C, d<sub>T</sub>ℳ מתבטל</div><p style="text-align:center"><b>משפט 4.2 · אי־השוויון הראשי (*): m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","שחזור השארית (§4.3): חיסכון בחזקה",
   '<div class="box build"><h3>משפט 4.3 · חסם חד־צדדי לשארית הראשוניים</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b> (עבור y גדול; חד־צדדי — הקריטריון 2.3 דורש רק זאת)</div><p>δ=min(1/200, ε/7), B≥24/δ; חסם בנקודות שלמות והרחבה לממשיים בשונות אטית ליפשיצית.</p></div>'),
  ("s1","סגירה סופית (§§4.3 + 1.2)",
   '<div class="box build"><p>הרמת המודולוס q₀=18480q, d₀=q₀/2−1 ⟹ משפט 2.3 נותן L(ρ,χ̃)≠0 ⟹ גורמי אוילר ⟹ L(ρ,χ)≠0, כלומר ★; טענה 1.3 סוגרת את שני המשפטים.</p></div>'),
 ],
 "final_t":"המטרה הסופית · משפט 1.1 GRH של דיריכלה + משפט 1.2 השערת רימן",
 "final":"★ + טענה 1.3 ⟹ כל אפס ברצועה הקריטית מקיים Re s = 1/2, כולל השערת רימן עבור ζ(s).",
 "foot":"מקורות: מספרי המשפטים, הנוסחאות והקבועים נבדקו מול sdyy1990/riemann-hypothesis, GRH_Proof_EN.md §§1–7; במעלה הזרם lsernau/grh-lean @ 72fead10. מלכודות שנמנעו: אי־השוויון הראשי הוא m·rem (לא mS); הכיסוי הוא (1−4/b²). עמוד זה הוא שחזור ידני מקורי.",
}
LOCALES["ug"] = {
 "title":"ئومۇملاشقان رىمان پەرەزى (GRH) — بىر بەتلىك ئىسپات دىئاگراممىسى",
 "desc":"رىمان پەرەزىنىڭ تەبىئىي تىلدا ئوقۇشقا قولايلىق ئىسپاتى: GRH ئىسپاتىنىڭ تولۇق جەريانى بىر بەتتە، ھەر بىر قىسمى ئەسلى ئىسپاتنىڭ مۇناسىپ بۆلىكىگە ئۇلانغان.",
 "sub":"sdyy1990/riemann-hypothesis (تەبىئىي تىلدىكى ئىسپات، §§1–7) دىن قايتا قۇرۇلدى · ئېقىم ئۈستىدىكى رەسمىيلەشتۈرۈش: lsernau/grh-lean @ 72fead10 · يا ئوقلىرى = لوگىكىلىق باغلىنىش، ئۈستىدىن ئاستىغا ئوقۇلىدۇ",
 "warn":"<b>توغرىلىق چېكى (ئاۋۋال ئوقۇڭ):</b> بۇ دىئاگرامما <b>ئېقىم ئۈستىدىكى ئامبار ئېيتىۋاتقان ئىسپات زەنجىرىنى</b> سادىقلىق بىلەن كۆرسىتىدۇ؛ بۇ مۇستەقىل تەكشۈرۈش ئەمەس. ئامبارنىڭ ئۆزى شۇنى بايان قىلىدۇكى، ئۇنىڭ تەبىئىي تىلدىكى تېكىستى چوڭ تىل مودېلى تەرىپىدىن ھاسىل قىلىنغان، <b>ھېچقانداق ئىنسان ماتېماتىك تەرىپىدىن تەكشۈرۈلمىگەن، كاپالىتى يوق</b>; ئۇنىڭ ئېيتىشىچە، قاتتىق تەكشۈرۈلگەن بىردىنبىر قىسىم — Lean يادروسىدىن ئۆتىدىغان Lean 4 كودى (پەقەت ئۈچ ئۆلچەملىك ئاكسىيوم، sorry يوق)، con-leche قايتا قوزغىتىش ۋە مەنبەدىن تولۇق قۇرۇش خاتىرىسى بار. پەقەت بۇ بەتكە تايىنىپ، GRH نىڭ تەڭداش باھالاش مەنىسىدە ئىسپاتلاندى دېمەڭ.",
 "src":"بۇ بۆلەكنى ئەسلى ئىسپاتتا ئوقۇڭ",
 "steps":[
  ("s1","نىشان ۋە بىرىنچى قىسقارتىش: كرىتىك سىزىق ⇐ ئوڭ يېرىم تەكشىلىكتە نۆل بولماسلىق",
   '<div class="dual"><div class="box known"><h3>تېئورېما 1.1 · دىرىخلې GRH</h3><p>ھەر قانداق N≥1 ۋە ھەر قانداق خاراكتېر χ mod N ئۈچۈن، L(s,χ) نىڭ 0&lt;Re s&lt;1 دىكى ھەر بىر نۆلى Re s = 1/2 نى قانائەتلەندۈرىدۇ.</p><h3>تېئورېما 1.2 · رىمان پەرەزى</h3><p>ζ(s)=0، s≠1، s≠−2n ⟹ Re s = 1/2.</p></div><div class="box known"><h3>تەكلىپ 1.3 · فۇنكسىيە تەڭلىمىسى</h3><p>L(s,χ)=0 ⟹ L(1−s,χ⁻¹)=0؛ ئىككى تەرەپتىكى نۆل بولماسلىق Re s نى 1/2 غا قىسىدۇ. ζ بولسا mod 1 تىرىۋىيال خاراكتېرنىڭ L فۇنكسىيەسى.</p><div class="formula">★ نى ئىسپاتلاش يېتەرلىك: Re s &gt; 1/2، (χ≠1 ياكى s≠1) ⟹ L(s, χ) ≠ 0</div></div></div>'),
  ("s2","ئانالىتىك قىسقارتىش (§2): نۆللەر ⟹ باش سان قالدۇقىنىڭ بىر تەرەپلىك چېكى",
   '<div class="tri"><div class="box known"><h3>2.1 مېللىن / لاپلاس · تېئورېما 2.1</h3><p>ئېغىرلىقلىق باش سان دەرىجە قالدۇقى R<sub>q</sub> نىڭ لاپلاس ئۆزگەرتىشىدە كۆپ بولغاندا ئاددىي قۇتۇپلار بار، قالدۇقلىرى پۈتۈن L فۇنكسىيەلىرى E<sub>ψ</sub> ۋە E<sub>ψχ<sub>K</sub></sub> نىڭ نۆل تەرتىپلىرىنىڭ پەرقى.</p></div><div class="box build"><h3>2.2 بۇرمىلاشنى ئايرىش + لاندائۇ · لېمما 2.2</h3><p>نۆل زىچلىق باھاسى (چوڭ ئەلگەك) d نى تاللاپ، بارلىق بۇرمىلاشلارنى تىك تۆت بۇلۇڭ ئىچىدە نۆل بولمايدىغان قىلىدۇ: قالدۇقلار ≥0 بولىدۇ، <b>«ھەقىقىي نۆل يوق» دەپ ئالدىن پەرەز قىلماي تۇرۇپ</b>. لاندائۇنىڭ بىر تەرەپلىك لېمماسى بىر تەرەپلىك چەكنى تولۇق ئانالىتىكلىققا ئايلاندۇرىدۇ.</p></div><div class="box build"><h3>2.4–2.5 ئاساسىي تۆۋەنلەش · تېئورېما 2.5</h3><p>ھەر قانداق B ئۈچۈن |R<sub>q</sub>(y)|≤(log y)<sup>−B</sup> — پەقەت لوگارىفمىلىق، <b>يېتەرلىك ئەمەس</b>؛ دەرىجە تېجەش زۆرۈر.</p></div></div><div class="box mid"><p><b>تېئورېما 2.3 · بىر تەرەپلىك ئۆلچەم:</b> ئەگەر ھەر بىر d≡d₀ (mod q₀) ئۈچۈن ئاخىرىدا R<sub>q₀</sub>(y) ≤ y<sup>β−1</sup> بولسا، ئۇنداقتا Re ρ&gt;β دە L(ρ,ψ)≠0. ھەممە ئىش R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup> نى ئىسپاتلاشقا قىسقىرىدۇ.</p></div>'),
  ("s3","مەيدان (§3): سىكلوتومىك CM مەيدانى ئۈستىدىكى قوبۇل قىلغىلى بولىدىغان سانلار",
   '<div class="tri"><div class="box build"><h3>3.1 پارامېتىرلار ۋە كۆلەملەر · تېئورېما 3.1</h3><div class="formula">18480∣q₀, d≡7 (mod 8), K=ℚ(√−d), E=K(ζ<sub>q₁</sub>)<br>(log b)<sup>100</sup>≤x, x<sup>10⁶</sup>≤x₁, x₁<sup>10⁶</sup>≤b, a=xb<br>m∈[√x,2√x], r∈[x⁵,3x⁵], M=p₀p₁∈[b²⁰,b²²]</div><p>بېھرېندنىڭ شار قۇرۇلمىسى شالاڭ توپ Φ<sub>b</sub> نى بېرىدۇ؛ زىگېل–ۋال فىش كۆزنەك باش سانلىرى ۋە سىنىپ گۇرۇپپىسى كەپتەر ئۇۋىسى دەرىجە M ۋە N نى بېرىدۇ.</p></div><div class="box known"><h3>بوشلۇقلار، گۇرۇپپا ۋە قالدۇق · §4.1</h3><p>نىشان V<sub>Y</sub>، d<sub>T</sub>=dim V<sub>Y</sub>؛ G ≅ GL<sub>r</sub>(𝔽<sub>p₀</sub>)<sup>f</sup>×GL<sub>r</sub>(𝔽<sub>p₁</sub>)<sup>f</sup>؛ پوانكارې خەرىتىلىرى 𝒫<sub>s</sub>.</p><div class="formula">rem = a[ |Φ<sub>b</sub>|(R<sub>q₀</sub>(x)−R<sub>q₀</sub>(x₁)) + |Φ<sub>a</sub>|R₁(x₁) ], ℳ = mk·dir ≥ x⁴fa</div></div><div class="box known"><h3>3.4 بۇرمىلانغان رېشاتكا كۆپەيتمە فورمۇلاسى</h3><div class="formula">0 ≤ c + 2δ + n′(b<sub>short</sub>+b<sub>denom</sub>) + b<sub>volume</sub></div><p>خاتالىق كۆلەملىرى: ℰ=fa log³b، ℒ=fa log⁴b.</p></div></div>'),
  ("s5","ئۈچ تۈۋرۈك (§§5–7)",
   '<div class="tri"><div class="box build"><h3>تېئورېما A · §5 — يېيىش (ئۈستۈنكى چەك)</h3><p>قىسقا پۈتۈن شەكىللەر V<sub>X</sub><sup>ram</sup> نى يېيىدۇ؛ ind(y) ≤ |S|·dim V<sub>X</sub><sup>ram</sup>·2ℰ. مېخانىزملىرى: CM رەسمىي گۇرۇپپا تۇغۇندى بۆلۈنۈشچانلىقى، تەكرارلىنىدىغان سېساۋ ئوخشاشلىقى، ئېلېمېنتار بۆلگۈچىلەر، ئارخىمېد چوڭلۇقى.</p></div><div class="box build"><h3>تېئورېما B · §6 — قاپلاش</h3><p>|S|·dim V<sub>X</sub><sup>ram</sup> ≤ 5 d<sub>T</sub> log(1+2b²) بولۇپ، ≥ (1 − 4/b²)d<sub>T</sub> نى قاپلايدۇ. مېخانىزملىرى: كۆپ قاتلىنىش تەڭلىكى، چوڭ سپېكترال بوشلۇق، پېتېرسون يېيىش، چوڭ ئەلگەك، يېقىن ئىزومېتىرىيە + ۋولسىي ئاچكۆزلۈكى.</p></div><div class="box build"><h3>تېئورېما C · §7 — تۆۋەنكى چەك</h3><p>n ≥ (1−4/b²)d<sub>T</sub>، cov(y)≤c، ind(y)≤δ ⟹ d<sub>T</sub>(ℳ − 3ℒ) ≤ c + 2δ. مېخانىزملىرى: زەنجىر دېتېرمىنانت ئامىللاش، سېلىشتۇرۇش مەشغۇلاتچىلىرى U<sub>ϑ</sub>، گالوا ئىز بۆلۈش، رىبېت/تېيلور–ۋايلس مەخرەج كۆۋرۈكى، سېلمېر چۈشۈش + كىسىن مودۇللىرى.</p></div></div>'),
  ("s4","قىسىش ۋە بىكار قىلىش (§4.3): غايەت زور ئېگىزلىك ℳ دەل يوقىلىدۇ",
   '<div class="box build"><div class="formula">cov(y) ≤ n(ℳ − m·rem + ℒ), ind(y) ≤ d<sub>T</sub>I₀ ⟹ C غا قويغاندا d<sub>T</sub>ℳ بىكار بولىدۇ</div><p style="text-align:center"><b>تېئورېما 4.2 · ئاساسىي تەڭسىزلىك (*): m · rem ≤ f a log⁵ b</b></p></div>'),
  ("s4","قالدۇقنى قايتۇرۇش (§4.3): دەرىجە تېجەش",
   '<div class="box build"><h3>تېئورېما 4.3 · باش سان قالدۇقىنىڭ بىر تەرەپلىك چېكى</h3><div class="formula"><b>R<sub>q₀</sub>(y) ≤ y<sup>−1/2+ε</sup></b> (چوڭ y ئۈچۈن؛ بىر تەرەپلىك — ئۆلچەم 2.3 پەقەت شۇنى تەلەپ قىلىدۇ)</div><p>δ=min(1/200, ε/7)، B≥24/δ؛ پۈتۈن سان نۇقتىلىرىدىكى چەك، ئاندىن لىپشىتس ئاستا ئۆزگىرىش بىلەن ھەقىقىي سانغا كېڭەيتىلىدۇ.</p></div>'),
  ("s1","ئاخىرقى يېپىش (§§4.3 + 1.2)",
   '<div class="box build"><p>مودۇل كۆتۈرۈش q₀=18480q، d₀=q₀/2−1 ⟹ تېئورېما 2.3 دىن L(ρ,χ̃)≠0 ⟹ ئېيلېر ئامىللىرى ⟹ L(ρ,χ)≠0، يەنى ★؛ تەكلىپ 1.3 ئىككى تېئورېمىنى ياپىدۇ.</p></div>'),
 ],
 "final_t":"ئاخىرقى نىشان · تېئورېما 1.1 دىرىخلې GRH + تېئورېما 1.2 رىمان پەرەزى",
 "final":"★ + تەكلىپ 1.3 ⟹ كرىتىك بەلۋاغدىكى ھەر بىر نۆل Re s = 1/2 نى قانائەتلەندۈرىدۇ، ζ(s) نىڭ رىمان پەرەزىنىمۇ ئۆز ئىچىگە ئالىدۇ.",
 "foot":"مەنبەلەر: تېئورېما نومۇرلىرى، فورمۇلالار ۋە تۇراقلىقلار sdyy1990/riemann-hypothesis، GRH_Proof_EN.md §§1–7 بىلەن سېلىشتۇرۇپ تەكشۈرۈلدى؛ ئېقىم ئۈستى lsernau/grh-lean @ 72fead10. ئالدىنى ئالغان خاتالىقلار: ئاساسىي تەڭسىزلىك m·rem (mS ئەمەس)؛ قاپلاش (1−4/b²). بۇ بەت قولدا يېزىلغان ئەسلى قايتا قۇرۇش.",
}

def main():
    os.makedirs(os.path.join(ROOT,"assets"), exist_ok=True)
    with open(os.path.join(ROOT,"assets","style.css"),"w",encoding="utf-8") as f: f.write(CSS)
    with open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8") as f: f.write(GATEWAY)
    for code,_ in LANGS:
        d = os.path.join(ROOT,code); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d,"index.html"),"w",encoding="utf-8") as f: f.write(page(code, LOCALES[code]))
    print("built:", ", ".join(c for c,_ in LANGS))

if __name__ == "__main__":
    main()
