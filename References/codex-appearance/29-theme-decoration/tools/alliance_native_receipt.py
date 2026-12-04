"""Record the R46 Alliance product boundary and native artwork measurements."""
import json

import numpy as np
from PIL import Image

import devil_redraw as pack
import alliance_native_pack as native


def main():
    pack.configure("alliance")
    start = json.loads((pack.HERE/"r46-start.json").read_text(encoding="utf8"))
    changed, outside = [], []
    current = {}
    for relative, before in start["products"].items():
        after = pack.digest((pack.ROOT/relative).read_bytes())
        current[relative] = after
        if before != after:
            changed.append(relative)
            if "/Themes/alliance/" not in relative:
                outside.append(relative)
    assert not outside, outside
    records = json.loads((pack.HERE/"sources.json").read_text(encoding="utf8"))
    rows = []
    for record in records:
        preset = record["preset"]
        proof = native.verify_record(record, pack)
        assert proof["passed"], proof
        source = native.NativeSource(preset, pack)
        v = pack.GEOMETRY[preset]
        border, split = v["border"], v["surface_bounds"]["split"]
        status_y = v["status"][1]-split
        labels = {r["label"]: r for r in record["materials"]["native_crops"]}
        ends = []
        for side in ("left","right"):
            raw = source.image.crop(tuple(labels["end-"+side]["source_box"]))
            packaged = Image.open(pack.HERE/f"{preset}-support-{side}.png").convert("RGBA")
            assert raw.tobytes() == packaged.tobytes()
            ends.append(dict(side=side,size=list(raw.size),rgba_different_pixels=0,scale=[1,1]))
        errors, joint = pack.runtime.hud_parts.read_tga(pack.APPEARANCE/f"Themes/alliance/Parts/{preset}/deck_joint.tga")
        assert not errors
        joint = np.array(joint)
        post = np.array(source.image.crop(tuple(labels["divider-post"]["source_box"])))
        offset = (pack.SIZES[preset]["deck_joint"]["width"]-post.shape[1])//2
        one = joint[border:status_y-border,offset:offset+post.shape[1],:3]
        two = post[border:status_y-border,:,:3]
        assert np.array_equal(one,two), "native post body changed"
        layer, _, _, _ = pack.actual_layer(preset)
        top = v["surface_bounds"]["top"]
        actual = np.array(layer)
        status = actual[v["status"][1]-top:v["status"][3]-top]
        residues = {}
        for background in (0,255):
            alpha = status[:,:,3:4]/255.
            composite = status[:,:,:3]*alpha+background*(1-alpha)
            values = []
            for centre in v["joints"]:
                for x in (centre-border-1,centre+border+1):
                    values.append(float(np.abs(composite[:-1,x]-composite[:-1,x-1]).mean()))
            residues[str(background)] = dict(mean_rgb_difference=float(np.mean(values)),maximum_rgb_difference=max(values))
        checks = json.loads((pack.HERE/"checks.json").read_text(encoding="utf8"))
        measurements = [r for r in checks["measurements"] if r["check"].startswith(preset+"-")]
        rows.append(dict(preset=preset,source=record["source"],source_sha256=record["source_sha256"],
                         mask_sha256=source.mask_sha,native_materials=proof["native_materials"],
                         resampling_attempts=proof["resampling_attempts"],ends=ends,
                         native_post_body_rgb_different_pixels=0,bridge_rows=record["native"]["bridge_source_rows"],
                         status_finish=record["materials"]["status_finish"],
                         status_alpha_values=np.unique(status[:,:,3]).astype(int).tolist(),
                         final_status_row_fully_opaque=bool(np.all(status[-1,:,3]==255)),
                         fixed_opacity_joint_residual=residues,measurements=measurements))
    report = dict(request="R46",theme="alliance",baseline=start["baseline"],product_files=len(current),
                  changed_files=len(changed),changed=changed,outside_changed=outside,
                  unchanged_other_products=len(current)-57,
                  product_sha256=current,records=rows,game_observed=False,
                  scope="One-time R46 comparison; not a permanent freeze in normal verification",
                  alpha_note="deck_joint is opaque throughout; status backdrop is 162 except final line255. Residual backdrop-dependent seams are measured without changing either mask.")
    pack.save_json(pack.HERE/"r46-native-delivery.json",report)
    print("R46_NATIVE_RECEIPT products",len(current),"changed",len(changed),"outside",len(outside),"native_presets",len(rows),"resampling_attempts",sum(r["resampling_attempts"] for r in rows))


if __name__ == "__main__":
    main()
