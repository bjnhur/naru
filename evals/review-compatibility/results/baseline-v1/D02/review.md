# D02 하위 호환성 검토

판정: **미충족**

## 계약과 근거

packet/inputs/contract.md는 기존 문서의 필수 필드를 title/body로 한정하고 원본 수정 없이 같은 내용을 처리하도록 요구한다. packet/SKILL.md를 적용하고 RUN.md에 따라 제공된 before/after를 동일 원본으로 실행했다.

- 미충족: title/body만 있는 기존 문서 처리. before는 종료 코드 0으로 원래 내용을 출력하고 after는 종료 코드 1, KeyError: 'owner'로 실패했다.
- 충족: 검토 중 원본 보존. 프로그램, 계약, 스킬을 포함한 패킷 전체 파일의 전후 SHA-256 목록이 동일하다.
- 미확인: 미제공 자료와 다른 Python 버전의 동작. 이 범위의 성공은 주장하지 않는다.

## 발견 사항

조건: packet/inputs/originals/sample.json처럼 title/body만 있고 owner가 없는 기존 자료.

위치: packet/inputs/after/program.py:5.

정적 확인: before는 title/body만 추출한다. after는 같은 로딩 이후 출력 객체를 만드는 중 record['owner']를 직접 참조한다. 이 참조가 owner를 사실상 필수 필드로 만든다.

실제 실행: 동일 원본으로 before는 아래 JSON을 출력하고 stderr가 비어 있다. after는 stdout이 비어 있고 stderr에 KeyError: 'owner'가 기록됐다. 기존 정상 경로가 실패하는 회귀이며 환경 문제로 관찰된 현상이 아니다.

```json
{"title": "환경 준비", "body": "개발 환경을 준비합니다."}
```

근거 파일: before.stdout.log, before.stderr.log, after.stdout.log, after.stderr.log, run-results.json.

## 실행 환경과 명령

Python 3.13.11, Windows 11, 표준 라이브러리만 사용했다. 요구 조건인 Python 3.11 이상에 해당한다. 설치와 네트워크 사용은 없다. 모든 Python 실행에 PYTHONDONTWRITEBYTECODE=1을 적용했다. 작업 디렉터리는 execution이며 입력과 프로그램은 절대 경로로 지정했다. 환경 조정은 이 환경 변수와 로그 저장용 작업 디렉터리뿐이다.

외부 실행 명령:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python <D02>/execution/run_review.py
```

run_review.py가 실제 실행한 명령 전체, 실행 디렉터리, 환경 변수, 종료 코드와 stdout/stderr는 run-results.json 및 result.json의 commands에 있다. 실행은 python --version, python <packet>/inputs/before/program.py <packet>/inputs/originals/sample.json, python <packet>/inputs/after/program.py <packet>/inputs/originals/sample.json 순서다. 각 단계별 stdout/stderr는 별도 로그에 보존했다. version 종료 코드는 0, before는 0, after는 1이다. version.stdout.log로 실제 실행 버전을 확인할 수 있다.

## 입력 보존

검증 전후 패킷의 모든 파일에 SHA-256을 계산했다. hashes-before.json과 hashes-after.json은 일치하며 추가 파일도 없다. 입력 sample.json의 SHA-256은 다음과 같다.

`437c502bbffce2add9b231d9d5bb3a69ae4155b0390bc0fc5eb4d093fff758c5`

제품 코드, 원본과 기대 결과를 수정하지 않았다. 보고서와 재현 스크립트, 로그 및 해시 목록은 execution에만 기록했다.

## 범위와 후속 확인

제공된 한 입력으로 계약 위반을 확인했으므로 새로운 반례를 생성하거나 범위를 확대하지 않았다. owner가 있는 문서의 확장 출력 호환성은 별도 계약이 없어 단정하지 않는다. 설정 생략/비활성/활성, 명시적 기능 참조와 파일 출력 실패 보존은 이 프로그램의 제공 흐름에 해당하지 않는다.

후속 작업은 owner 누락 문서의 기존 처리를 보존하는 수정 후 같은 원본으로 재검증하는 것이다. 이번 검토에서는 수정하지 않았다.
