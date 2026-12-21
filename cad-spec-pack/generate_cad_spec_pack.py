# -*- coding: utf-8 -*-
"""
HaloForge Signs — Parametric 3D CAD Engineering Spec Pack Generator (V6.16)
Generates real, geometrically watertight, millimeter-accurate 3D CAD models (.obj, .stl, .dxf)
for SketchUp 3D Warehouse, Rhino, AutoCAD, and GrabCAD Community Library.
All units: millimeters (mm).
"""

import math
import struct
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
OUT_DIR.mkdir(parents=True, exist_ok=True)


class MeshBuilder:
    def __init__(self, name: str):
        self.name = name
        self.verts = []       # list of (x, y, z)
        self.faces = []       # list of (group_name, (i0, i1, i2)) — 0-based triangle indices
        self.dxf_lines = []   # list of (layer, x1, y1, z1, x2, y2, z2)
        self.dxf_circles = [] # list of (layer, cx, cy, cz, r)

    def add_box(self, group: str, x0: float, y0: float, z0: float, dx: float, dy: float, dz: float, dxf_layer: str = "OUTLINE"):
        x1, y1, z1 = x0 + dx, y0 + dy, z0 + dz
        base = len(self.verts)
        pts = [
            (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),  # 0..3 bottom
            (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),  # 4..7 top
        ]
        self.verts.extend(pts)
        tris = [
            (0, 2, 1), (0, 3, 2),  # bottom (-Z)
            (4, 5, 6), (4, 6, 7),  # top (+Z)
            (0, 1, 5), (0, 5, 4),  # front (-Y)
            (2, 3, 7), (2, 7, 6),  # back (+Y)
            (0, 4, 7), (0, 7, 3),  # left (-X)
            (1, 2, 6), (1, 6, 5),  # right (+X)
        ]
        for a, b, c in tris:
            self.faces.append((group, (base + a, base + b, base + c)))
        self.dxf_lines.extend([
            (dxf_layer, x0, y0, 0.0, x1, y0, 0.0),
            (dxf_layer, x1, y0, 0.0, x1, y1, 0.0),
            (dxf_layer, x1, y1, 0.0, x0, y1, 0.0),
            (dxf_layer, x0, y1, 0.0, x0, y0, 0.0),
        ])

    def add_cylinder_z(self, group: str, cx: float, cy: float, z0: float, r: float, h: float, segs: int = 36, dxf_layer: str = "OUTLINE"):
        z1 = z0 + h
        c_bot = len(self.verts)
        self.verts.append((cx, cy, z0))
        c_top = len(self.verts)
        self.verts.append((cx, cy, z1))
        ring_bot = []
        ring_top = []
        for i in range(segs):
            ang = 2.0 * math.pi * i / segs
            px = cx + r * math.cos(ang)
            py = cy + r * math.sin(ang)
            ring_bot.append(len(self.verts))
            self.verts.append((px, py, z0))
            ring_top.append(len(self.verts))
            self.verts.append((px, py, z1))
        for i in range(segs):
            nxt = (i + 1) % segs
            b0, b1 = ring_bot[i], ring_bot[nxt]
            t0, t1 = ring_top[i], ring_top[nxt]
            self.faces.append((group, (c_bot, b1, b0)))
            self.faces.append((group, (c_top, t0, t1)))
            self.faces.append((group, (b0, b1, t1)))
            self.faces.append((group, (b0, t1, t0)))
        if dxf_layer:
            self.dxf_circles.append((dxf_layer, cx, cy, 0.0, r))

    def add_cylinder_y(self, group: str, cx: float, y0: float, cz: float, r: float, depth: float, segs: int = 48, dxf_layer: str = "OUTLINE"):
        """Cylinder with axis along Y (e.g., round blade sign disc facing +/-Y, projecting along +X)."""
        y1 = y0 + depth
        c_front = len(self.verts)
        self.verts.append((cx, y0, cz))
        c_back = len(self.verts)
        self.verts.append((cx, y1, cz))
        ring_f = []
        ring_b = []
        for i in range(segs):
            ang = 2.0 * math.pi * i / segs
            px = cx + r * math.cos(ang)
            pz = cz + r * math.sin(ang)
            ring_f.append(len(self.verts))
            self.verts.append((px, y0, pz))
            ring_b.append(len(self.verts))
            self.verts.append((px, y1, pz))
        for i in range(segs):
            nxt = (i + 1) % segs
            f0, f1 = ring_f[i], ring_f[nxt]
            b0, b1 = ring_b[i], ring_b[nxt]
            self.faces.append((group, (c_front, f0, f1)))
            self.faces.append((group, (c_back, b1, b0)))
            self.faces.append((group, (f0, b0, b1)))
            self.faces.append((group, (f0, b1, f1)))
        if dxf_layer:
            self.dxf_circles.append((dxf_layer, cx, cz, 0.0, r))

    def add_dxf_rect(self, layer: str, x0: float, y0: float, x1: float, y1: float):
        self.dxf_lines.extend([
            (layer, x0, y0, 0.0, x1, y0, 0.0),
            (layer, x1, y0, 0.0, x1, y1, 0.0),
            (layer, x1, y1, 0.0, x0, y1, 0.0),
            (layer, x0, y1, 0.0, x0, y0, 0.0),
        ])

    def export_all(self, stem: str):
        obj_lines = [
            f"# HaloForge Signs Architectural 3D Signage CAD Model: {self.name}",
            "# Units: Millimeters (mm) | https://haloforgesigns.com/",
            "# Spec Desk: sales@haloforgesigns.com",
            f"o {stem}",
        ]
        for x, y, z in self.verts:
            obj_lines.append(f"v {x:.3f} {y:.3f} {z:.3f}")
        cur_g = None
        for grp, (a, b, c) in self.faces:
            if grp != cur_g:
                obj_lines.append(f"g {grp}")
                cur_g = grp
            obj_lines.append(f"f {a + 1} {b + 1} {c + 1}")
        obj_path = OUT_DIR / f"{stem}.obj"
        obj_path.write_text("\n".join(obj_lines) + "\n", encoding="utf-8")

        header = f"HaloForge Signs {stem} (mm) https://haloforgesigns.com/".encode("ascii", errors="ignore")[:80].ljust(80, b" ")
        chunks = [header, struct.pack("<I", len(self.faces))]
        for _grp, (ia, ib, ic) in self.faces:
            ax, ay, az = self.verts[ia]
            bx, by, bz = self.verts[ib]
            cx, cy, cz = self.verts[ic]
            ux, uy, uz = bx - ax, by - ay, bz - az
            vx, vy, vz = cx - ax, cy - ay, cz - az
            nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
            nl = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
            chunks.append(struct.pack(
                "<12fH",
                nx / nl, ny / nl, nz / nl,
                ax, ay, az,
                bx, by, bz,
                cx, cy, cz,
                0,
            ))
        stl_path = OUT_DIR / f"{stem}.stl"
        stl_path.write_bytes(b"".join(chunks))

        dxf = [
            "0", "SECTION", "2", "HEADER",
            "9", "$INSUNITS", "70", "4",
            "0", "ENDSEC",
            "0", "SECTION", "2", "ENTITIES",
        ]
        for layer, x1, y1, z1, x2, y2, z2 in self.dxf_lines:
            dxf.extend([
                "0", "LINE", "8", layer,
                "10", f"{x1:.3f}", "20", f"{y1:.3f}", "30", f"{z1:.3f}",
                "11", f"{x2:.3f}", "21", f"{y2:.3f}", "31", f"{z2:.3f}",
            ])
        for layer, cx, cy, cz, r in self.dxf_circles:
            dxf.extend([
                "0", "CIRCLE", "8", layer,
                "10", f"{cx:.3f}", "20", f"{cy:.3f}", "30", f"{cz:.3f}",
                "40", f"{r:.3f}",
            ])
        dxf.extend(["0", "ENDSEC", "0", "EOF"])
        dxf_path = OUT_DIR / f"{stem}.dxf"
        dxf_path.write_text("\n".join(dxf) + "\n", encoding="utf-8")

        return {
            "stem": stem,
            "verts": len(self.verts),
            "tris": len(self.faces),
            "obj_bytes": obj_path.stat().st_size,
            "stl_bytes": stl_path.stat().st_size,
            "dxf_bytes": dxf_path.stat().st_size,
        }


def build_model_1_900mm_halo_letters():
    mb = MeshBuilder("900mm Halo-Lit 304 Stainless Channel Letter Assembly")
    stroke = 30.0
    cap_h = 180.0

    def add_stroke_bar(x0, y0, dx, dy):
        mb.add_box("Acrylic_10mm_Diffuser", x0, y0, 20.0, dx, dy, 10.0, dxf_layer="ACRYLIC_DIFFUSER")
        mb.add_box("Stainless304_30mm_Shell", x0, y0, 30.0, dx, dy, 30.0, dxf_layer="STAINLESS_304")

    add_stroke_bar(0, 0, stroke, cap_h)
    add_stroke_bar(140, 0, stroke, cap_h)
    add_stroke_bar(stroke, 75, 110, stroke)
    for sx, sy in [(15, 25), (15, 155), (155, 25), (155, 155)]:
        mb.add_cylinder_z("Standoff_20mm_M5", sx, sy, 0.0, 4.0, 20.0, segs=18, dxf_layer="DRILL_HOLES")

    add_stroke_bar(235, 0, stroke, cap_h)
    add_stroke_bar(385, 0, stroke, cap_h)
    add_stroke_bar(265, 150, 120, stroke)
    add_stroke_bar(265, 70, 120, stroke)
    for sx, sy in [(250, 25), (250, 155), (400, 25), (400, 155)]:
        mb.add_cylinder_z("Standoff_20mm_M5", sx, sy, 0.0, 4.0, 20.0, segs=18, dxf_layer="DRILL_HOLES")

    add_stroke_bar(480, 0, stroke, cap_h)
    add_stroke_bar(510, 0, 130, stroke)
    for sx, sy in [(495, 25), (495, 155), (615, 15)]:
        mb.add_cylinder_z("Standoff_20mm_M5", sx, sy, 0.0, 4.0, 20.0, segs=18, dxf_layer="DRILL_HOLES")

    add_stroke_bar(710, 0, stroke, cap_h)
    add_stroke_bar(870, 0, stroke, cap_h)
    add_stroke_bar(740, 150, 130, stroke)
    add_stroke_bar(740, 0, 130, stroke)
    for sx, sy in [(725, 25), (725, 155), (885, 25), (885, 155)]:
        mb.add_cylinder_z("Standoff_20mm_M5", sx, sy, 0.0, 4.0, 20.0, segs=18, dxf_layer="DRILL_HOLES")

    for wx in [85, 325, 495, 805]:
        mb.dxf_circles.append(("WIRE_EXIT_12V", wx, 90.0, 0.0, 4.0))

    return mb.export_all("HaloForge_900mm_HaloLit_304Stainless_ChannelLetter_Assembly")


def build_model_2_500mm_round_blade():
    mb = MeshBuilder("500mm Round Double-Sided Illuminated Blade Sign Assembly")
    mb.add_box("Steel_Wall_Flange_6mm", 0.0, -40.0, -90.0, 6.0, 80.0, 180.0, dxf_layer="FLANGE")
    for by in [-24.0, 24.0]:
        for bz in [-68.0, 68.0]:
            mb.add_box("Flange_M8_Bolts", 6.0, by - 5.0, bz - 5.0, 8.0, 10.0, 10.0, dxf_layer="BOLTS")
            mb.dxf_circles.append(("BOLT_CENTERS", 3.0, bz, 0.0, 5.0))
    mb.add_box("Steel_Projection_Arm_90mm", 6.0, -22.0, -22.0, 94.0, 44.0, 44.0, dxf_layer="ARM")
    mb.add_cylinder_y("Stainless304_500mm_Cabinet", 340.0, -40.0, 0.0, 250.0, 80.0, segs=64, dxf_layer="CABINET_500MM")
    mb.add_cylinder_y("PushThrough_Acrylic_FaceA", 340.0, -46.0, 0.0, 180.0, 6.0, segs=48, dxf_layer="ACRYLIC_LOGO")
    mb.add_cylinder_y("PushThrough_Acrylic_FaceB", 340.0, 40.0, 0.0, 180.0, 6.0, segs=48, dxf_layer="ACRYLIC_LOGO")
    mb.add_dxf_rect("PROJECTION_ENVELOPE_590MM", 0.0, -250.0, 590.0, 250.0)
    return mb.export_all("HaloForge_500mm_Round_Illuminated_BladeSign_FlangeAssembly")


def build_model_3_900mm_acrylic_wood_slat():
    mb = MeshBuilder("900mm Pre-Wired Clear Acrylic Backing Panel for Wood Slat Walls")
    mb.add_box("Clear_Cast_Acrylic_10mm_Panel", 0.0, 0.0, 20.0, 900.0, 260.0, 10.0, dxf_layer="ACRYLIC_PANEL")
    for sx in [40.0, 440.0, 840.0]:
        for sy in [28.0, 232.0]:
            mb.add_cylinder_z("Stainless_Barrel_Standoffs_20mm", sx, sy, 0.0, 8.0, 20.0, segs=24, dxf_layer="STANDOFFS_6X")
            mb.add_cylinder_z("Stainless_Standoff_Caps", sx, sy, 30.0, 8.0, 5.0, segs=24, dxf_layer="")
    mb.add_cylinder_z("Single_12V_Wire_Exit_Sleeve", 460.0, 130.0, -15.0, 4.0, 35.0, segs=18, dxf_layer="WIRE_EXIT_GAP")
    mb.add_box("PreWired_304Steel_Logo_Icon", 90.0, 65.0, 30.0, 130.0, 130.0, 30.0, dxf_layer="LOGO_3D_METAL")
    mb.add_box("PreWired_304Steel_Wordmark", 265.0, 85.0, 30.0, 545.0, 90.0, 30.0, dxf_layer="LOGO_3D_METAL")
    for i in range(23):
        x_slat = i * 40.0 + 6.5
        mb.add_dxf_rect("REF_WOOD_SLATS_27MM", x_slat, -30.0, x_slat + 27.0, 290.0)
    return mb.export_all("HaloForge_900mm_PreWired_AcrylicBackingPanel_WoodSlatBridge")


def main():
    results = [
        build_model_1_900mm_halo_letters(),
        build_model_2_500mm_round_blade(),
        build_model_3_900mm_acrylic_wood_slat(),
    ]
    for r in results:
        print(
            f"[CAD OK] {r['stem']} | verts={r['verts']} tris={r['tris']} | "
            f"OBJ={r['obj_bytes']:,}B STL={r['stl_bytes']:,}B DXF={r['dxf_bytes']:,}B"
        )


if __name__ == "__main__":
    main()
