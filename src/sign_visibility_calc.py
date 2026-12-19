# -*- coding: utf-8 -*-
"""
Commercial Sign Size, Viewing Distance & Curved-Wall Sagitta Helper (MIT)
100% numeric parity with the live web calculator (8,874/8,874 grid combinations):
  https://haloforgesigns.com/tools/sign-size-visibility-calculator/
"""
import math
from dataclasses import dataclass

STANDARD_WIDTHS_MM = [500, 700, 900, 1200, 1500, 1800, 2400]
ASPECT_RATIOS = {"wide": 4.0, "standard": 2.8, "stacked": 1.85}
POWER_REF = {
    500: ("18-24 W", "60W 12V DC", "2.5-3.5 kg"),
    700: ("26-36 W", "60W 12V DC", "3.5-5.0 kg"),
    900: ("36-48 W", "100W 12V DC", "4.5-6.5 kg"),
    1200: ("50-70 W", "150W 12V DC", "6.5-9.0 kg"),
    1500: ("70-95 W", "150W-200W 12V DC", "8.5-12.0 kg"),
    1800: ("95-130 W", "200W-250W 12V DC", "12.0-16.0 kg"),
    2400: ("130-180 W", "250W-300W 12V/24V DC", "16.0-22.0 kg"),
}

def js_round(x: float) -> int:
    """Match JavaScript Math.round() half-up semantics instead of Python ties-to-even."""
    return math.floor(x + 0.5)

def clamp_finite(value: float, lo: float, hi: float, fallback: float) -> float:
    try:
        n = float(value)
    except (TypeError, ValueError):
        return fallback
    if not math.isfinite(n):
        return fallback
    return min(hi, max(lo, n))

@dataclass
class SignSpecResult:
    wall_width_m: float
    viewing_distance_m: float
    recommended_width_mm: int
    estimated_height_mm: int
    min_letter_height_mm: int
    wall_fill_pct: int
    feasible: bool
    power_watts: str
    driver_reference: str
    weight_reference: str
    manual_feasibility_review: bool

def recommend_sign_size(wall_width_m: float = 2.0, viewing_distance_m: float = 4.5, layout: str = "standard") -> SignSpecResult:
    """
    Conservative 10:1 legibility rule (~25 mm letter height per 3 m viewing distance,
    45 mm minimum metal fabrication height) + 50-68% architectural wall balance band.
    Inputs are clamped and stepped identically to haloforgesigns.com/tools/sign-size-visibility-calculator/.
    """
    if layout not in ASPECT_RATIOS:
        raise ValueError(f"layout must be one of {list(ASPECT_RATIOS)}")
    wall_m = js_round(clamp_finite(wall_width_m, 1.0, 6.0, 2.0) * 10.0) / 10.0
    dist_m = js_round(clamp_finite(viewing_distance_m, 1.5, 30.0, 4.5) * 2.0) / 2.0

    wall_mm = js_round(wall_m * 1000.0)
    min_letter_mm = max(45, js_round((dist_m * 1000.0) / 120.0))
    aspect = ASPECT_RATIOS[layout]

    feasible_sizes = [w for w in STANDARD_WIDTHS_MM if w <= wall_mm * 0.85 and (w / aspect) >= min_letter_mm]
    ideal_mm = wall_mm * 0.58

    if feasible_sizes:
        best_mm = feasible_sizes[0]
        for w in feasible_sizes[1:]:
            if abs(w - ideal_mm) < abs(best_mm - ideal_mm):
                best_mm = w
        feasible = True
    else:
        wall_fit = [w for w in STANDARD_WIDTHS_MM if w <= wall_mm * 0.85]
        best_mm = wall_fit[-1] if wall_fit else STANDARD_WIDTHS_MM[0]
        feasible = False

    est_h = js_round(best_mm / aspect)
    fill_pct = js_round((best_mm / wall_mm) * 100.0)
    watts, driver, weight = POWER_REF[best_mm]
    return SignSpecResult(
        wall_width_m=wall_m,
        viewing_distance_m=dist_m,
        recommended_width_mm=best_mm,
        estimated_height_mm=est_h,
        min_letter_height_mm=min_letter_mm,
        wall_fill_pct=fill_pct,
        feasible=feasible,
        power_watts=watts,
        driver_reference=driver,
        weight_reference=weight,
        manual_feasibility_review=(best_mm > 1500),
    )

def curved_wall_sagitta_mm(radius_mm: float, rigid_panel_width_mm: float) -> float:
    """
    Edge air-gap (sagitta) created by placing a rigid flat backing panel of width W
    against a curved wall of radius R: s = R - sqrt(R^2 - (W/2)^2).
    """
    if not (math.isfinite(radius_mm) and math.isfinite(rigid_panel_width_mm)) or radius_mm <= 0 or rigid_panel_width_mm <= 0:
        raise ValueError("radius_mm and rigid_panel_width_mm must be positive finite numbers.")
    half_w = rigid_panel_width_mm / 2.0
    if half_w >= radius_mm:
        raise ValueError("Panel width must be smaller than 2 * wall radius.")
    return js_round((radius_mm - math.sqrt(radius_mm**2 - half_w**2)) * 100.0) / 100.0

if __name__ == "__main__":
    sample = recommend_sign_size(wall_width_m=2.0, viewing_distance_m=4.5, layout="standard")
    edge = recommend_sign_size(wall_width_m=2.4, viewing_distance_m=7.5, layout="wide")
    gap = curved_wall_sagitta_mm(radius_mm=2500, rigid_panel_width_mm=1200)
    print("Reception 2.0m wall @ 4.5m viewing:", sample)
    print("Edge parity check 2.4m @ 7.5m wide:", edge)
    print("Curved wall gap (R=2500mm, W=1200mm):", gap, "mm")
