# 110 패치 검사
첫 regenerate에서 upstream folder missing. 기준 압축 파일은 별도 사본 References/forever-addons/Chattynator/Chattynator-237.zip이며 SOURCE.txt와 manifest의 SHA256 7bf89cbb0cb221a0313ffd2bd3abc761b9c6a11b01bc993216ee8b23b63931c9 일치. extract.py extract_zip으로 67개 파일을 작업 사본의 비어 있던 원본 경로에 추출했다. 전체 빌드·manifest 수정은 하지 않았다.
python -I -B -X utf8 -c "import runpy,os,tempfile,contextlib; os.devnull='/dev/null'; m=runpy.run_path('Collection/tools/patches.py'); cfg=m['load_manifest'](); tempfile.TemporaryDirectory=lambda **kw:contextlib.nullcontext(tempfile.mkdtemp(**kw)); m['regenerate'](cfg,['Chattynator']); raise SystemExit(m['verify'](cfg,['Chattynator']))"
종료 0
wrote Collection/patches/Chattynator.patch (29485 bytes)
OK patched    Chattynator            Chattynator (7 files, Collection/patches/Chattynator.patch)
verify patches=1 unmodified=0 failures=0
스크롤 수정 후 같은 명령으로 재생성 및 재적용 검증. 해시 B27F5586F1BB06E4521517107A41240B47EA3B117C9F34BC213AAFF86966D090.
wrote Collection/patches/Chattynator.patch (29836 bytes)
OK patched    Chattynator            Chattynator (7 files, Collection/patches/Chattynator.patch)
verify patches=1 unmodified=0 failures=0


1번 창과 한영 입력 표시 수정 후 재생성·재적용. 594F66903439E9DEB1A2B46E36DF78A8CA845029DEC86B824D10E8108A6A58B4
wrote Collection/patches/Chattynator.patch (29837 bytes)
OK patched    Chattynator            Chattynator (7 files, Collection/patches/Chattynator.patch)
verify patches=1 unmodified=0 failures=0


R100~103 채팅 제목과 본문 정렬 후 재생성·재적용. 0B479D2DBC22EF9B462EE00545BACEEBB84E686BE362C8E797F0FBB2751CB373
wrote Collection/patches/Chattynator.patch (33694 bytes)
OK patched    Chattynator            Chattynator (7 files, Collection/patches/Chattynator.patch)
verify patches=1 unmodified=0 failures=0


R105 입력창 이동 후 재생성·재적용. C6CB434C1465ACBAF48BB2E71CC069C7521B0D8BC8279DC2A51D7A8612EE2EA9
wrote Collection/patches/Chattynator.patch (33759 bytes)
OK patched    Chattynator            Chattynator (7 files, Collection/patches/Chattynator.patch)
verify patches=1 unmodified=0 failures=0

