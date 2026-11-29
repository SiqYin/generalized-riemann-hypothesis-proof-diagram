[English](./README.md) · [简体中文](./README.zh-CN.md) · [繁體中文](./README.zh-TW.md) · [粵語](./README.yue.md) · [日本語](./README.ja.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Español](./README.es.md) · [العربية](./README.ar.md) · [עברית](./README.he.md) · [ئۇيغۇرچە](./README.ug.md)

# Hipótesis de Riemann generalizada — Diagrama de la prueba

## 🙏 Agradecimientos y fuente

**Gracias al repositorio original [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis)** — y a los autores y colaboradores en los que se apoya — **por convertir la prueba de la hipótesis de Riemann generalizada (GRH) en una forma autónoma, en lenguaje natural y legible por humanos** (`GRH_Proof_EN.md` / `GRH_Proof_ZH.md`, §§1–7), con una guía de correspondencia en Lean 4. Sin esa prueba legible en lenguaje natural, un diagrama de una sola página como este sería imposible.

**Este repositorio se basa en ese trabajo previo.** A partir de la prueba en lenguaje natural creamos **un diagrama de la prueba en una sola página**: todo el desarrollo de la prueba de la GRH — reducción analítica, datos admisibles sobre un cuerpo CM ciclotómico, teoremas A / B / C, la cancelación en la desigualdad maestra y el cierre final — dibujado en una página, **con cada parte del diagrama enlazada directamente a la sección correspondiente de la prueba original**.

Cadena de crédito: exposición en lenguaje natural [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) · código Lean 4 simplificado [lsernau/grh-lean](https://github.com/lsernau/grh-lean) @ `72fead10` · formalización original en Lean 4 del 2026-11-20: Levent Alpöge & Claude.

> **Límite de validez (leer primero):** este diagrama presenta fielmente la cadena de prueba *tal como la afirma el repositorio original*; no es una verificación independiente. El propio repositorio declara que su texto en lenguaje natural fue generado por un LLM, **sin revisión de ningún matemático humano y sin garantía**; afirma que lo único rigurosamente comprobado es el código Lean 4 que pasa el núcleo de Lean (solo los tres axiomas estándar `propext`, `Classical.choice`, `Quot.sound`, sin `sorry`), con reproducción independiente mediante con-leche y reconstrucción completa desde el código fuente. No concluya, solo por este diagrama, que la GRH esté establecida en el sentido de la revisión por pares.

## 🌐 El diagrama (sitio web)

**Sitio:** https://siqyin.github.io/generalized-riemann-hypothesis-proof-diagram/ (también en *About → Website* de este repositorio)

El sitio presenta el diagrama en **11 idiomas** — English, 简体中文, 繁體中文, 粵語, 日本語, Français, Deutsch, Español, العربية, עברית, ئۇيغۇرچە (el árabe, el hebreo y el uigur se muestran en espejo, de derecha a izquierda). La pasarela encamina a cada visitante automáticamente, en este orden de prioridad (del lado del cliente, pues GitHub Pages es estático):

1. **Elección manual guardada** — siempre prioritaria;
2. **Idioma del navegador / del dispositivo** — si algún idioma preferido del sistema está entre los admitidos para el encaminamiento automático, el visitante va directamente a él y se salta la capa IP (el uigur es la excepción: nunca se selecciona automáticamente, solo con un clic manual);
3. **Detección de VPN** — si la conexión se detecta como VPN/proxy/Tor (marcas de inteligencia IP, o zona horaria de China continental combinada con una IP de salida fuera de China), el visitante es dirigido al **chino simplificado**, antes de cualquier encaminamiento por país IP;
4. **País IP** — Francia → Français; Alemania, Austria → Deutsch; China continental → 简体中文; Hong Kong, Macao → 粵語 (cantonés, en caracteres tradicionales); Taiwán → 繁體中文; Japón → 日本語; **España y Sudamérica (excepto Brasil) → Español**; Israel → עברית; países de lengua árabe oficial de Oriente Medio y el Norte de África → العربية;
5. **Por defecto** — todos los demás casos → English.

El selector manual de cada página prevalece siempre sobre el encaminamiento automático (la elección se recuerda). Nota: en un alojamiento puramente estático, la detección de VPN es de mejor esfuerzo: una salida VPN bien disimulada puede no ser marcada.

## 🗺️ Contenido del diagrama

0. **Objetivo y primera reducción** — Teorema 1.1 (GRH de Dirichlet), Teorema 1.2 (HR); la Proposición 1.3 (ecuación funcional) reduce todo a la no anulación en el semiplano derecho `Re s > 1/2 ⟹ L(s, χ) ≠ 0`.
1. **Reducción analítica (§2)** — representación de Mellin/Laplace (Teo. 2.1), separación de twists cuadráticos + lema unilateral de Landau (Lema 2.2), decaimiento logarítmico (Teo. 2.5), criterio unilateral sin ceros (Teo. 2.3).
2. **La arena (§3)** — datos admisibles sobre el cuerpo CM ciclotómico `E = K(ζ_{q₁})`, conjunto disperso de Behrend `Φ_b`, niveles `M, N`, espacio objetivo `V_Y`, fórmula del producto del retículo torcido (Teo. 3.4); identidad del resto `rem = a[|Φ_b|(R_{q₀}(x) − R_{q₀}(x₁)) + |Φ_a|R₁(x₁)]` (Prop. 4.1).
3. **Los tres pilares** — Teorema A (§5, generación por formas enteras cortas), Teorema B (§6, cobertura `(1 − 4/b²)d_T` con pocos trasladados), Teorema C (§7, cota inferior `d_T(ℳ − 3ℒ) ≤ c + 2δ` para bases largas).
4. **La pinza (§4.3)** — el término enorme `d_Tℳ` se cancela exactamente, dando la desigualdad maestra **Teorema 4.2: `m · rem ≤ f a log⁵ b`**.
5. **Ahorro en potencia (§4.3)** — Teorema 4.3: cota unilateral `R_{q₀}(y) ≤ y^(−1/2+ε)`.
6. **Cierre** — elevación del módulo `q₀ = 18480q`, Teorema 2.3, factores de Euler, y la Proposición 1.3 concluye los Teoremas 1.1 y 1.2.

Cada parte numerada del diagrama enlaza directamente con la sección correspondiente (§1–§7) del texto de prueba original; todo el recuadro es el enlace, y se oscurece al pasar el cursor.

## 🔎 Encontrar este repositorio

Riemann hypothesis proof · Riemann hypothesis natural language proof · readable Riemann hypothesis proof · Generalized Riemann Hypothesis proof · GRH proof diagram · Dirichlet L-function proof · Riemann zeta function · one-page proof · proof map · Lean 4 formalization · hipótesis de Riemann demostración

## 📁 Estructura

- `docs/` — sitio de GitHub Pages: `index.html` es la pasarela de idioma; `en/`, `zh-cn/`, `zh-tw/`, `yue/`, `ja/`, `fr/`, `de/`, `es/`, `ar/`, `he/`, `ug/` contienen las once versiones del diagrama.
- `tools/build_site.py` — el generador del sitio, escrito a mano; las once lenguas se producen desde una sola fuente y se mantienen sincronizadas.

## Licencia y atribución

El diagrama y el código del sitio de este repositorio pueden leerse y compartirse **con atribución a la prueba original**: al reutilizarlo, acredite y enlace [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) (y su propio origen, `lsernau/grh-lean` @ `72fead10`, Alpöge & Claude). El texto de prueba subyacente pertenece a sus respectivos autores.
