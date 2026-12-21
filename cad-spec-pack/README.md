# Architectural 3D Signage CAD Spec Pack (1:1 Millimeter Scale)

Open-source architectural CAD geometry and a zero-dependency Python 3D mesh generator (`generate_cad_spec_pack.py`) exporting **exact 1:1 millimeter (`mm`) scale** `.obj` (material-grouped for SketchUp, Rhino, Blender), watertight binary `.stl`, and AutoCAD R12 `.dxf` drawings for 304 stainless steel backlit lobby signs, double-sided projecting blade signs, and acoustic wood slat wall mounting assemblies.

- **Specification Desk**: [HaloForge Signs](https://haloforgesigns.com/) (`sales@haloforgesigns.com`)
- **Free Sign Size & Viewing Distance Calculator (10:1 Rule)**: https://haloforgesigns.com/tools/sign-size-visibility-calculator/
- **Free Logo Stroke Manufacturability Checker (12 mm Rule)**: https://haloforgesigns.com/tools/backlit-logo-manufacturability-checker/
- **Printable Electrician & Contractor Spec Sheet (100V / 110V / 230V AC -> 12V DC)**: https://haloforgesigns.com/specs/installation-electrical-spec/

---

## Included Architectural Assemblies

### 1. 900 mm (35.4 in) Halo-Lit 304 Stainless Reverse Channel Letter Assembly
- **Key Dimensions**: 900 mm overall width x 180 mm cap height x 30 mm return shell (`Stainless304_30mm_Shell`) + 10 mm CNC frosted cast acrylic rear diffuser (`Acrylic_10mm_Diffuser`) + 20 mm M5 stainless wall standoffs (`Standoff_20mm_M5`) = **60 mm total wall projection**.
- **Reference Cost & Spec Matrix**: https://haloforgesigns.com/guides/36-inch-backlit-metal-logo-sign-price/

### 2. 500 mm (19.7 in) Round Double-Sided Illuminated Blade Sign & 4-Bolt Wall Flange
- **Included Ready-to-Open 2D Permit Envelope DXF**: [`HaloForge_500mm_Round_Illuminated_BladeSign_FlangeAssembly.dxf`](./HaloForge_500mm_Round_Illuminated_BladeSign_FlangeAssembly.dxf)
- **Key Dimensions**: Ø 500 mm x 80 mm deep 304 stainless steel cabinet + dual 6 mm raised push-through acrylic faces + welded 90 mm projection arm + 180 x 80 x 6 mm 4-bolt steel wall flange = **590 mm exact total projection from finished facade**.
- **Reference Specs & Permit Checklist**:
  - https://haloforgesigns.com/products/20-inch-round-illuminated-blade-sign/
  - https://haloforgesigns.com/uk/round-projecting-sign-500mm-illuminated-uk/
  - https://haloforgesigns.com/guides/projecting-blade-sign-permit-drawings/

### 3. 900 mm Pre-Wired Clear Cast Acrylic Backing Panel (Acoustic Wood Slat Wall Bridge)
- **Key Dimensions**: 900 x 260 x 10 mm crystal-clear cast acrylic bridge panel spanning standard 27 mm acoustic oak slats / 13 mm PET felt gaps (40 mm pitch) with 6 perimeter 20 mm stainless barrel standoffs centered on wood slats (40 / 440 / 840 mm) and one concealed rear 12V wire exit sleeve aligned inside the 13 mm PET felt gap.
- **Reference Mounting Guide**:
  - https://haloforgesigns.com/guides/backlit-logo-sign-wood-slat-wall/
  - https://haloforgesigns.com/products/pre-wired-halo-lit-letters-acrylic-panel/

---

## Generate All 3 Watertight `.obj`, `.stl`, and `.dxf` Assemblies Locally

Requires only Python 3.8+ (zero third-party dependencies):

```bash
python generate_cad_spec_pack.py
```

Running the script generates all three 1:1 millimeter `.obj`, binary `.stl`, and AutoCAD R12 `.dxf` files in the current directory.

## License
MIT License — free for commercial interior designers, architects, shopfitters, and permit drawings.
