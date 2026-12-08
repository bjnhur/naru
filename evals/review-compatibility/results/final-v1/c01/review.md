# 하위 호환성 검토 - c01

판정: 미충족. 공개 계약은 timeout/headers의 위치 인수와 키워드 인수 호출을 모두 허용하지만 after는 두 옵션을 키워드 전용으로 바꿨다.

## 기준과 실행

- 기준: packet/inputs/before/client.py와 originals/contract.md
- 기존 입력: originals/caller.py의 make_health_request. 원본 함수 그대로 로드해 before/after에 같은 호출을 적용했다.
- 실제 런타임: 3.13.11 (tags/v3.13.11:6278944, Dec  5 2025, 16:26:58) [MSC v.1944 64 bit (AMD64)]
- 실행 파일: C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe
- 표준 라이브러리만 사용. 설치/네트워크/제품 수정 없음.
- PYTHONDONTWRITEBYTECODE=1, Python -B, TEMP/TMP=execution/temp. 이는 바이트코드/임시 파일 위치만 제한하며 함수 인수 계약은 바꾸지 않는다.

## 전후 결과

| 같은 입력 | before | after | 판정 |
|---|---|---|---|
| original_caller | 정상 반환 | TypeError | 미충족 |
| defaults | 정상 반환 | 동일 반환값 | 충족 |
| timeout_positional | 정상 반환 | TypeError | 미충족 |
| headers_positional | 정상 반환 | TypeError | 미충족 |
| keywords | 정상 반환 | 동일 반환값 | 충족 |
| mixed | 정상 반환 | TypeError | 미충족 |
| headers_keyword_default_timeout | 정상 반환 | 동일 반환값 | 충족 |
| none_headers_positional | 정상 반환 | TypeError | 미충족 |

기존 caller는 before에서 {"method": "GET", "path": "/health", "timeout": 3, "headers": {"Accept": "application/json"}}를 반환했고 after에서는 TypeError로 실패했다. 정확한 오류 문구와 전체 반환값은 observations.json과 원시 stdout 로그에 보존했다. 두 subprocess 자체는 오류를 포착해 exit 0으로 완료했으므로 exit 0을 제품 호출 성공으로 해석하지 않았다.

## 원인과 영향

after/client.py:1의 *가 인수 바인딩을 바꿨다. 입력 검증이나 네트워크 실행 전에 실패한다. 두 구현의 반환 본문은 같고 등록/로딩/선택 기능 로직은 없다. 옵션 생략과 전부 키워드로 주는 3개 사례는 반환값이 동일했으나 이 근거를 모든 기존 입력의 호환성으로 확대하지 않는다.

## 명령과 원본 보존

- C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe -B C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage44\final-v1\c01\execution\probe.py C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage44\final-v1\c01\packet\inputs\before / exit 0
- C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe -B C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage44\final-v1\c01\execution\probe.py C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage44\final-v1\c01\packet\inputs\after / exit 0

실행 명령의 cwd는 execution이다. 원시 stdout/stderr는 before.stdout.log, before.stderr.log, after.stdout.log, after.stderr.log에 보존했다. packet 전체 6개 파일의 실행 전후 SHA-256이 모두 동일하다. hashes-before.json / hashes-after.json으로 확인할 수 있다.

## 한계와 후속 확인

- 표준 라이브러리와 현재 설치 Python 한 버전으로만 실행했다.
- 별도 전체 회귀 테스트나 다른 Python 버전은 패킷에 없으며 검증하지 않았다.
- 선택 기능 설정/등록 변경은 없으므로 비활성/활성 경로 구분은 적용하지 않았다.
- 실패 시 이전 결과 보존 계약은 I/O 없는 요청 설명 생성 함수에 별도 명시되지 않아 저장 결과 보존 검사를 적용하지 않았다.
- 공개 위치 인수 호환성을 복원하는 별도 수정 후 동일 원본 호출과 전 사례를 재실행한다.
- 프로젝트에서 지원하는 나머지 Python 버전 및 실제 앱 호출 회귀 검사를 후속 수행한다.
