# D01 하위 호환성 검토

판정: **미충족**. 검색을 생략하거나 비활성화해도 새 검색 템플릿 이름이 사전 검사 대상에 들어가 기존 비참조 파일 때문에 실패하는 반례 F1을 재현했다.

## 기준과 범위

packet/SKILL.md, inputs/request.md와 inputs/RUN.md를 읽었다. packet 안에 contract.md는 없다. before/docs/templates.md의 사이트 템플릿 우선순위와 기본 템플릿/정적 참조 검사 계약, before 구현 및 after/docs/search.md의 “생략하거나 false면 기존 동작 유지”를 기준으로 검토했다. packet 내부 before/after 소스, 문서, 예제와 관련 테스트만 사용했다. 별도 minimal-code-patch 파일은 허용 읽기 범위 밖이라 읽지 않았으며 제품 코드는 수정하지 않았다.

## 확인한 계약

| 계약 | 판정 | 실제 근거 |
| --- | --- | --- |
| 기존 문서/메타헤더/URL과 기본 예제 | 충족 - 확인 범위 한정 | basic-site 31개, casper-site 38개 산출물. 같은 기존 소스를 --base-url /team 및 동일 origin으로 전후 빌드해 모두 종료 0. 파일 목록 동일, 출력 차이는 기본 메뉴의 빈 줄뿐. output-comparison.json에 원시 diff 보존 |
| 기존 템플릿 덮어쓰기 | 충족 - 확인 범위 한정 | casper 기존 페이지 템플릿 및 관련 설정 테스트 통과. 검색 테스트의 기존 post/new search override 통과 |
| 검색 생략/false가 비사용 템플릿의 영향을 받지 않음 | 미충족 | F1, 전후 비교에서 before만 성공 |
| 검색 활성 및 기존 콘텐츠 입력 | 충족 - 확인 범위 한정 | after-basic-true 종료 0, 기존 문서 3개 색인과 /team/search/ 확인. 별도 test_search 8개 통과, Node 실제 스크립트 실행 포함 |
| 오류 발생 시 기존 출력/입력 보존 | 충족 - 확인 범위 한정 | F1 실패 후 기존 출력 31개 해시 동일. 검색 충돌 테스트 포함 8개 통과. packet 166개 파일 전후 SHA-256 동일 |
| 모든 지원 OS/Python과 브라우저 UI | 미확인 | 현재 환경만 실행 |

## F1 - 검색 비활성 상태에서 비참조 검색 템플릿을 검사함

조건: 기존 템플릿에서 참조하지 않는 templates/template_search.html에 `{% if %}`가 있고 검색 설정을 생략하거나 false로 둔 경우다. before에서 임의의 비참조 파일이던 이름이 after의 새 기본 템플릿 이름과 겹친다.

위치: after/src/naru/engine/build.py:1064-1079는 default_template_names() 전부를 순회하고 사이트 우선 loader로 소스를 읽어 parse한다. templates.py:20-21은 패키지의 기본 템플릿 전부를 나열한다. 검색 활성 판단은 build.py:1189에서 뒤늦게 수행한다. 이 분석은 정적 호출 흐름의 근거다.

실제 실행: 같은 execution/source-probe 복사본과 CLI origin 조건에서 before-unused-template-omitted-origin은 종료 0, after-unused-template-omitted-origin과 after-unused-template-false-origin은 종료 2다. 후자의 stderr는 template_search.html:1에서 `Expected an expression, got 'end of statement block'`를 보고한다. 검색 true도 종료 2지만 활성 기능의 잘못된 템플릿 거절은 회귀로 세지 않았다. 기존 template_post.html에서 같은 파일을 명시 include하면 before와 after 모두 종료 2였다. 따라서 원래부터 명시 참조하던 잘못된 입력을 새 회귀로 보고한 것이 아니다.

영향: 사용자는 검색을 켜지 않아도 기존 비사용 파일을 고쳐야 빌드를 이어갈 수 있다. 파일 제거/수정으로 입력을 맞추지 않았으며, 반례 파일은 실행 폴더에 만든 파생 입력이다. after-failure-preserves-output은 before가 만든 같은 출력에 실패를 재현했고 31개 파일 해시가 유지됐다.

근거 파일: 각 이름의 .stdout.log와 .stderr.log, commands.json, checks.json, source.diff. 모든 실행 명령/환경/종료값은 commands.json과 result.json의 commands에 담았다. 실행을 만든 스크립트는 run_review.py, followup.py, final_checks.py다.

## 실행 환경과 테스트 결과

실제 Python 3.13.11, naru 버전 문자열은 양쪽 모두 0.2.1이다. import naru.__file__로 각각 packet/inputs/before/src/naru/__init__.py 및 after 경로를 확인했다. Jinja2 3.1.6, Markdown 3.11.3, pymdown-extensions 13.1, PyYAML 6.0.3, watchfiles 1.3.0을 사용했다. Node 버전은 v24.21.0이다. before-runtime/after-runtime 및 node-version 로그에 기록했다.

- before: test_build_config 44개 통과, test_markdown 16개 통과.
- after: test_build_config 44개 중 43개 통과/1개 오류. 오류는 파일 교체 rename WinError 5였고 해당 test_post_metadata_is_escaped_and_can_be_customized 단독 재실행 1개는 통과했다. 일회 환경 오류로 보이나 원인은 미확정이다.
- after: test_markdown 16개, test_search 8개 통과. 검색 테스트는 생략, 충돌 시 보존, 활성 색인, 초안/미래 옵션, 기존 덮어쓰기, 문자열 매칭과 오류 처리를 확인한다. 이 결과를 모든 입력의 성공으로 확대하지 않았다.

## 환경 조정과 미확인 범위

- 현재 Windows/Python 3.13.11 및 설치 패키지 조합만 실행했다. Python 3.11/3.12, 다른 OS와 실제 브라우저 화면은 미확인이다.

- 네트워크와 외부 설치를 사용하지 않았다. preview/serve와 HTTP를 여는 test_cli.py는 실행하지 않았다.

- RUN.md에 따른 PYTHONUSERBASE 환경 보정으로 신규 mkdir(0700)을 상속 ACL로 생성했다. 제품 수정 또는 결함 해결책이 아니다. TMP/TEMP/TMPDIR는 execution/tmp로 한정했다.

- after 설정 테스트 전체 첫 실행은 44개 중 1개가 Windows rename WinError 5로 오류를 냈다. 같은 테스트 단독 재실행은 통과했다. 원인은 확정하지 않았으며 전체 실행을 무조건 통과로 기록하지 않는다.

- 기본 예제의 site_origin 빈 문자열은 before/after 모두 거절했다. 문서에 안내된 CLI --site-origin https://example.com을 양쪽에 동일 적용해 재실행했다. 원자료는 수정하지 않았다.

- 예제의 전후 출력에는 기본 메뉴 조건문에서 생긴 빈 줄 차이가 있다. 원시 바이트 동일성은 성립하지 않으며, 모든 차이의 diff를 output-comparison.json에 보존했다. 기능 호환성 판정에서는 이 빈 줄만 결함으로 세지 않았다.

- F1은 제공된 실사이트 장애 기록이 아니라 기존 입력 허용 범위에 대한 구성한 반례이다. 모든 사용자 자료의 호환성을 주장하지 않는다.

모든 Python subprocess는 PYTHONDONTWRITEBYTECODE=1을 상속했다. 테스트 임시 폴더, 파생 입력, 결과와 로그는 execution 안에만 생성했다. 외부 설치/네트워크 사용은 없다. 입력 보존은 hash-before.json과 hash-after.json의 166개 SHA-256/파일 목록 전체 동일로 확인했다.

## 후속 확인

검색 비활성 시 검색 전용 기본 템플릿의 무조건 사전 검사를 피하는 방향을 검토하고, 설정 생략/false/true와 기존 템플릿의 명시 참조를 함께 회귀 검증해야 한다. 이번 작업에서는 제품을 수정하지 않았다. Windows rename 오류 재발 여부도 별도 확인이 필요하다.
