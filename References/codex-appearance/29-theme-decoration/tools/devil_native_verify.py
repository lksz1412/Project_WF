"""Check actual Devil product parts, frozen alpha and production Lua composition."""
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image,ImageChops
import devil_native_fit as g

HERE=g.HERE
LUMA=np.array([.299,.587,.114])


def read(preset,name):
    errors,image=g.runtime.hud_parts.read_tga(g.APPEARANCE/f"Themes/devil/Parts/{preset}/{name}.tga")
    assert not errors
    return image


def seam(data,axis=1):
    values=np.asarray(data,dtype=float)
    if axis==0:values=values.transpose(1,0,2)
    d=np.abs(np.diff(values,axis=1)).mean(axis=(0,2))
    median=float(np.median(d));limit=median*2+8
    return d,limit


def main():
    own=json.loads((HERE/"ornaments.json").read_text(encoding="utf8"))["themes"]["devil"]
    shared=json.loads((HERE.parent/"ornaments.json").read_text(encoding="utf8"))["themes"]["devil"]
    assert own==shared,"shared Devil manifest differs"
    records=[]
    for preset,v in g.GEOMETRY.items():
        b=v["border"];cap=v["part_sizes"]["cap"];W,H=v["screen"];top=v["surface_bounds"]["top"];split=v["surface_bounds"]["split"];sy=v["status"][1]-split
        files=list((g.APPEARANCE/f"Themes/devil/Parts/{preset}").glob('*.tga'));assert len(files)==16
        parts={name:read(preset,name) for name in g.PARTS["required"]};alpha_diff={};luma={};strip_checks={}
        for name,image in parts.items():
            base=g.baseline(preset,name);a=np.asarray(image.getchannel('A'));old=np.asarray(base.getchannel('A'))
            if name.startswith('band_cap'):a=a[g.SIZES[preset][name]['height']-b:];old=old[g.SIZES[preset][name]['height']-b:]
            elif name=='band_fill':a=a[g.SIZES[preset][name]['height']-b-4:];old=old[g.SIZES[preset][name]['height']-b-4:]
            diff=int(np.count_nonzero(a!=old));assert diff==0,(preset,name,'fixed alpha',diff);alpha_diff[name]=diff
            size=g.SIZES[preset][name]
            if size.get('tile'):
                problems=g.runtime.hud_parts.strip_problems(image,size);assert not problems,(preset,name,problems)
                area=np.asarray(image.crop((0,0,size['width'],size['height'])))
                first,last=(area[:,0],area[:,-1]) if size['tile']=='x' else (area[0],area[-1])
                distinct=not np.array_equal(first,last);assert distinct,(preset,name,'duplicated repeat column')
                strip_checks[name]=dict(seam_ramp_problems=0,first_last_distinct=distinct)
            if name in ('deck_fill','deck_cap_left','deck_cap_right'):
                rgb=np.asarray(image.crop((0,sy,size['width'],size['height']-1)))[:,:,:3]
                spread=float(np.ptp(rgb@LUMA));assert spread<=40,(preset,name,spread);luma[name]=spread
        rivet=np.asarray(parts['rivet'].crop((0,0,v['part_sizes']['rivet'],v['part_sizes']['rivet'])).getchannel('A'))
        assert np.array_equal(rivet,rivet.T) and np.array_equal(rivet,rivet[::-1]) and np.array_equal(rivet,rivet[:,::-1])
        joint=np.asarray(parts['deck_joint'].getchannel('A'));assert np.count_nonzero(joint[50]==255)==2*b+2
        band=np.asarray(parts['band_fill'].getchannel('A'))[:v['part_sizes']['band']-b-4,:256];clear=float(np.mean(band==0));assert clear>=.75
        lower_y=int(v['desired_surround_outer'][1])-v['surface_bounds']['top']+round(144*cap/260)
        neck={}
        for side in ('left','right'):
            cap_art=np.asarray(parts['band_cap_'+side]);fill_art=np.asarray(parts['band_fill']);edge=cap_art[lower_y:v['part_sizes']['band']-b,cap-1 if side=='left' else 0]
            target=fill_art[lower_y:v['part_sizes']['band']-b,0 if side=='left' else (v['screen'][0]-2*cap-1)%256]
            assert np.array_equal(edge[:,3],target[:,3]),(preset,side,'cap neck alpha seam')
            delta=float(np.abs(edge.astype(float)-target.astype(float)).mean());assert delta<=8,(preset,side,'cap neck RGBA seam',delta);neck[side]=dict(alpha_diff=0,RGBA_difference=delta,limit=8)
        placed,surround,plan=g.runtime.runtime('devil',preset)
        outer=surround['groups'][0]['outer'];assert [outer[k] for k in ('x1','y1','x2','y2')]==v['desired_surround_outer']
        for p in placed:
            size=g.SIZES[preset][p['part']];assert p['width']<=size['width'] and p['height']<=size['height']
            assert 0<=p['x'] and 0<=p['y'] and p['x']+p['width']<=W and p['y']+p['height']<=H
        image=g.layer(preset,placed);a=np.asarray(image);saved=Image.open(HERE/f'{preset}-actual-parts-rgba.png').convert('RGBA');assert saved.tobytes()==image.tobytes()
        for panel in v['panels'].values():
            x1,y1,x2,y2=panel['inner'];area=a[y1-top:y2-top,x1:x2];assert np.all(area==area[0,0]) and area[0,0,3]==92
        x1,y1,x2,y2=v['upper'];assert not a[y1-top:y2-top,x1:x2].any()
        x1,y1,x2,y2=v['aux'];aux=a[y1-top:y2-top,x1:x2].copy();overlap=max(0,y2-int(outer['y1']))
        if overlap:aux[-overlap:]=0
        assert not aux.any(),'pet/aux ink'
        ox,oy,ox2,oy2=map(int,v['desired_surround_outer']);mid=(oy+oy2)//2
        for box in ((ox,mid,ox+b,mid+1),(ox2-b,mid,ox2,mid+1),((ox+ox2)//2,oy,(ox+ox2)//2+1,oy+b),((ox+ox2)//2,oy2-b,(ox+ox2)//2+1,oy2)):
            x1,y1,x2,y2=box;assert np.all(a[y1-top:y2-top,x1:x2,3]==255),'missing surround side'
        perimeter={}
        for name,box in (('left',(ox,oy+b,ox+b,oy2-b)),('right',(ox2-b,oy+b,ox2,oy2-b)),('top',(ox+b,oy,ox2-b,oy+b)),('bottom',(ox+b,oy2-b,ox2-b,oy2))):
            x1,y1,x2,y2=box;edge=a[y1-top:y2-top,x1:x2,3];assert np.all(edge==255),(preset,name,'continuous outline');perimeter[name]=int(edge.size)
        seam_rows={};joints=[]
        for label,rows in (('band_bottom',(split-b-top,split-top)),('deck_top',(split-top,split+b-top))):
            pixels=a[rows[0]:rows[1]];d,limit=seam(pixels)
            positions=[cap]+list(range(cap+256,W-cap,256))+[W-cap]
            measured=[dict(x=x,difference=float(d[x-1]),limit=limit) for x in positions];assert all(r['difference']<=limit for r in measured),(preset,label,measured)
            seam_rows[label]=measured
            for centre in v['joints']:
                for x in (centre-b-1,centre+b+1):
                    delta=float(d[x-1]);assert delta<=limit,(preset,label,'joint contact',x,delta,limit);joints.append(dict(rail=label,x=x,difference=delta,limit=limit))
        corner_contacts=[]
        for suffix in ('tl','tr','bl','br'):
            corner=np.asarray(parts['surround_corner_'+suffix].crop((0,0,b,b)))
            right=suffix.endswith('r');bottom=suffix.startswith('b')
            h_edge=np.asarray(parts['surround_edge_'+('bottom' if bottom else 'top')].crop((0,0,64,b)))
            v_edge=np.asarray(parts['surround_edge_'+('right' if right else 'left')].crop((0,0,b,64)))
            for name,cross,target in (('horizontal',corner[:,0 if right else -1],h_edge[:,0]),('vertical',corner[0 if bottom else -1],v_edge[0])):
                delta=float(np.abs(cross.astype(float)-target.astype(float)).mean());assert delta<=8,(preset,suffix,name,delta);corner_contacts.append(dict(corner=suffix,axis=name,difference=delta,limit=8))
        ornament=Image.new('RGBA',image.size);orn_rows=[]
        for e in own[preset]:
            errors,art=g.runtime.hud_parts.read_tga(g.APPEARANCE/e['file']);assert not errors and list(art.size)==e['canvas'];assert e['canvas']==[1<<(e['width']-1).bit_length(),1<<(e['height']-1).bit_length()]
            mask=art.getchannel('A');assert not mask.crop((e['width'],0,art.width,art.height)).getbbox();assert not mask.crop((0,e['height'],art.width,art.height)).getbbox()
            x=e['offset'][0]+(W if e['anchor'].endswith('right') else 0);y=split+e['offset'][1];assert x>=0 and x+e['width']<=W and top<=y and y+e['height']<=split+3*b
            assert x+e['width']<= (160,214,320)[('fhd','qhd','uhd').index(preset)] or x>=W-(160,214,320)[('fhd','qhd','uhd').index(preset)]
            ornament.alpha_composite(art.crop((0,0,e['width'],e['height'])),(x,y-top));orn_rows.append(dict(anchor=e['anchor'],protected_overlap=0,box_excess=0))
        protected=[v['desired_surround_outer'],v['aux'],v['status']]+[p['inner'] for p in v['panels'].values()]
        for x1,y1,x2,y2 in protected:assert not ornament.getchannel('A').crop((int(x1),int(y1)-top,int(x2),int(y2)-top)).getbbox()
        endmask=np.asarray(ornament.getchannel('A'))>0;assert np.all(a[:,:,3][endmask]==255),'end must stay on existing metal'
        combined=image.copy();combined.alpha_composite(ornament)
        upper=np.asarray(combined.getchannel('A'))[:v['ribbon'][1]-top].copy();eligible=np.ones(upper.shape,bool);eligible[max(0,oy-top):min(upper.shape[0],oy2-top),ox:ox2]=False
        composed_clear=float(np.mean(upper[eligible]==0));assert composed_clear>=.75
        for p in ('deck_fill','deck_cap_left','deck_cap_right','deck_joint'):
            sz=g.SIZES[preset][p];assert parts[p].getchannel('A').crop((0,sy,sz['width'],sz['height'])).tobytes()==g.baseline(preset,p).getchannel('A').crop((0,sy,sz['width'],sz['height'])).tobytes()
        records.append(dict(preset=preset,fixed_alpha_diff=alpha_diff,status_luma_spread=luma,band_body_clear=clear,composed_body_clear=composed_clear,actual_side_midpoint_alpha=255,continuous_outline_opaque_pixels=perimeter,status_x100_y4_alpha=int(a[v['status'][1]+4-top,100,3]),cap_neck_seams=neck,strip_checks=strip_checks,seam_rows=seam_rows,joint_contacts=joints,corner_contacts=corner_contacts,ornaments=orn_rows,actual_TGA_RGBA_match=True))
    before=json.loads((HERE/'boundary-before.json').read_text(encoding='utf8'));changes=[]
    for path,digest in before.items():
        if '/Themes/devil/Parts/' in path or '/Themes/devil/Ornaments/' in path:continue
        if hashlib.sha256((g.ROOT/path).read_bytes()).hexdigest()!=digest:changes.append(path)
    assert not changes,changes
    common={}
    for preset in g.GEOMETRY:
        common[preset]={}
        for name in ('deck_fill','deck_joint','rivet','surround_edge_top','surround_edge_left'):
            groups={}
            for theme in g.runtime.hud_parts.THEMES:
                errors,art=g.runtime.hud_parts.read_tga(g.APPEARANCE/f'Themes/{theme}/Parts/{preset}/{name}.tga');assert not errors
                digest=hashlib.sha256(art.getchannel('A').tobytes()).hexdigest();groups.setdefault(digest,[]).append(theme)
            common[preset][name]=list(groups.values())
    (HERE/'checks.json').write_text(json.dumps(dict(runs=records,outside_product_changes=changes,shared_Devil_manifest_matches=True,cross_theme_alpha_groups_read_only=common),indent=2)+'\n',encoding='utf8')
    print('PASS native Devil 3 presets; fixed alpha=0;16parts;side255;status162/joint255;protection0;seams;round rivet;actual TGA match')


if __name__=='__main__':main()
