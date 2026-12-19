/**
 * Commercial Sign Size, Viewing Distance & Curved-Wall Sagitta Helper (MIT)
 * 100% numeric parity with the live web calculator (8,874/8,874 grid combinations):
 *   https://haloforgesigns.com/tools/sign-size-visibility-calculator/
 */

export const STANDARD_WIDTHS_MM = [500, 700, 900, 1200, 1500, 1800, 2400];
export const ASPECT_RATIOS = { wide: 4.0, standard: 2.8, stacked: 1.85 };
export const POWER_REF = {
  500: { watts: '18-24 W', driver: '60W 12V DC', weight: '2.5-3.5 kg' },
  700: { watts: '26-36 W', driver: '60W 12V DC', weight: '3.5-5.0 kg' },
  900: { watts: '36-48 W', driver: '100W 12V DC', weight: '4.5-6.5 kg' },
  1200: { watts: '50-70 W', driver: '150W 12V DC', weight: '6.5-9.0 kg' },
  1500: { watts: '70-95 W', driver: '150W-200W 12V DC', weight: '8.5-12.0 kg' },
  1800: { watts: '95-130 W', driver: '200W-250W 12V DC', weight: '12.0-16.0 kg' },
  2400: { watts: '130-180 W', driver: '250W-300W 12V/24V DC', weight: '16.0-22.0 kg' },
};

function clampFinite(value, lo, hi, fallback) {
  const n = Number(value);
  return Number.isFinite(n) ? Math.min(hi, Math.max(lo, n)) : fallback;
}

export function recommendSignSize({ wallWidthM = 2.0, viewingDistanceM = 4.5, layout = 'standard' } = {}) {
  const aspect = ASPECT_RATIOS[layout];
  if (!aspect) throw new Error(`Invalid layout: ${layout}`);
  const wallM = Math.round(clampFinite(wallWidthM, 1.0, 6.0, 2.0) * 10) / 10;
  const distM = Math.round(clampFinite(viewingDistanceM, 1.5, 30.0, 4.5) * 2) / 2;

  const wallMm = Math.round(wallM * 1000);
  const minLetterMm = Math.max(45, Math.round((distM * 1000) / 120));
  const feasible = STANDARD_WIDTHS_MM.filter((w) => w <= wallMm * 0.85 && w / aspect >= minLetterMm);
  const idealMm = wallMm * 0.58;

  let bestMm;
  let isFeasible = true;
  if (feasible.length > 0) {
    bestMm = feasible.reduce((acc, w) => (Math.abs(w - idealMm) < Math.abs(acc - idealMm) ? w : acc), feasible[0]);
  } else {
    isFeasible = false;
    const fit = STANDARD_WIDTHS_MM.filter((w) => w <= wallMm * 0.85);
    bestMm = fit.length > 0 ? fit[fit.length - 1] : STANDARD_WIDTHS_MM[0];
  }

  return {
    wallWidthM: wallM,
    viewingDistanceM: distM,
    recommendedWidthMm: bestMm,
    estimatedHeightMm: Math.round(bestMm / aspect),
    minLetterHeightMm: minLetterMm,
    wallFillPct: Math.round((bestMm / wallMm) * 100),
    feasible: isFeasible,
    manualFeasibilityReview: bestMm > 1500,
    ...POWER_REF[bestMm],
  };
}

export function curvedWallSagittaMm(radiusMm, rigidPanelWidthMm) {
  if (!Number.isFinite(radiusMm) || !Number.isFinite(rigidPanelWidthMm) || radiusMm <= 0 || rigidPanelWidthMm <= 0) {
    throw new Error('radiusMm and rigidPanelWidthMm must be positive finite numbers.');
  }
  const halfW = rigidPanelWidthMm / 2;
  if (halfW >= radiusMm) throw new Error('Panel width must be less than 2 * radius.');
  return Math.round((radiusMm - Math.sqrt(radiusMm ** 2 - halfW ** 2)) * 100) / 100;
}
