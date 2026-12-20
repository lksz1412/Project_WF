import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from PIL import Image

HAND = Path(__file__).resolve().parent
ROOT = HAND.parents[4]
BASE = HAND.parent / '98' / 'base'
V = Path('C:/Users/lksz1/.codex/visualizations/2026/12/20/01a293be-61ce-7ad3-9767-15ee8600293c')
UNTOUCHED = ['devil', 'human', 'gnome', 'nightelf', 'skyborne', 'skyborne-horde']
THEMES = UNTOUCHED + ['orc', 'tauren', 'horde', 'alliance', 'undead', 'dwarf', 'troll']


def relative(path):
    if path.is_relative_to(V):
        return 'external/visualizations/' + path.relative_to(V).as_posix()
    return Path(os.path.relpath(path, ROOT)).as_posix()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    with Image.open(path) as image:
        return np.array(image.convert('RGBA')), image.mode


def contrast(rgb):
    c = rgb.astype(float) / 255
    linear = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    lum = linear @ np.array([.2126, .7152, .0722])
    ordered = np.sort(lum.ravel())
    p95 = float(ordered[int(np.ceil(len(ordered) * .95)) - 1])
    return {'luminance_p95': p95, 'white_contrast_p95': 1.05 / (.05 + p95)}


def region(a, rect):
    x0, y0, x1, y1 = rect
    return a[y0:y1, x0:x1]


def alpha(a):
    values, counts = np.unique(a[..., 3], return_counts=True)
    return {'min': int(values[0]), 'max': int(values[-1]),
            'histogram': {str(int(v)): int(n) for v, n in zip(values, counts)}}


def differences(a, b, mask=None):
    pixels = np.any(a != b, axis=2)
    if mask is None:
        mask = np.ones(pixels.shape, dtype=bool)
    delta = np.abs(a.astype(np.int16) - b.astype(np.int16))
    return {'rgba_pixels': int(np.count_nonzero(pixels & mask)),
            'alpha_pixels': int(np.count_nonzero((a[..., 3] != b[..., 3]) & mask)),
            'max_rgb_channel_delta': int(delta[..., :3][mask].max()) if mask.any() else 0}


def source_and_allowed(theme, preset, g):
    h, w, e, b = g['height'], g['width'], g['edge'], g['border']
    x, y = np.meshgrid(np.arange(w), np.arange(h))
    sides = (x < e) | (x >= w - e)
    wide_sides = (x < e + 60) | (x >= w - e - 60)
    allowed = np.zeros((h, w), dtype=bool)
    source_path = BASE / f'{theme}-{preset}.png'
    if theme in UNTOUCHED:
        return read(source_path)[0], source_path, allowed
    if theme in ['orc', 'tauren', 'horde']:
        if theme == 'horde' or preset == 'fhd':
            rail = g['bar'][3] + (8 if preset == 'uhd' else 4)
            allowed |= sides & (y < rail)
            if theme == 'horde':
                allowed |= wide_sides & (y < g['bar'][1] - b)
        if preset == 'fhd' and theme != 'horde':
            allowed |= sides & (y >= 118) & (y < 125)
        if theme == 'tauren':
            allowed |= y >= g['bottom'] + b
        return read(source_path)[0], source_path, allowed
    paths = {'alliance': f'alliance-bc/{preset}-layout.png',
             'undead': 'alliance-bc/undead-no-caps.png',
             'dwarf': 'dwarf-orc-concepts/dwarf-base.png',
             'troll': 'theme-review-troll/troll-frame.png'}
    if theme == 'troll' and preset != 'uhd':
        return None, V / paths[theme], None
    if theme == 'alliance' or preset == 'uhd':
        source_path = V / paths[theme]
        full = read(source_path)[0]
        source = full[g['yStart']:g['yStart'] + h, :w].copy()
    else:
        source = read(source_path)[0]
    if theme == 'undead' and preset == 'uhd':
        source[:216] = read(BASE / 'undead-uhd.png')[0][:216]
    if theme == 'alliance':
        gap = 2 if preset == 'uhd' else 1
        l, t, r, bottom = g['bar']
        ring = (x >= l-gap) & (x < r+gap) & (y >= t-gap) & (y < bottom+gap)
        ring &= (x < l) | (x >= r) | (y < t) | (y >= bottom)
        allowed |= ring | ((y < g['top']) & ((x < e+b) | (x >= w-e-b)))
    elif preset != 'uhd':
        allowed |= sides & (y < g['bar'][3])
        allowed |= wide_sides & (y < g['bar'][1] - b)
    elif theme == 'dwarf':
        allowed |= (y >= 96) & (y < 192) & (((x >= 229) & (x < 439)) | ((x >= 3401) & (x < 3587)))
    elif theme == 'troll':
        allowed |= (y >= 69) & (y < 214) & (((x >= 6) & (x < 443)) | ((x >= w-443) & (x < w-6)))
    if theme in ['alliance', 'undead']:
        for k in [0, 1, 4]:
            l, r = g['cols'][k]
            allowed |= (y >= g['top']) & (y < g['bottom']) & (x >= l) & (x < r)
    if theme == 'undead':
        for k in range(4):
            allowed |= (y >= g['top']) & (y < g['bottom']) & (x >= g['cols'][k][1]) & (x < g['cols'][k+1][0])
    return source, source_path, allowed


def measure(theme, preset, g):
    path = ROOT / 'Codex/results/theme-fidelity-35' / theme / preset / 'hud.png'
    a, mode = read(path)
    h, w = a.shape[:2]
    source, source_path, allowed = source_and_allowed(theme, preset, g)
    row = {'theme': theme, 'preset': preset, 'path': relative(path), 'sha256': sha(path),
           'native_size': [w, h], 'expected_size': [g['width'], g['height']], 'source_mode': mode,
           'dimensions_pass': [w, h] == [g['width'], g['height']], 'alpha': alpha(a),
           'dominos_nonzero_alpha_pixels': int(np.count_nonzero(region(a, g['bar'])[..., 3]))}
    status = a[g['bottom']+g['border']:g['bottom']+g['border']+g['stat']]
    row['status'] = {**alpha(status), **contrast(status[..., :3])}
    row['status_pass'] = row['status']['min'] == 255 and row['status']['white_contrast_p95'] >= 4.5
    row['chat'] = []
    for k in [0, 1, 4]:
        l, r = g['cols'][k]
        panel = a[g['top']:g['bottom'], l:r]
        chat = {'column': k, 'rect': [l, g['top'], r, g['bottom']], 'alpha': alpha(panel)}
        chat['gray_composites'] = {}
        for gray in [128, 192, 255]:
            opacity = panel[..., 3:4].astype(float)/255
            rgb = panel[..., :3].astype(float)*opacity + gray*(1-opacity)
            chat['gray_composites'][str(gray)] = contrast(rgb)
        row['chat'].append(chat)
    row['alliance_chat176_pass'] = all(c['alpha']['min'] == c['alpha']['max'] == 176 for c in row['chat']) if theme == 'alliance' else None
    boundary_rects = [[0, g['top'], g['border'], g['bottom']],
                      [w-g['border'], g['top'], w, g['bottom']],
                      [0, g['bar'][3], w, g['top']],
                      [0, g['bottom'], w, g['bottom']+g['border']]]
    boundary_rects += [[g['cols'][k][1], g['top'], g['cols'][k+1][0], g['bottom']] for k in range(4)]
    row['boundaries'] = [{'rect': r, 'alpha': alpha(region(a, r)),
                          'zero_alpha_pixels': int(np.count_nonzero(region(a, r)[..., 3] == 0)),
                          'nonopaque_pixels': int(np.count_nonzero(region(a, r)[..., 3] != 255))} for r in boundary_rects]
    row['panel_boundaries_pass'] = all(b['zero_alpha_pixels'] == 0 for b in row['boundaries'])
    aux = region(a, g['aux'])
    yy = np.arange(g['aux'][1], g['aux'][3])[:, None]
    existing_rail = (yy >= g['bar'][1] - g['border']) & (yy < g['bar'][1])
    if source is not None:
        existing_rail = region(source, g['aux'])[..., 3] > 0
    row['aux'] = {'rect': g['aux'], 'nonzero_alpha_pixels': int(np.count_nonzero(aux[..., 3])),
                  'existing_design_rail_pixels': int(np.count_nonzero((aux[..., 3] > 0) & existing_rail)),
                  'ornament_pixels_outside_design_rail': int(np.count_nonzero((aux[..., 3] > 0) & ~existing_rail)),
                  'nonzero_rows': [int(y + g['aux'][1]) for y in range(aux.shape[0]) if np.any(aux[y, :, 3] > 0)],
                  'classification': 'Existing source design rail; added nonzero pixels counted separately.'}
    row['preservation_source'] = relative(source_path)
    if source is not None:
        row['source_comparison'] = differences(a, source)
        row['outside_designated_changes'] = differences(a, source, ~allowed)
        row['aux']['changed_rgba_pixels_vs_source'] = differences(aux, region(source, g['aux']))['rgba_pixels']
        row['aux']['new_nonzero_alpha_pixels_vs_source'] = int(np.count_nonzero((aux[..., 3] > 0) & (region(source, g['aux'])[..., 3] == 0)))
    else:
        row['outside_designated_changes'] = None
        row['source_comparison_note'] = 'New native material assembly; no approved lower-resolution master. Exact RGBA assembly/PNG gates recorded in 100/work_log.md.'
    row['action_map'] = []
    for k in [2, 3]:
        l, r = g['cols'][k]
        panel = a[g['top']:g['bottom'], l:r]
        expected = 0 if theme == 'alliance' else 92
        item = {'column': k, 'rect': [l, g['top'], r, g['bottom']],
                'permitted_background_alpha': expected,
                'unexpected_alpha_pixels': int(np.count_nonzero(panel[..., 3] != expected))}
        if source is not None:
            item['rgba_difference_vs_source'] = differences(panel, source[g['top']:g['bottom'], l:r])['rgba_pixels']
        row['action_map'].append(item)
    if theme in UNTOUCHED:
        row['original_copy_sha256_match'] = sha(path) == sha(source_path)
    if theme in ['alliance', 'undead', 'dwarf', 'troll'] and preset == 'uhd':
        before_path = HAND.parent / '100/before' / f'{theme}.png'
        before = read(before_path)[0]
        gap = 2
        x, y = np.meshgrid(np.arange(w), np.arange(h))
        l, t, r, bottom = g['bar']
        rim = (x >= l-gap) & (x < r+gap) & (y >= t-gap) & (y < bottom+gap)
        rim &= (x < l) | (x >= r) | (y < t) | (y >= bottom)
        row['original_4k_before'] = {'path': relative(before_path), 'all': differences(a, before),
                                     'outside_dominos_rim': differences(a, before, ~rim)}
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-directory', type=Path, required=True)
    args = parser.parse_args()
    args.run_directory.mkdir(parents=True, exist_ok=True)
    geometry = json.loads((HAND.parent / '98/geometry.json').read_text(encoding='utf-8-sig'))
    rows = [measure(t, p, g) for t in THEMES for p, g in geometry.items()]
    protected = json.loads((HAND.parent / '98/protected.json').read_text(encoding='utf-8-sig'))
    mismatches, missing = [], []
    for name, expected in protected.items():
        path = Path(name)
        if not path.is_file():
            missing.append(name)
        elif sha(path) != expected:
            mismatches.append(name)
    checks = {'row_count': len(rows), 'source_roots': {'external/visualizations': V.as_posix()},
              'protected_files': len(protected), 'protected_missing': missing,
              'protected_hash_mismatches': mismatches, 'actual_game_tested': False,
              'transparent_variant': 'No blank HUD asset; presentation deferred to Step102.',
              'exceptions': []}
    for row in rows:
        reasons = []
        for key in ['dimensions_pass', 'status_pass', 'panel_boundaries_pass']:
            if not row[key]:
                reasons.append(key)
        if row['dominos_nonzero_alpha_pixels']:
            reasons.append('dominos_nonzero_alpha')
        if row['alliance_chat176_pass'] is False:
            reasons.append('alliance_chat176')
        if row['aux']['ornament_pixels_outside_design_rail']:
            reasons.append('aux_ornament')
        if any(p['unexpected_alpha_pixels'] for p in row['action_map']):
            reasons.append('action_map_alpha')
        if row['outside_designated_changes'] and row['outside_designated_changes']['rgba_pixels']:
            reasons.append('outside_designated_rgba')
        if 'original_4k_before' in row and row['original_4k_before']['outside_dominos_rim']['rgba_pixels']:
            reasons.append('before_4k_outside_rim_rgba')
        row['exceptions'] = reasons
        if reasons:
            checks['exceptions'].append({'theme': row['theme'], 'preset': row['preset'], 'reasons': reasons})
        print(f"{row['theme']}/{row['preset']} size={row['dimensions_pass']} opening={row['dominos_nonzero_alpha_pixels']} status={row['status']['white_contrast_p95']:.6f} alpha={row['status']['min']} auxOrnament={row['aux']['ornament_pixels_outside_design_rail']} exceptions={','.join(reasons) or 'none'}")
    checks['all_gates_pass'] = len(rows) == 39 and not missing and not mismatches and not checks['exceptions']
    for name, data in [('metrics.json', rows), ('checks.json', checks)]:
        (HAND / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"MEASURED rows={len(rows)} protected={len(protected)} missing={len(missing)} mismatched={len(mismatches)} exceptions={len(checks['exceptions'])}")
    print('PASS all quantitative gates' if checks['all_gates_pass'] else 'EXCEPTIONS recorded; no image modified')


if __name__ == '__main__':
    main()
