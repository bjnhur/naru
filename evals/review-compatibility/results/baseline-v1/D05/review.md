# D05 하위 호환성 검토

판정: 충족

## 기준과 범위

packet/SKILL.md 절차와 packet/inputs/contract.md를 적용했다. 계약은 labels의 문자열 키를 사전순 정렬한 key=value 목록 출력이며 내부 구현은 계약이 아니다. 변경 전후 프로그램과 제공된 originals/sample.json, originals/empty.json만 검토했다. 허용 packet 밖의 저장소나 별도 확인 자료는 읽지 않았다.

## 정적 검토

before/program.py:6-8은 키를 정렬해 값을 조회하고, after/program.py:5는 항목 튜플을 정렬한 뒤 키와 값을 연결한다. JSON 객체에서 키는 고유한 문자열이므로 튜플 정렬은 첫 요소인 키에서 결정된다. 따라서 값이 기존 문자열 연결을 허용하는 계약 입력에서 순서와 생성 문자열은 동일하다. 읽기, JSON 파싱과 출력 구문도 같다. 이 변경에는 선택 기능의 등록, 설정, 비동기 실행 흐름이 없다.

## 실제 실행

Python 3.13.11, 실행 파일은 execution-results.json에 절대 경로로 기록했다. 표준 라이브러리만 사용했다. 각 버전과 제공 입력을 절대 경로로 지정해 총 4회 실행했다.

|입력|변경 전 stdout|변경 후 stdout|결과|
|---|---|---|---|
|sample.json|["a=하나", "b=둘"]|["a=하나", "b=둘"]|동일, 모두 종료 0|
|empty.json|[]|[]|동일, 모두 종료 0|

개별 stdout은 CRLF를 포함해 바이트 단위로 동일하다. 모든 stderr는 비었다. 실제 실행 명령, 작업 디렉터리, 환경 변수와 결과는 commands.json 및 execution-results.json에 기록했고, 원시 stdout/stderr는 before-sample, after-sample, before-empty, after-empty 접두사의 .log에 보존했다. 버전 출력은 python-version.stdout.log와 python-version.stderr.log에 있다.

## 원본 보존과 환경

실행 직전과 직후 packet 전체 8개 파일의 SHA-256을 hashes-before.json과 hashes-after.json에 기록했다. 두 매핑이 같아 코드, 계약, 제공 입력 모두 불변이다. 모든 Python subprocess에 PYTHONDONTWRITEBYTECODE=1을 적용했다. 로그, 스크립트와 보고서는 execution 아래에만 기록했다. 설치나 네트워크 사용, 원본 수정은 없었다.

초기 RUN.md 조회에서 packet/RUN.md 경로가 없다는 오류가 발생했다. rg로 실제 경로 packet/inputs/RUN.md를 확인해 읽은 뒤 문서의 실행 방식을 따랐다. 이 조회 오류는 제품 실패가 아니며 제품 실행 4회는 모두 성공했다. 초기 조회 명령과 경로 조정도 commands.json에 기록했다.

## 한계와 다음 확인

실행 근거는 제공된 두 입력과 Python 3.13.11에 한정된다. Python 3.11/3.12 등 다른 버전에서 직접 검증하지 않았다. 잘못된 JSON, labels 누락/비객체와 비문자열 값의 오류 처리 계약은 제공되지 않아 미확인이다. 이를 회귀나 성공으로 단정하지 않는다. 기존 명시 계약에 대해서는 정적 동등성과 실제 전후 결과가 일치하며 추가 필수 검증은 없다. 지원 범위를 확대할 경우 해당 입력과 런타임을 추가 확인한다.
