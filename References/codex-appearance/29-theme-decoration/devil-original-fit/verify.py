"""Check saved approval PNGs and the read-only product boundary."""
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image
import render

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def main():
    boundary = json.loads((HERE/"boundary-before.json").read_text(encoding="utf8"))
    before = boundary["tracked_sha256"]
    assert len(before)==boundary["tracked_file_count"]==971
    assert boundary["baseline_commit"].startswith("9ae0bb62")
    text_paths = set(boundary["normalize_crlf_to_lf"])
    changed = []
    for path,digest in before.items():
        assert "\\" not in path
        data = (ROOT/path).read_bytes()
        if path in text_paths:
            data = data.replace(b"\r\n",b"\n")
        if hashlib.sha256(data).hexdigest()!=digest:
            changed.append(path)
    assert not changed,changed
    fixtures = json.loads((HERE/"verification-fixtures.json").read_text(encoding="utf8"))
    for name,digest in fixtures["pet_PNG_sha256"].items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest
    source_checks = {}
    for theme in ("devil","alliance"):
        original = np.asarray(Image.open(ROOT/f"References/codex-appearance/22/racial-masters/{theme}-whole.png").convert("RGBA"))
        saved = np.asarray(Image.open(HERE/f"{theme}-pet-removed.png").convert("RGBA"))
        difference = np.any(original!=saved,axis=2)
        difference[:230,370:856] = False
        assert not difference.any()
        source_checks[theme] = dict(saved_RGBA_outside_edit_diff=0,pixels_below_y230_changed=0)
    geometry = json.loads((HERE.parent/"geometry.json").read_text(encoding="utf8"))["presets"]
    drawing = {r["preset"]:r for r in json.loads((HERE/"checks.json").read_text(encoding="utf8"))["runs"]}
    source = Image.open(HERE/"devil-pet-removed.png").convert("RGBA")
    runs = []
    for preset,v in geometry.items():
        art = np.asarray(Image.open(HERE/f"{preset}-art-overlay.png").convert("RGBA"))
        top = v["surface_bounds"]["top"]
        fixture = fixtures["lower_housing"][preset]
        assert [art.shape[1],art.shape[0]]==fixture["image_size"]
        lower = v["surface_bounds"]["split"]+v["border"]-top
        assert lower==fixture["lower_start_row"]
        assert hashlib.sha256(art[lower:].tobytes()).hexdigest()==fixture["lower_RGBA_sha256"],(preset,"lower fixed housing unchanged")
        ox,oy,ox2,oy2 = map(int,v["desired_surround_outer"])
        for panel in v["panels"].values():
            x1,y1,x2,y2 = panel["inner"]
            area = art[y1-top:y2-top,x1:x2]
            colour = area[0,0]
            assert colour[3]==92 and np.all(area==colour)
        x1,y1,x2,y2 = v["upper"]
        assert not art[y1-top:y2-top,x1:x2].any()
        x1,y1,x2,y2 = v["aux"]
        aux = art[y1-top:y2-top,x1:x2].copy()
        overlap = max(0,y2-oy)
        if overlap:
            aux[-overlap:] = 0
        assert not aux.any()
        b = v["border"]
        assert min(art[oy2-b//2-top,x,3] for x in (ox,ox2-1))>=150
        piece_width = drawing[preset]["shoulder_native"][0]
        assert drawing[preset]["shoulder_position"][0]==0
        assert drawing[preset]["shoulder_position"][2]+piece_width==v["screen"][0]
        assert drawing[preset]["official_end_box_excess_pixels"]==0
        seam = {}
        if piece_width<ox:
            for x in (ox,ox2-b):
                assert not art[oy+b-top:oy2-b-top,x:x+b].any()
            span = v["screen"][0]-2*piece_width
            straight = source.resize((span,96),Image.Resampling.LANCZOS,box=(260,244,1912,340))
            for name,x in (("left_connector",ox-1),("left_centre",ox),("right_centre",ox2-1),("right_connector",ox2)):
                u = x-piece_width
                rim = straight.crop((u,0,u+1,18)).resize((1,b),Image.Resampling.LANCZOS)
                face = straight.crop((u,18,u+1,96)).resize((1,v["surface_bounds"]["split"]+b-oy2),Image.Resampling.LANCZOS)
                expected = np.concatenate((np.asarray(rim),np.asarray(face)),axis=0)[:,0,:]
                underlay = Image.new("RGBA",(1,len(expected)))
                for panel_name,panel in v["panels"].items():
                    px1,py1,px2,py2 = panel["outer"]
                    if px1<=x<px2:
                        frame = render.frame(source,render.PANELS[panel_name],(px2-px1,py2-py1),b)
                        underlay.alpha_composite(frame.crop((x-px1,0,x-px1+1,b)),(0,py1-(oy2-b)))
                underlay.alpha_composite(Image.fromarray(expected[:,None,:]))
                expected = np.asarray(underlay)[:,0,:]
                actual = art[oy2-b-top:v["surface_bounds"]["split"]+b-top,x]
                assert np.array_equal(actual,expected),(preset,name,"actual saved RGBA must equal continuous source")
            for name,x in (("left",ox),("right",ox2)):
                delta = np.abs(art[oy2-b-top:v["surface_bounds"]["split"]+b-top,x-1,:3].astype(int)
                              -art[oy2-b-top:v["surface_bounds"]["split"]+b-top,x,:3].astype(int))
                seam[name] = dict(actual_adjacent_RGB_max=int(delta.max()),actual_adjacent_RGB_mean=round(float(delta.mean()),4),continuous_source_composite_RGBA_diff=0)
        runs.append(dict(preset=preset,saved_flat_window_RGBA=colour.tolist(),saved_button_RGBA_diff=0,
            saved_aux_RGBA_diff_except_existing_rim=0,curve_end_box_excess=0,actual_join_checks=seam,
            lower_housing_RGBA_diff=0,connector_present=piece_width<ox,no_intermediate_column=True if piece_width<ox else None))
    report = dict(boundary_files=len(before),outside_directory_hash_changes=changed,
                  source_saved_checks=source_checks,native_saved_checks=runs,pet_PNG_hash_changes=0,
                  baseline_commit=boundary["baseline_commit"],historical_untracked_files_not_gated=48,
                  index_dependency=False,lower_fixed_fixtures=3)
    (HERE/"final-checks.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
    print(f"PASS boundary files={len(before)} changed=0; saved source outside-edit RGBA=0; native PNG gates=3")


if __name__=="__main__":
    main()
