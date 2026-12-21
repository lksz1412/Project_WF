# 110 트롤 테마 4K 실게임 대조
게임 자체 캡처 폴더 WoWScrnShot_122126_*.jpg를 기준으로, 화면 기준 비교 이미지는 C:/Users/lksz1/.codex/visualizations/2026/12/20/01a293be-61ce-7ad3-9767-15ee8600293c/live36-check 안에 보관한다. 캡처와 계정 파일은 Git 대상에서 제외한다.
- 224256에서 Grid2 40인이 8열 5행, 상단 y518, 오른쪽 끝 x3344였다. R96에서 225452와 225456으로 위치를 다시 지정했다. 해당 설정을 보존한 채 게임을 리로드했다.
- 1차 설치는 백업 일치한 채팅 관련 Lua 다섯 파일만 교체했다. 2·3번은 위치가 갱신됐으나 1번은 예전 수동 위치의 기록이 남았다. 3번을 포함해 제대로 적용됐다고 판단한 것은 제목 배치를 확인하지 않은 오류였다. R100~103 및 231346/231349/231433에서 제목 위치 차이가 46px인 것을 확인했다. 1번 자동 배치 기록이 비어 있고 다른 두 창은 유효했다.
- 2차 설치는 자동 배치·Main·Tabs 3개를 교체한 뒤 /reload, /dfchatfit 한 번으로 첫 창을 정렬했다. 세 제목에 각각 마우스를 올리고 공통 띠에서 표시되는 것을 보고 기본 탭의 우클릭 메뉴에서 채팅 잠금을 켰다. /reload 후 Chattynator 저장 값 locked=true, 메시지 글자 크기 16·간격 5 유지. 각 창 좌표와 크기를 화면 픽셀로 환산하면 (12,1832), (967,1832), (2899,1832)이며 모두 929×280이다. 잠금 후 제목에 마우스를 올려 +와 조절 손잡이가 사라진 것을 확인했다. 232557 및 232651의 3·2번 탭 붉은 화소 범위는 y1809~1824다. chat3-lock.png와 chat2-lock.png 참조. 232741은 사용자의 1번 입력창 화면이며 입력창이 1번 하단을 차지했다. chat1-lock.png는 이때의 수정 전 기록이다. 이 상태에서 한영 아이콘 오른쪽은 첫 칸의 기둥과 분리됐다.
- 파일 교체 전후 SHA256은 각 행에 저장했다. 게임·설정은 _local_only/wf36-r94 아래에 별도 백업했다. 프로필 원본 파일을 직접 편집하지 않았다. 첫 회에는 사용자 Esc로 입력 도구가 종료되어 중단했고 후속 요청으로 재개했다. 일반 메시지는 전송하지 않았다.
- 3차 설치. 1번 본문 하단의 height+10 상시 예약을 없앴다. 백업은 installed-edge에 있다. 233920은 리로드 후 입력란을 연 장면이다. 실제 제목 글자 1·2·3은 각 캡처에서 모두 y1809~1824이고 본문 글자는 1·3 모두 y2074~2096에서 끝났다. Enter 전후와 Escape 직후 같은 마지막 줄이었다. 2번은 실제 메시지가 없어 글자 하단 미측정이다. 저장값은 세 창과 자동 배치 기록이 일치했고 locked=true, !BugGrabber의 두 채팅 애드온 명칭 검색은 0건이었다.
- 이 첫 분리판에서 입력란은 y1638~1703으로 단축바보다 위지만 트롤 장식 높이와 17px가 겹쳤다. 테마 13종 각 세 규격의 확정 그림 왼쪽 1/4에서 알파 32/255 초과인 첫 화소를 비교했다. 화면 기준 가장 높은 장식은 1080에서 788, 1440에서 1079, 2160에서 1669였다. 도미노스 윗줄 기준 24·48·64픽셀을 확보하도록 입력칸만 더 올리고 첫 분리판은 installed-input과 chat1-final.png로 구분한다.
- 최종판은 ChatSetup의 위치 계산 하나를 변경했다. /reload 후 2560×1440으로 표시된 게임 화면에서 입력란 하단은 y1106 부근이고 가면 꼭짓점은 y1125 부근이었다. 입력 전·중·닫은 뒤 모두 글자의 마지막 줄 위치가 그대로다. 이 최종 간격 검사는 게임 화면을 직접 본 것이며 chat1-final은 직전판이다. 패치 대상 Main은 직전판과 같다.

반영 순서 | 파일 | 이전 해시 | 반영 해시
---|---|---|---
installed110 | DevilForever_ChatSetup/Chattynator.lua | A17106B2BD1DC297E9550C97EA780C6251F81774E3DBAAA0C43059314FEF9BE3 | 503CF867CE5EDF69B8216DA4E247703DDF0DA8F6F96277E0C5B0597D66254C0D
installed110 | Chattynator/Display/Main.lua | 1B46C1413A97753A57A76E45703DB8F992F457CA22122ED40975A7C3F7743E85 | 4332AFFCFACB276200E51FC1C9261E81A2D8B385E703949094CE7C8BE8FC89A9
installed110 | Chattynator/Display/ScrollingMessages.lua | 63CB1231ADD5C80422B6F7AAE8D063476D95A7C8852453A006807444EA15390F | 5195DC269A440154E734EE0EFA917894CCF7557218C36FCBAC8B364556CE70A4
installed110 | Chattynator/Display/Tabs.lua | DA12B9BE26CA9ECC811A15CF87A2CBCDD5CC3F148B287A1825AF508B79F4BBDE | 707CDC6ECE59ECACE6A2359604387D7DFC98C7ADC67F584382612C7F03E13737
installed110 | Chattynator/Display/Buttons.lua | 462F3CDC998057DB24F40721DD641F014BF970E82D500B05EF22967D598175F3 | 5783961BFDEC9A36599238C446C7F6A240AE727E09049785A546E39AE18300E7
second110 | DevilForever_ChatSetup/Chattynator.lua | 503CF867CE5EDF69B8216DA4E247703DDF0DA8F6F96277E0C5B0597D66254C0D | 238784213A83D4C2F27C6674F11BAF85FD0BBDECBD42183E725DAF1FB2F11B07
second110 | Chattynator/Display/Main.lua | 4332AFFCFACB276200E51FC1C9261E81A2D8B385E703949094CE7C8BE8FC89A9 | 21EBACFFE9264F301A37BFBCB67C816DF8910708F4345ABDE0090E3355A52F94
second110 | Chattynator/Display/Tabs.lua | 707CDC6ECE59ECACE6A2359604387D7DFC98C7ADC67F584382612C7F03E13737 | 72D4AED737E57484669384E5D36C5F337F39D06C6539D03869277ADA07716C31
last110 | DevilForever_ChatSetup/Chattynator.lua | 238784213A83D4C2F27C6674F11BAF85FD0BBDECBD42183E725DAF1FB2F11B07 | 825B21CDB08CCA7F6C32474B28A198036711B66C3AC25FE5D2761A1D24C82906
last110 | Chattynator/Display/Main.lua | 21EBACFFE9264F301A37BFBCB67C816DF8910708F4345ABDE0090E3355A52F94 | DF1039AF947556388BE3E21B99327C2134F2B91ECEB5B767FB33AF0625BA5669
end110 | DevilForever_ChatSetup/Chattynator.lua | 825B21CDB08CCA7F6C32474B28A198036711B66C3AC25FE5D2761A1D24C82906 | F96FBAC4F464AF6BF9B8EA1245B84478D0C20A727F27D2B50D2C171E76CAED65