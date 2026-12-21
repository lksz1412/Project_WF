# 109 패치 생성과 대조
작업 사본에서 PowerBar.lua의 14행 추가와 AltManaBar.lua 원본 복원, 기존 PitBull4.patch에 변경이 없음을 확인했다. 입력부터 생성 사본·검사기까지의 범위는 brief.md의 지도와 같다. patches.py 1행부터 끝까지 검토했다. Git 배포 도구를 이용하는 기존 104 방식으로 다음 명령을 실행했다.
```powershell
$ErrorActionPreference='Stop';Set-Location -LiteralPath 'D:/Projects/Project_WF/_local_only/hud35';$env:Path="C:\Program Files\Git\usr\bin;"+$env:Path
if((git branch --show-current) -ne "codex/theme-fidelity-35"){throw "wrong worktree"}
if (git diff --name-only HEAD -- Collection/patches/PitBull4.patch){throw "patch already changed"}
python -I -B -X utf8 -c "import runpy,os,tempfile,contextlib; os.devnull='/dev/null'; m=runpy.run_path('Collection/tools/patches.py'); cfg=m['load_manifest'](); tempfile.TemporaryDirectory=lambda **kw:contextlib.nullcontext(tempfile.mkdtemp(**kw)); m['regenerate'](cfg,['PitBull4']); raise SystemExit(m['verify'](cfg,['PitBull4']))"
if($LASTEXITCODE){throw "patch failed"}; git diff --stat -- Collection;git diff -- Collection/patches/PitBull4.patch
```
종료 코드 0. wrote Collection/patches/PitBull4.patch (359075 bytes). OK patched PitBull4 (73 files). verify patches=1 unmodified=0 failures=0. 변경은 PowerBar.lua 부분만이다. git의 공백 검사는 패치 7790행의 문맥 표시용 첫 공백과 원래 탭을 space before tab으로 인식한다. 자동 생성 파일의 구문이라 유지했다. 제품 Lua의 cr-at-eol 공백 검사는 통과했다.