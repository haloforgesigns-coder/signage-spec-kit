# Commercial Signage Specification Kit (`signage-spec-kit`)

Open-source **architectural signage sizing formulas, curved-wall sagitta geometry, and mounting cross-section SVG diagrams** for interior designers, retail fit-out contractors, salon/clinic studios, and storefront planners.

Maintained by **[HaloForge Signs](https://haloforgesigns.com/)** — an architectural signage design & specification studio.

> **Interactive Web Tools (Free, No Sign-Up Required)**
> - **[Commercial Sign Size & Visibility Calculator (EN / DE / JA)](https://haloforgesigns.com/tools/sign-size-visibility-calculator/)** — compute letter height, architectural wall fill %, and width-based 12V LED driver sizing with a 1-page printable contractor brief.
> - **[Interactive 3D Backlit Sign Studio](https://haloforgesigns.com/customizer/)** — test brushed 304 stainless steel, PVD gold, matte finishes, and warm/neutral halo glow on wall surfaces.

---

## 1. Core Engineering Formulas

### A. Conservative 10:1 Viewing-Distance Legibility Rule
For commercial reception logos and storefronts, a reliable conservative planning baseline is:

- **Imperial**: `1 inch` of primary letter height per `10 feet` of viewing distance
- **Metric**: `25 mm` of primary letter height per `3 meters` of viewing distance
- **Minimum stainless fabrication height**: `45 mm` (to house internal 12V LED modules and rear mounting pins cleanly)
- **Balanced wall proportion**: `50% – 68%` of reception desk or feature wall width (`<= 85%` maximum physical fit)

### B. Curved Reception Wall Sagitta Gap Formula
Mounting a rigid flat backing panel of width `W` onto a curved wall of radius `R` creates an edge air-gap `s`:

```text
s = R - sqrt(R^2 - (W / 2)^2)
```

| Wall Radius (`R`) | Rigid Panel Width (`W`) | Edge Air-Gap (`s`) | Recommended Mounting Method |
| :---: | :---: | :---: | :--- |
| `2,000 mm` | `1,200 mm` | **`92.1 mm`** | Individual pin-mounted letters (avoid rigid flat plate) |
| `2,500 mm` | `1,200 mm` | **`73.07 mm`** | Individual pin-mounted letters + curved drilling template |
| `3,000 mm` | `900 mm` | **`33.94 mm`** | Individual pin-mounted letters or custom rolled backplate |

Full technical notes: [Halo-Lit Letters on Curved Reception Walls](https://haloforgesigns.com/guides/halo-lit-letters-curved-reception-wall/)

### C. Width-Based 12V DC LED Load & Driver Planning Table

| Sign Overall Width | Typical LED Load | Reference 12V DC Driver | Indicative Weight |
| :---: | :---: | :---: | :---: |
| `500 mm (20")` | `18–24 W` | `60W 12V DC` | `2.5–3.5 kg` |
| `700 mm (28")` | `26–36 W` | `60W 12V DC` | `3.5–5.0 kg` |
| `900 mm (35")` | `36–48 W` | `100W 12V DC` | `4.5–6.5 kg` |
| `1,200 mm (47")` | `50–70 W` | `150W 12V DC` | `6.5–9.0 kg` |
| `1,500 mm (59")` | `70–95 W` | `150W–200W 12V DC` | `8.5–12.0 kg` |
| `1,800 mm+ (71"+)` | `95–180 W` | `200W–300W` *(manual feasibility review)* | `12.0–22.0 kg` |

---

## 2. Open-Source Mounting & Spec Diagrams (`diagrams/`, MIT License)

All diagrams below are clean standalone SVGs free to reference in architectural fit-out notes or client briefs (attribution appreciated):

| Diagram File | Engineering Problem Solved | Full Reference Guide |
| :--- | :--- | :--- |
| [`wood-slat-wall-halo-sign-section.svg`](diagrams/wood-slat-wall-halo-sign-section.svg) | Avoiding PET acoustic felt studs & hiding 12V cables behind wood slats | [Backlit Logo on Acoustic Wood Slat Wall](https://haloforgesigns.com/guides/backlit-logo-sign-wood-slat-wall/) |
| [`sign-letter-height-viewing-distance.svg`](diagrams/sign-letter-height-viewing-distance.svg) | Matching letter height to reception or street viewing distance | [Sign Size & Visibility Calculator](https://haloforgesigns.com/tools/sign-size-visibility-calculator/) |
| [`curved-wall-logo-radius-chord.svg`](diagrams/curved-wall-logo-radius-chord.svg) | Calculating sagitta edge gap on curved clinic & hotel desks | [Curved Reception Wall Signage Guide](https://haloforgesigns.com/guides/halo-lit-letters-curved-reception-wall/) |
| [`halo-sign-polished-stone-reflection.svg`](diagrams/halo-sign-polished-stone-reflection.svg) | Eliminating LED dot hotspots & minimizing stone drilling on marble/quartz | [Backlit Logo on Polished Marble Wall](https://haloforgesigns.com/guides/backlit-logo-sign-marble-wall/) |
| [`prewired-acrylic-logo-backing.svg`](diagrams/prewired-acrylic-logo-backing.svg) | 4–8 point removable clear acrylic panel for leased salon suites | [Salon & Studio Reception Signs](https://haloforgesigns.com/industries/salon-signs/) |
| [`projecting-sign-bracket-site-survey.svg`](diagrams/projecting-sign-bracket-site-survey.svg) | Pre-order facade bracket & brick-cavity survey for blade signs | [UK 500mm Round Projecting Sign Spec](https://haloforgesigns.com/uk/round-projecting-sign-500mm-illuminated-uk/) · [AU Blade Sign Guide](https://haloforgesigns.com/au/illuminated-blade-signs-australia/) |
| [`trimless-vs-trim-cap-channel-letters.svg`](diagrams/trimless-vs-trim-cap-channel-letters.svg) | Comparing architectural trimless stainless returns vs. traditional trim cap | [Trimless vs. Trim-Cap Channel Letters](https://haloforgesigns.com/guides/trimless-vs-trim-cap-channel-letters/) |
| [`reverse-channel-letter-cross-section.svg`](diagrams/reverse-channel-letter-cross-section.svg) | Internal standoff, frosted diffuser & 304 stainless return anatomy | [Halo-Lit 3D Metal Signs](https://haloforgesigns.com/products/halo-lit-metal-signs/) |

---

## 3. Quick Code Usage (`Python` & `JavaScript`)

Both modules implement identical half-up rounding and input bounds (`wall_width_m`: `1.0–6.0 m`, `viewing_distance_m`: `1.5–30.0 m`) verified across all **8,874** grid combinations against the live web calculator.

### Python (`src/sign_visibility_calc.py`)
```python
from src.sign_visibility_calc import recommend_sign_size, curved_wall_sagitta_mm

spec = recommend_sign_size(wall_width_m=2.0, viewing_distance_m=4.5, layout="standard")
print(spec)

gap = curved_wall_sagitta_mm(radius_mm=2500, rigid_panel_width_mm=1200)
print(f"Edge gap: {gap} mm")  # 73.07 mm
```

### JavaScript ESM (`src/sign_visibility_calc.js`)
```js
import { recommendSignSize, curvedWallSagittaMm } from './src/sign_visibility_calc.js';

const spec = recommendSignSize({ wallWidthM: 2.4, viewingDistanceM: 7.5, layout: 'wide' });
console.log(spec);
console.log('Curved gap (mm):', curvedWallSagittaMm(2500, 1200)); // 73.07
```

---

## License
MIT License — free for commercial architects, sign installers, and interior designers to fork, cite, or embed in internal specification workflows.
