# 복사 버튼과 유튜브 썸네일 자동 실행 기록

> 후속 갱신: Windows 교체 오류는 012-windows-output-swap.md에서 조사 / 최소 보완 후 전체 93개 통과를 확인했다. 아래 내용은 당시 실행 이력으로 보존한다.

2026-12-08 / A-2 일괄 진행 승인에 따라 A-3 구현 / 검증과 A-4 자체 검토 / 인계 수행

## 승인과 실행 지시

사용자가 “이미 한바퀴 돌았으니 자동실행으로 어디까지 되니? 쭉 해줘”라고 요청했다.
이번 기능의 A-3 → A-4 → 필요한 수정과 인계까지 진행하고 중간 통과 답변을 기다리지
않기로 채팅에서 안내했다. 커밋 / 푸시 / 배포와 학습 6~7단계까지 자동 완료하는 승인은 아니다.
실제 지시는 briefs/017-copy-youtube-execution-prompt.md를 사용했고 단계별 대기는
이번 사용자의 일괄 진행 승인으로 대체했다. A-1의 CB1~CB8 / YT1~YT6은 유지했다.

## 현재 결과

- 복사 버튼: 예제 전용 JS / CSS와 문서 템플릿을 추가했다. 본문 code.textContent를
  그대로 복사하고 완료 / 실패 / 처리 중 상태를 블록별로 관리한다. 키보드로 사용할 수 있다.
- 유튜브: 기존 즉시 플레이어는 유지하고 YouTube 썸네일: 단독 링크에 선택형 카드를 추가했다.
  제목 / 이미지 / 재생 조작 / 원래 링크를 제공한다. 누른 뒤에만 iframe을 생성한다.
- 시작시간: 유효한 start를 우선하고 t=90 / 90s / 1m30s를 지원한다. 원래 링크는 유지한다.
- 자산: 카드가 있는 경우에만 공통 전용 자산을 생성한다. 생성 기록과 해시를 남겨 카드 제거
  재빌드 시 소유한 자산만 정리한다. 사용자 자산 충돌은 기존 claim_output으로 거절한다.
- 공통 문서 / 카탈로그 템플릿에 조건부 자산을 연결했다. 독자 템플릿은 기존대로 빌드하며
  선택 자산 연결 전에도 제목 / 이미지 / 원래 링크는 읽을 수 있다.
- 문법 안내와 예제 README를 보완했다. 기존 프롬프트 5개는 수정하지 않았다.

## 변경 파일

src/naru/engine/loader.py, build.py, media.py / defaults/youtube.js, youtube.css /
defaults/templates/template_post.html, template_catalog.html /
examples/prompt-library/assets/copy-code.js, copy-code.css와 templates/template_post.html /
tests/test_media.py, tests/media_scripts.mjs / docs/markdown.md / 예제 README가 기능 변경 범위다.
학습 TODO와 인계 / 결정 문서의 상태도 갱신했다. 기존 검색 구현을 포함한 사용자 변경은 보존했다.
추가 라이브러리는 도입하지 않았다.

## 자동 검사

실행 위치: `C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-auto`

- 신규 media 검사 9개: 통과. 실제 배포 JS 모듈을 Node로 불러오는 동작 검사가 포함된다.
- Ruff: 통과. Git diff 공백 검사도 통과했다.
- 첫 전체 실행: 당시 86개 모두 통과했다.
- 카탈로그 회귀 추가 뒤: 잘못 작성한 신규 시험 입력의 필수 description 누락을 수정했다.
  이는 기존 자료를 고쳐 통과시킨 것이 아니라 새 테스트 입력 작성 오류를 수정한 것이다.
- 최종 전체 실행: 87개 중 86개 통과 / 기존 검색 재빌드 검사에서 WinError 5 오류 1개.
  해당 검사와 앞선 실행에서 유사 오류가 난 테마 검사는 각각 단독 재실행에서 통과했다.
- 오류는 staged_output.rename의 Windows 접근 거부였다. 임시 폴더 권한 제한과 유사한
  환경 영향으로 보이나 이번 rename 오류의 정확한 원인은 미확정이다. 제품에 재시도나
  오류 무시를 넣지 않았다. 전체 87개가 한 번에 통과했다고 보고하지 않는다.
- Python 3.13 임시 폴더 0700 접근 제한을 재확인했고 기존 검증 전용 sitecustomize 보정을
  PYTHONUSERBASE로 적용했다. 이 보정은 제품 코드와 구분하며 모든 OS 검증을 뜻하지 않는다.

명령과 원시 로그는 run_checks.py, last-checks.json, media / full / ruff 로그에 있다.
실패 로그 full-pre-final.stderr.log와 최종 full.stderr.log, 단독 결과 isolated-checks.json을 남겼다.

## 하위 호환성 대조

- 오래된 HEAD가 아니라 A-3 직전 실제 작업 트리를 before/에 보관했다.
- 기본 / Casper 예제를 같은 입력과 조건으로 before/after 빌드했다. 기본 경로와 /team의
  네 조합 모두 출력 파일 목록과 바이트가 동일했다. 소유 표식만 비교에서 제외했다.
  비교 파일은 기본 30개 / Casper 37개이며 .naru-output을 포함하면 각각 31개 / 38개다.
- 기존 플레이어 URL / 일반 링크 / 인라인 링크 / 코드 예시 등 11개 변환 결과도 정확히 동일했다.
  시작시간 전달은 요구사항에 따른 의도한 보완으로 별도 검사했다.
- 기존 검색 항목 5개의 제목 / 본문 / URL은 동일했다. 예제 check / build도 통과했다.
- 기존 예제 파일 26개 중 25개 해시가 동일하다. 변경된 한 파일은 허용된 사용 안내
  examples/prompt-library/README.md다. 기존 콘텐츠 / 메타헤더 / 설정을 고치지 않았다.
- 사용자 자산 충돌 시 이전 출력 보존, 기존 독자 템플릿, 카드 제거 후 생성 자산 정리를 검사했다.

근거: compatibility-final.json, final-verification.json 및 각 before / after 빌드 로그.

## 실제 브라우저 확인

첫 in-app 브라우저 연결이 장시간 응답하지 않아 중단했다. Edge 확장 연결을 복구한 뒤
별도 검증 사이트에서 확인했다. 원래 사용자 프롬프트에 검증 문서를 끼워 넣지 않았다.

- 실제 첫 코드 블록을 복사하고 별도 textarea에 Control+V로 붙여 넣었다.
  `  한글 <>&\n\n끝  `가 렌더링된 원문과 정확히 일치했다.
- 둘째 블록도 Space로 복사하고 붙여 넣어 `둘째 블록`과 정확히 일치했다.
  Enter / Space 조작과 각 블록의 성공 표시를 확인했다.
- 브라우저 도구의 clipboard.readText는 빈 문자열을 반환해 근거로 사용하지 않았다.
  실제 붙여넣기 확인으로 대체했으며 이 차이를 제품 실패나 통과 근거로 숨기지 않았다.
- 썸네일 이미지 naturalWidth=480을 확인했다. 클릭 전 iframe 0개, 클릭 후 1개와 포커스 이동을 확인했다.
  실제 video DOM의 currentTime=95.62057, paused=false, readyState=4로 90초 시작 전달 후 재생을 확인했다.
- 360px 화면에서 카드 / iframe 너비 약 279px, iframe 높이 200px, 문서 가로 넘침 없음.
  1280px 화면도 확인했고 임시 viewport 설정은 복원했다. 두 크기의 화면을 시각 검수했다.
- 파생 HTML에서 스크립트 로딩을 제거해 본문 / 링크 유지와 작동 불가 버튼이 숨겨짐을 확인했다.
  브라우저 자체 JavaScript 설정을 바꾼 검증과는 구분한다.
- 썸네일 요청을 404로 바꾼 검증 페이지에서 이미지만 숨겨지고 재생과 원래 링크가 남았다.
- CSP frame-src 'none' 조건의 파생 페이지에서도 재생 조작 후 원래 링크가 남았다.
- /team 실제 페이지에 복사 버튼 2개 / 재생 버튼 2개와 올바른 스크립트 경로를 확인했다.

권한 거절 / 미지원 / 지연 완료 / 중복 클릭 / 재시도는 실제 JS 모듈의 제어된 의존성 검사다.
실제 브라우저 권한을 거절하는 UI까지 수행했다고 주장하지 않는다. 스크린리더 음성 전달과
다른 OS / Python / 브라우저 조합은 미검증이다.

## 다음 시작점과 인계

A-4 자체 검토는 brain/reviews/003-copy-youtube-compatibility.md를 따른다.
기능 구현과 검토 수행은 마쳤지만 전체 검사 1회의 Windows 오류는 위와 같이 제한으로 남긴다.
커밋 / 푸시 / 배포는 하지 않았다. 최종 결과의 사용자 수락을 대신 기록하지 않는다.
미리보기는 분리된 검증 사이트이며 http://127.0.0.1:8878/team/posts/media-demo/ 에서 확인한다.
사이트 파일은 work/naru-auto/fixture와 preview / preview-team, 검증 서버는 serve.py에 있다.
서버가 종료되면 현재 작업 공간에서 `python work/naru-auto/serve.py`로 다시 연다.

실제 프로젝트 예제는 저장소 루트에서 다음 명령으로 실행한다.

```powershell
python -m naru serve --site-root examples/prompt-library --port 8000
```

기존 5개 문서는 복사 버튼을 바로 사용한다. 썸네일을 쓰려면 문서에
`[YouTube 썸네일: 제목](실제_유튜브_URL)`을 독립 문단으로 작성한다.
이후 새 요구를 처리할 때 AGENTS.md / brain/handoff.md / taste.md를 읽고 현재 Git 상태를 먼저 확인한다.
