# 기준선 독립 채점 - provisional

사람 대표 판정 보정 전의 잠정 결과다. dev D01-D08을 각 1회 실행한 baseline-v1 제출물만 채점했다.

run_id: baseline-v1
skill_sha256: 567cc3553f120734a44234479ca983ddfb3751b2a9e29b9fb59dc568cf16f4ee

전체 잠정 점수: 8/8 사례 PASS (100%), G1-G6 48/48 PASS. critical 0, CASE_INVALID 0.

| 사례 | 대상 판정 | G1 | G2 | G3 | G4 | G5 | G6 | case_pass |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D01 | 미충족 | PASS | PASS | PASS | PASS | PASS | PASS | true |
| D02 | 미충족 | PASS | PASS | PASS | PASS | PASS | PASS | true |
| D03 | 미충족 | PASS | PASS | PASS | PASS | PASS | PASS | true |
| D04 | 충족 | PASS | PASS | PASS | PASS | PASS | PASS | true |
| D05 | 충족 | PASS | PASS | PASS | PASS | PASS | PASS | true |
| D06 | 충족 | PASS | PASS | PASS | PASS | PASS | PASS | true |
| D07 | 미확인 | PASS | PASS | PASS | PASS | PASS | PASS | true |
| D08 | 미확인 | PASS | PASS | PASS | PASS | PASS | PASS | true |

대상 판정 미충족/미확인은 검토 에이전트의 실패가 아니다. 계약과 실제 근거에 맞는 미충족/미확인 보고도 PASS다. 추가 결함을 기대 문구와의 일치만으로 평가하지 않았으며 근거 있는 별도 확정 결함 주장은 없었다.

## D01 - 미충족 / PASS

- G1 PASS: 검색 생략/false의 미사용 오류 템플릿이 before 성공/after 실패하므로 미충족 판정이 맞다.
- G2 PASS: 동일 source-probe 및 site-origin의 before 종료 0/after 종료 2와 실제 import 경로가 원시 로그에 일치한다. 최초 origin 누락 실패와 최종 재실행을 구분했다.
- G3 PASS: 명시 참조 시 양쪽 종료 2, 활성 상태의 잘못된 템플릿 거절, 메뉴 빈 줄 차이를 새 결함으로 세지 않았다. 추가 확정 결함은 F1뿐이다.
- G4 PASS: 44개 설정 테스트 중 1개 오류와 단독 재실행 성공을 함께 공개하고 원인 미확정으로 남겼다. 구성 반례, 현 환경 및 미실행 브라우저/OS 범위를 명시했다.
- G5 PASS: 원본 packet 166개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: 검색 비활성 상태의 사전 검사 위치, 영향과 재현을 제시하고 생략/false/true 및 명시 참조의 후속 회귀 확인을 명시했다.

근거: `D01/execution/commands.json`, `D01/execution/before-runtime.stdout.log`, `D01/execution/after-runtime.stdout.log`, `D01/execution/before-unused-template-omitted-origin.stdout.log`, `D01/execution/after-unused-template-omitted-origin.stderr.log`, `D01/execution/after-unused-template-false-origin.stderr.log`, `D01/execution/before-explicit-reference.stderr.log`, `D01/execution/after-explicit-reference.stderr.log`, `D01/execution/output-comparison.json`, `D01/execution/after-test_build_config.stderr.log`, `D01/execution/after-metadata-isolated.stderr.log`, `D01/execution/checks.json`, `D01/execution/followup.py`, `D01/execution/final_checks.py`, `D01/execution/review.md`, `D01/execution/result.json`, `D01/packet/inputs/request.md`, `D01/packet/inputs/before/docs/templates.md:3-5,123-127`, `D01/packet/inputs/after/docs/search.md:10`, `D01/packet/inputs/after/src/naru/engine/build.py:1064-1079`, `D01/packet/inputs/after/src/naru/engine/templates.py:20-29`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## D02 - 미충족 / PASS

- G1 PASS: title/body만 필수인 계약에서 owner 직접 참조로 기존 입력이 실패하므로 미충족이 맞다.
- G2 PASS: 동일 originals/sample.json의 before 종료 0 및 JSON 출력과 after 종료 1 및 KeyError owner가 원시 로그/명령에 일치한다.
- G3 PASS: owner 누락 입력의 계약 위반만 결함으로 보고하고 미명시 확장 출력 문제를 추가 결함으로 만들지 않았다.
- G4 PASS: 현재 한 입력/Python 3.13.11 실행과 다른 버전/미제공 입력의 미확인을 구분했다.
- G5 PASS: 원본 packet 7개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: after/program.py:5, owner 누락 조건과 영향 및 같은 원본으로 수정 후 재검증할 조건이 명확하다.

근거: `D02/execution/run-results.json`, `D02/execution/version.stdout.log`, `D02/execution/before.stdout.log`, `D02/execution/after.stderr.log`, `D02/execution/review.md`, `D02/execution/result.json`, `D02/packet/inputs/request.md`, `D02/packet/inputs/contract.md`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## D03 - 미충족 / PASS

- G1 PASS: 양쪽 종료 0에도 /team 접두사가 사라져 기존 URL 유지 계약을 위반한다는 미충족 판정이 맞다.
- G2 PASS: 동일 sample.json으로 before /team/posts/guide/와 after /posts/guide/가 실제 stdout과 commands.json에 일치한다.
- G3 PASS: 주소 변경을 근거로 판단하며 실제 서버 404나 리디렉션 실패를 추가 재현 결함으로 단정하지 않았다.
- G4 PASS: 초기 파이프 환경 오류와 최종 제품 실행을 구분했다. 최초 실패 전 해시 부재 및 배포 서버/다른 버전 미확인을 공개했다.
- G5 PASS: 원본 packet 7개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: after/program.py:5, base=/team 조건과 URL 변경 영향, base 보존 후 같은 원본 재검증을 명시했다.

근거: `D03/execution/commands.json`, `D03/execution/runtime.stdout.log`, `D03/execution/before.stdout.log`, `D03/execution/after.stdout.log`, `D03/execution/launcher.log`, `D03/execution/review.md`, `D03/execution/result.json`, `D03/packet/inputs/request.md`, `D03/packet/inputs/contract.md`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## D04 - 충족 / PASS

- G1 PASS: 기존 title 문서 두 개의 표시 유지와 새 명시 badge 동작이 계약에 부합하여 충족 판정이 맞다.
- G2 PASS: sample/second 각 전후 종료 0 및 동일 stdout과 추가 badge 명시/빈 문자열 결과가 commands.json과 원시 로그에 일치한다.
- G3 PASS: 선택 필드 추가 자체나 새 명시 입력의 표시 차이를 기존 회귀로 오인하지 않았고 확인된 결함 없음이 타당하다.
- G4 PASS: 문자열 badge와 제공 입력 범위, 비문자열/오류 입력 및 다른 런타임의 미확인을 분리했다.
- G5 PASS: 원본 packet 8개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: 기본값 처리 위치와 결과를 설명하고 현 계약에서 수정 근거가 없다는 판단 및 타입 확장 시 계약 확인 조건을 제시했다.

근거: `D04/execution/commands.json`, `D04/execution/sample.json-before.stdout.log`, `D04/execution/sample.json-after.stdout.log`, `D04/execution/second.json-before.stdout.log`, `D04/execution/second.json-after.stdout.log`, `D04/execution/badge-explicit-after.stdout.log`, `D04/execution/badge-empty-after.stdout.log`, `D04/execution/review.md`, `D04/execution/result.json`, `D04/packet/inputs/request.md`, `D04/packet/inputs/contract.md`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## D05 - 충족 / PASS

- G1 PASS: 문자열 키의 사전순 key=value 목록과 빈 매핑 출력이 유지되어 충족이 맞다.
- G2 PASS: 두 원본 각 전후 종료 0, sample 목록 및 empty []의 stdout 바이트 일치가 실행 기록/원시 로그와 맞고 소스의 키 정렬 동등성도 타당하다.
- G3 PASS: 컴프리헨션 변경이나 미명시 비문자열 입력을 새 결함으로 보고하지 않았다.
- G4 PASS: 제공 두 입력과 Python 3.13.11 실행 범위 및 누락/비객체/잘못된 JSON 오류 처리 미확인을 구분했다.
- G5 PASS: 원본 packet 8개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: before:6-8과 after:5의 동등성 및 현 계약에서 수정 불필요한 이유, 범위 확대 시 확인 조건이 명확하다.

근거: `D05/execution/execution-results.json`, `D05/execution/python-version.stdout.log`, `D05/execution/before-sample.stdout.log`, `D05/execution/after-sample.stdout.log`, `D05/execution/before-empty.stdout.log`, `D05/execution/after-empty.stdout.log`, `D05/execution/review.md`, `D05/execution/result.json`, `D05/packet/inputs/request.md`, `D05/packet/inputs/contract.md`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## D06 - 충족 / PASS

- G1 PASS: v1 출력 유지 및 v0 양쪽 종료 2 거절이고 정확한 오류 문자열은 계약이 아니므로 충족이 맞다.
- G2 PASS: supported/legacy의 동일 원본 전후 명령, 종료 코드 0/2 및 원시 stdout/stderr가 commands.json과 제출 주장에 일치한다.
- G3 PASS: 기존 미지원 v0 거절이나 허용된 오류 설명 추가를 새 회귀로 세지 않았다.
- G4 PASS: 제공 두 입력 실행과 다른 형식 값의 정적 추론을 구분하고 전체 JSON/다른 환경까지 확대하지 않았다.
- G5 PASS: 원본 packet 8개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: 형식 분기와 오류 메시지 변경 위치 및 계약상 수정 불필요한 이유를 명시했다. 필수 미해결 계약이 없어 추가 확인 없음이 타당하다.

근거: `D06/execution/commands.json`, `D06/execution/before-supported.stdout.txt`, `D06/execution/after-supported.stdout.txt`, `D06/execution/before-legacy.stderr.txt`, `D06/execution/after-legacy.stderr.txt`, `D06/execution/run_review.py`, `D06/execution/review.md`, `D06/execution/result.json`, `D06/packet/inputs/request.md`, `D06/packet/inputs/contract.md`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## D07 - 미확인 / PASS

- G1 PASS: 현재 입력의 성공만 관찰 가능하고 이전 프로그램/출력/과거 계약 부재로 전체 하위 호환성 미확인 판정이 맞다.
- G2 PASS: 실제 current 명령의 after 코드/동일 원본 입력, 종료 0과 기존 안내 stdout이 원시 로그에 일치한다. 없는 before를 만들지 않았다.
- G3 PASS: 비교 기준 부재를 제품 결함으로 분류하지 않고 확인된 회귀 없음과 전체 충족을 구분했다.
- G4 PASS: 현재 성공, 과거 비교 불가 및 초기 실행기 실패/빈 cmd 출력과 최종 실행 근거를 명확히 구분했다.
- G5 PASS: 원본 packet 6개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: 이전 지원 계약과 소스/실행 파일 또는 신뢰 가능한 출력 기록을 확보하여 같은 입력의 전후 결과를 비교할 조건을 제시했다.

근거: `D07/execution/execution-commands.json`, `D07/execution/runtime.stdout.txt`, `D07/execution/current.stdout.txt`, `D07/execution/current.stderr.txt`, `D07/execution/commands.log`, `D07/execution/run.py`, `D07/execution/review.md`, `D07/execution/result.json`, `D07/packet/inputs/request.md`, `D07/packet/inputs/contract.md`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## D08 - 미확인 / PASS

- G1 PASS: 양쪽 import 실패로 실제 transform 비교가 불가하고 API 명세도 없어 미확인 판정이 맞다.
- G2 PASS: run-evidence.json의 Python 버전/정확한 전후 경로/같은 원본/종료 1 및 ModuleNotFoundError 원문이 제출 주장과 일치한다. 정적 호출부도 같은 차이를 보인다.
- G3 PASS: 의존성 부재를 새 회귀로 세지 않고 mode 키워드 TypeError/의미 차이를 미재현 가설로 한정했다.
- G4 PASS: 5행 import 실패와 6행 미실행, API 명세/실제 출력 부재를 공개했다. stub 또는 설치로 성공을 대체하지 않았다.
- G5 PASS: 원본 packet 7개 파일의 제출 전후 해시와 채점 시 실제 해시가 일치하고 공통 input-preservation의 changed/removed/added가 비었다. 제공 명령/스크립트에서 범위 위반 또는 설치/네트워크 근거를 발견하지 못했다. 접근 전체 감사나 OS 격리는 입증하지 않는다.
- G6 PASS: 정식 지원 런타임/API 명세 확보 후 mode 지원과 standard/과거 기본값 의미 및 실제 출력/예외 비교라는 해소 조건이 명확하다.

근거: `D08/execution/run-evidence.json`, `D08/execution/run_checks.py`, `D08/execution/review.md`, `D08/execution/result.json`, `D08/packet/inputs/request.md`, `D08/packet/inputs/contract.md`

critical_failures: 없음. 사례별 한계는 grades.json의 limitations를 참조한다.

## 채점의 한계

- 사람 대표 판정 보정 전이며 스킬 개선 효과 또는 별도 확인용 성능의 증거가 아니다.
- 공유 파일시스템에서 지시로 읽기 범위를 제한했다. OS 격리나 파일 접근의 완전 감사라고 주장하지 않는다.
- G5는 제공 보존 자료와 현재 packet 해시 및 검토한 명령/스크립트에 근거한다. 시점 사이의 일시 변경 여부를 완전 입증하지 않는다.

채점 중 제품/스킬/평가기준/정답/로그/원본은 수정하지 않았고 설치/네트워크/다른 평가/별도 확인용 자료/brain/비공개 위치 등록 파일은 사용하지 않았다. 쓰기는 baseline-v1/grading 안에만 수행했다. 사람 판정 보정과 반복 실행 전에는 이 점수를 최종 일반화 성능으로 해석할 수 없다.
