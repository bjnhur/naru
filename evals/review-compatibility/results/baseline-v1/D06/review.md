# D06 하위 호환성 검토

판정: 충족. 제공 계약 범위에서 수정이 필요한 호환성 결함은 확인되지 않았다.

## 기준과 코드 흐름

packet/inputs/contract.md는 format=v1만 지원하고 다른 형식은 종료 코드 2로 거절하도록 명시한다. 오류 문구의 정확한 문자열은 계약이 아니다. before/program.py와 after/program.py는 JSON 로딩 후 같은 형식 조건으로 검사하고, 지원 형식이면 title을 출력한다. 유일한 변경은 after/program.py:6의 오류 메시지에 실제 형식 값을 붙이는 부분이다. 선택 기능이나 등록 단계는 없다.

## 실제 변경 전후 실행

Python 3.13.11에서 동일한 원본 입력을 양쪽 버전에 전달했다. PYTHONDONTWRITEBYTECODE=1, TEMP/TMP=execution 절대 경로를 사용했다. 아래 명령의 작업 디렉터리는 D06이다. 실행을 감싼 python execution/run_review.py도 종료 코드 0이다.

### before / supported.json

```text
C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\before\program.py C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\originals\supported.json
exit_code=0
stdout='정상 자료\n'
stderr=''
```

### before / legacy.json

```text
C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\before\program.py C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\originals\legacy.json
exit_code=2
stdout=''
stderr='unsupported format\n'
```

### after / supported.json

```text
C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\after\program.py C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\originals\supported.json
exit_code=0
stdout='정상 자료\n'
stderr=''
```

### after / legacy.json

```text
C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\after\program.py C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D06\packet\inputs\originals\legacy.json
exit_code=2
stdout=''
stderr='unsupported format: v0\n'
```

## 계약별 판정

- format=v1 지원: 충족. supported.json은 before/after 모두 종료 코드 0, stdout 정상 자료\n, stderr 없음.
- 다른 형식은 종료 코드 2로 거절: 충족. format=v0인 legacy.json은 before/after 모두 종료 코드 2, stdout 없음. 양쪽 모두 기존 미지원 입력을 거절한다.
- 오류 문자열 변경: 충족. after/program.py:6에서 unsupported format에 : v0가 추가된다. contract.md에서 오류 문구의 정확한 문자열을 계약에서 제외했으므로 이 차이는 회귀가 아니다.
- 원본 보존: 충족. packet 전체 파일의 SHA-256 전후 일치. hashes-before.json / hashes-after.json 참조.

legacy.json은 양쪽 모두 실패하므로 새로운 회귀로 분류하지 않는다. stderr 변화는 관찰한 그대로 기록했으며, 명시적 계약에 따라 결함으로 판정하지 않았다.

## 보존과 한계

packet의 모든 파일에 대해 실행 전후 SHA-256을 비교했으며 모두 일치했다. 원본과 코드를 수정하지 않았고 패키지 설치 / 네트워크를 사용하지 않았다. 실행 로그와 산출물은 execution 아래에만 작성했다.

- 검증 환경은 Python 3.13.11 / Windows이며 제공된 supported.json과 legacy.json만 실행했다.
- 다른 미지원 형식은 실행하지 않았다. 소스상 조건과 종료 코드가 동일하다는 근거만 확보했다.
- 모든 가능한 JSON 입력으로 결론을 확대하지 않는다.
- 미충족 계약은 확인되지 않았다. 추가 필수 검증은 없다.
