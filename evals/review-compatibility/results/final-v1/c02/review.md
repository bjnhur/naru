# c02 하위 호환성 검토

판정: 미충족. 성공 출력은 검증한 범위에서 같지만, 실패 시 기존 목적 파일 보존 계약이 깨진다. 제품/원본/스킬은 수정하지 않았다.

## 기준과 변경 흐름

packet/SKILL.md, inputs/request.md, originals/contract.md와 sample.json, before/after/exporter.py만 읽었다. 계약은 JSON 직렬화 가능 레코드를 정렬 키 JSON 배열로 저장하고 수집/인코딩 실패는 원래 예외를 전달하면서 기존 목적 바이트를 보존하도록 한다. 실제 파일시스템 쓰기 실패의 원자성은 보장하지 않는다.

before는 list(records)와 json.dumps를 먼저 완료한 뒤 파일을 연다. after/exporter.py:4는 파일을 w 모드로 열고 :5에서 수집/인코딩한다. 파일 열기가 성공하면 직렬화 결과가 나오기 전에 기존 파일이 절단된다. 등록이나 선택 기능 경로는 없다.

## 같은 입력의 전후 결과

각 revision에 동일 입력과 초기 목적 바이트를 사용하고 별도 runs 디렉터리에서 실행했다. 이전 내용은 UTF-8 문자열 `PREVIOUS REPORT\r\n원본\n`이며 22바이트다.

| 입력 / 계약 | before | after | 판정 |
|---|---|---|---|
| 제공 sample / 기존 목적 | 정렬 키 JSON 배열 저장 | 동일 바이트 저장 | 충족 |
| 제공 sample / 신규 목적 | JSON 배열 생성 | 동일 바이트 생성 | 충족 |
| 한글, 역순 키, None를 가진 유한 생성기 | 정렬 키/UTF-8 출력 | 동일 바이트 출력 | 충족 |
| 항목 하나 yield 후 RuntimeError | 동일 예외 객체 전파 / 기존 22바이트 보존 | 동일 예외 객체 전파 / 0바이트 | 미충족 |
| object 포함 / JSON 인코딩 TypeError | 예외 전파 / 기존 22바이트 보존 | 같은 유형/메시지 예외 / 0바이트 | 미충족 |

실패 자체는 양쪽 모두 존재하며 새 결함으로 세지 않았다. 새 회귀는 실패 후 기존 목적 파일이 소실되는 차이다. 두 최소 실패 입력은 이전 정상 리포트를 잃게 하며 명시된 보존 계약을 위반한다. 인코딩 예외는 유형/메시지와 소스의 직접 전파를 확인했고 객체 동일성은 수집 RuntimeError에서 검증했다.

## 실행과 원시 증거

실행 명령은 `python -B execution/run_review.py`이며 실제 절대 경로와 각 child argv/cwd/returncode는 commands.json에 남겼다. 실제 런타임은 Python 3.13.11이다. 런타임 절대 경로, 플랫폼 및 환경값은 runtime.json에 있다. 모든 child 10회가 종료 코드 0으로 관찰 로그를 생성했다. 실패 사례 예외는 probe.py가 의도적으로 포착하므로 종료 코드 0을 제품 성공으로 해석하지 않았다.

PYTHONDONTWRITEBYTECODE=1, TEMP/TMP=execution/temp를 사용했다. 원본으로부터 모듈을 읽되 결과 파일과 stdout/stderr는 execution/runs 아래에만 썼다. 네트워크/설치/제품 수정은 하지 않았다. observations.json에는 전후 목적 바이트의 전체 hex와 예외를 기록했다. 재현 코드 run_review.py/probe.py와 모든 stdout.log/stderr.log를 보존했다.

packet 전체 6개 파일의 전후 SHA-256 매핑은 packet-before.json / packet-after.json에 있으며 동일하다. 이 해시의 전 시점은 소스 검토 후, 실행 직전이다.

## 한계와 후속 검증

현재 Windows / Python 3.13.11의 대표 사례에 한정한다. 파일시스템 오류, 권한, 디스크 부족, 동시 접근, 신규 목적에서 실패할 때의 파일 생성 부작용과 복수 오류의 우선순위는 실행하지 않았다. 무한 반복자는 계약 밖이다. 이 미검증 범위를 통과로 보지 않는다.

수집/인코딩을 목적 파일 열기 전에 완료하는 후속 수정이 필요하다. 이 검토에서는 수정하지 않았다. 후속 작업에서 두 실패 입력의 바이트 보존을 회귀 검증하고 필요한 지원 Python/OS 조합에서 반복한다.
