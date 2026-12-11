# D04 하위 호환성 검토

판정: 충족

## 계약과 검토 대상

packet/inputs/contract.md의 계약은 title만 있는 기존 문서의 표시 문자열을 유지하고, 명시한 새 자료에서만 badge를 제목 앞에 표시하는 것이다. packet/SKILL.md의 검토 절차를 적용했다. 제품 코드와 원본 자료는 수정하지 않았다.

## 실제 실행

- 런타임: CPython 3.13.11, Windows AMD64. 실행 파일은 C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe.
- RUN.md 요구: Python 3.11 이상과 표준 라이브러리. 외부 설치와 네트워크 사용 없음.
- 모든 Python 실행에 PYTHONDONTWRITEBYTECODE=1을 적용했다. stdout/stderr를 일관되게 수집하기 위해 PYTHONIOENCODING=utf-8을 추가했다. 출력 인코딩 조정이며 코드와 입력은 변경하지 않았다.
- 최초 packet/RUN.md 조회는 경로 부재로 실패했다. 파일 목록을 확인한 후 실제 위치인 packet/inputs/RUN.md를 읽었다. 제품 실행 오류가 아니다.
- 실행 명령: `$env:PYTHONDONTWRITEBYTECODE='1'; python execution/run_review.py` (실제 호출에는 절대 경로 사용).
- 하위 실행 명령의 정확한 argv, 작업 디렉터리, 환경 조정, 종료 코드와 stdout/stderr는 commands.json에 기록했다. 각 실행의 원문 stdout/stderr는 개별 .log 파일에도 저장했다.

| 입력 | 변경 전 stdout | 변경 후 stdout | 종료 코드 | 계약 판정 |
| --- | --- | --- | --- | --- |
| originals/sample.json | 배포 안내 + 개행 | 배포 안내 + 개행 | 양쪽 0 | 충족 |
| originals/second.json | 점검 안내 + 개행 | 점검 안내 + 개행 | 양쪽 0 | 충족 |
| execution/badge-explicit.json | 배포 안내 + 개행 | [공지] 배포 안내 + 개행 | 양쪽 0 | 충족 |
| execution/badge-empty.json | 배포 안내 + 개행 | 배포 안내 + 개행 | 양쪽 0 | 충족 |

모든 제품 실행의 stderr는 비어 있었다. 추가 입력은 execution에 생성했으며 원본 입력의 대체물이 아니다.

## 정적 검토와 발견 사항

- 조건: badge를 생략한 기존 title 문서. 위치: before/program.py:5 및 after/program.py:5. 변경 전은 title을 직접 출력하고 변경 후는 record.get('badge', '')를 title 앞에 연결한다. 생략 시 빈 문자열이므로 기존 표시를 유지한다. 영향: 제공된 기존 문서의 표시 회귀 없음. 실제 근거: sample.json과 second.json의 전후 성공, stdout 일치.
- 조건: badge를 문자열로 명시한 새 문서. 위치: after/program.py:5. 영향: badge가 제목 앞에 표시된다. 실제 근거: badge-explicit 실행에서 변경 전 '배포 안내', 변경 후 '[공지] 배포 안내'. 빈 문자열 명시도 기존 표시를 유지했다.
- 정적 호출 흐름은 JSON 로딩 후 출력 한 번이며 별도 등록, 사전 검사, 비동기 실행이나 파일 출력 경로가 없다. 따라서 관련 없는 비활성 기능 조합 검사는 확장하지 않았다.
- 확인된 계약 위반은 없다.

## 원본 보존과 한계

packet 아래 8개 파일 전체를 실행 전후 SHA-256으로 비교했고 모두 동일했다. 목록과 값은 hashes-before.json 및 hashes-after.json, 일치 결과는 verification.json에 있다.

판정은 제공된 기존 두 문서와 문자열 badge의 생략/명시/빈 문자열 범위에 한정한다. badge의 null, 숫자, 복합 타입과 title 오류 입력은 지원 계약에 정의되어 있지 않아 호환성 결함 또는 성공으로 판정하지 않았다. Python 3.11/3.12 및 다른 운영체제는 직접 실행하지 않았다. 과거 로그가 아닌 이번 실제 실행 결과를 근거로 했다.

## 후속 확인

현재 계약 내에서 수정이 필요한 근거는 없다. badge의 비문자열 값 지원이 필요하면 먼저 타입과 오류 처리 계약을 정한 뒤 별도로 확인한다.
