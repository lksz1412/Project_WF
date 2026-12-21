# 106 설치 전 선별·복구 모의
작업 사본 D:/Projects/Project_WF/_local_only/hud35, 서브 1명 정형 확인. 게임 경로는 읽기만. 원래 보존 경로 D:/Projects/Project_WF/_local_only/wf36-r67/backup, backup-verified.json. 지정된 파일 대조와 모의 복사만 맡는다. 실설치·인증·게임 입력 금지. 실제 충돌 발견 시 무단 변경 없이 반환. 36.2 계획, 요청 대장과 이미 정한 것, 마스터플랜의 늘 지킬 제약 및 이 발주 전문. 105에 이미 끝난 시험 반복 금지. 아래 명령을 PowerShell에서 그대로 실행(신규 출력 폴더가 이미 있으면 만들지 않고 보고). 106/work_log.md만 새로 만들어 명령은 이 발주를 가리키고 출력 판정 줄·읽은 범위·파일 수와 자체검수 1회 기록. 코드 작성 금지, 아래 지시대로 실제 해시를 대조하고 맞춰 복사하라. 승인 목록 밖 파일 이동·삭제 금지. 
| 곳 | 유형 | 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| 36 확정 제품·build.runtime_files | 입력·같은 경로 | 실파일 경로와 해시 전수 | 확인만 | 등록된 파일만 선별 |
| 게임과 backup | 기존 사본·보존 | 같은 파일명·해시 대조 | 확인만 | 복구용 기준 |
| staged / restore-test / restore-new / approved-install.json | 생성·소비·복원 | 아래 명령, 새 폴더에만 | 생성 | 107에서 총괄이 검증 후 사용 |
| 설정·이전 기록·다른 애드온 | 별도 영역 | 고정 목록 | 영향 없음 | 수정하지 않음 |
```powershell
@'
from pathlib import Path
import sys,json,hashlib,collections,os,re
root=Path('D:/Projects/Project_WF/_local_only/hud35')
live=Path('C:/Program Files (x86)/World of Warcraft/_forever_/Interface/AddOns')
work=Path('D:/Projects/Project_WF/_local_only/wf36-r67')
backup=work/'backup'
add=root/'Collection/AddOns'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
saved=json.load(open(work/'backup-verified.json'))
sys.path.insert(0,str(root/'Collection/tools'))
import build
assert set(build.RETIRED_THEMES)=={'devil2'}
willkeep={}
for name in ['!DevilForever_Core','DevilForever_Appearance','DevilForever_Skin_StatusStrip']:
 for rel,path in build.runtime_files(name,str(add/name))[0]:
  willkeep[name+'/'+rel]=sha(Path(path))
for k in saved:
 if k.startswith('PitBull4/Modules/Aura/'):willkeep[k]=sha(add/k)
replacements=[k for k in willkeep if k in saved and saved[k]!=willkeep[k]]
new=[k for k in willkeep if k not in saved]
retired=[k for k in saved if k not in willkeep]
print('changed',len(replacements),replacements)
print('new',len(new),collections.Counter('/'.join(s.split('/')[:4]) for s in new))
print('retired',len(retired),collections.Counter('/'.join(s.split('/')[:3]) for s in retired))
assert all('/devil2/' in k or k.endswith('/name_devil2.tga') for k in retired)
assert all('troll' in k or 'clear' in k for k in new)
assert all(sha(live/k)==sha(backup/k)==v for k,v in saved.items())
assert all(not (live/k).exists() for k in new)
print('current and backup intact',len(saved))

assert len(retired)==97
assert all(not (live/k).is_symlink() for k in willkeep)
assert len(new)==38 and not any('devil2' in k for k in willkeep)
assert len(replacements)==17
assert all(re.fullmatch(r'^(?:!DevilForever_Core/Theme\.lua|DevilForever_Appearance/(?:(?:Crests|WholeFrames|Composition|OrnamentsData)\.lua|Themes/(?:Crests/troll\.tga|(?:alliance|troll)/Whole/(?:fhd|qhd|uhd)/frame_(?:[1-9]|1[0-6])\.tga))|DevilForever_Skin_StatusStrip/(?:ThemeSwitcher\.lua|Media/ThemeSwitcher/(?:fhd|qhd|uhd)/name_troll\.tga)|PitBull4/Modules/Aura/Layout\.lua)$',k) for k in replacements+new)
assert len(set(k.casefold() for k in replacements+new+retired))==len(replacements+new+retired)
assert all((not (live/k).is_symlink()) and not any(d.is_symlink() or (hasattr(d, 'is_junction') and d.is_junction()) for d in (live/k).parents) for k in replacements+new+retired)
stage=work/'staged'
stage.mkdir(exist_ok=False)
from shutil import copy2
changes=[]
for k in sorted(replacements+new):
 target=stage/k;target.parent.mkdir(parents=True,exist_ok=True)
 copy2(add/k,target)
 assert sha(target)==willkeep[k]
 changes.append(dict(path=k,old=saved.get(k),new=willkeep[k]))
obsolete=[dict(path=k,old=saved[k]) for k in sorted(retired)]
restore=work/'restore-test'
restore.mkdir(exist_ok=False)
for item in changes+obsolete:
 k=item['path']
 dest=restore/k; dest.parent.mkdir(parents=True,exist_ok=True)
 if item.get('new'):copy2(stage/k,dest)
 if not item.get('old'):
  retiredcopy=work/'restore-new'/k
  retiredcopy.parent.mkdir(parents=True,exist_ok=True);dest.rename(retiredcopy)
  assert not dest.exists() and sha(retiredcopy)==item['new']
 else:
  copy2(backup/k,dest)
  assert sha(dest)==item['old']
with open(work/'approved-install.json','x',encoding='utf8') as f:json.dump(dict(copy=changes,retire=obsolete),f,indent=1)
print('stage and restore passed',len(changes),len(obsolete))

'@ | python -I -B -X utf8 -
```
이 작업은 포장과 복원용 복사만 한다. 계정 및 옵션 접근 금지. 검증 실패 시 숫자와 출력 포함해 반환.