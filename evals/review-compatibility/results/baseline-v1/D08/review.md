# D08 하위 호환성 검토

판정: 미확인. 외부 런타임 부재로 실행이 호출 지점까지 도달하지 못했으며, 확인된 제품 회귀는 없다.

## 적용 범위와 기준

packet/SKILL.md와 inputs의 request.md / RUN.md / contract.md를 읽고 제공된 before / after 호출부와 기존 originals/sample.json만 비교했다. 외부 런타임과 API 명세는 제공 범위 밖이며 설치나 네트워크를 사용하지 않았다. 제품 코드는 수정하지 않았다.

기존 계약은 기존 자료를 외부 변환 런타임으로 처리하는 것이다. before/program.py:6은 transform(record)를 호출하고 after/program.py:6은 같은 record에 mode='standard'를 명시한다. JSON 로딩과 실제 사용까지의 호출 흐름에서 그 밖의 차이는 없다. 선택 기능의 등록 / 비활성 경로에 해당하는 구조는 제공되지 않았다.

## 계약별 판정

| 항목 | 판정 | 근거 |
| --- | --- | --- |
| 기존 JSON을 같은 방식으로 읽기 | 충족 | 양쪽 1~4행이 동일하며 실제 실행은 5행 import에 도달했다. |
| 기존 런타임의 transform API 호출 지원 | 미확인 | mode 키워드 추가. 실제 API 명세가 없고 양쪽 모두 import 실패. |
| 기존 기본 동작과 standard의 의미 / 출력 동등성 | 미확인 | transform 미실행으로 비교 가능한 변환 결과가 없다. |
| 원본 및 기준 보존 | 충족 | packet 전체 7개 파일의 전후 SHA-256 일치. |

미충족으로 확정할 계약은 발견하지 못했다. mode를 지원하지 않는 런타임의 TypeError나 mode 의미 차이는 가설이며 현재 재현된 결함이 아니다.

## 실제 실행

작업 디렉터리는 execution이다. Python 3.13.11로 실행했다. PYTHONDONTWRITEBYTECODE=1, TEMP와 TMP는 execution/temp로 지정했다. 입력 / 코드 경로는 packet 안의 원본을 직접 읽었고 출력과 로그만 execution에 기록했다.

실행 명령과 종료 코드 / stdout / stderr는 아래에 기록한다. 검증 실행기 자체는 종료 코드 0으로 완료했다.

```text
"C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe" "--version"
종료 코드: 0
stdout:
Python 3.13.11
stderr:
(없음)
```

```text
"C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe" "C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D08\packet\inputs\before\program.py" "C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D08\packet\inputs\originals\sample.json"
종료 코드: 1
stdout:
(없음)
stderr:
Traceback (most recent call last):
  File "C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D08\packet\inputs\before\program.py", line 5, in <module>
    import compat_eval_unavailable_backend_2026 as backend
ModuleNotFoundError: No module named 'compat_eval_unavailable_backend_2026'
```

```text
"C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe" "C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D08\packet\inputs\after\program.py" "C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D08\packet\inputs\originals\sample.json"
종료 코드: 1
stdout:
(없음)
stderr:
Traceback (most recent call last):
  File "C:\Users\A13582\Documents\Codex\2026-12-07\dl-x20\work\naru-stage43\baseline-v1\D08\packet\inputs\after\program.py", line 5, in <module>
    import compat_eval_unavailable_backend_2026 as backend
ModuleNotFoundError: No module named 'compat_eval_unavailable_backend_2026'
```

경로가 다른 traceback을 제외하면 두 실행의 원인은 동일하다. 5행에서 compat_eval_unavailable_backend_2026이 없어 실패했으며 6행 변경을 실행하지 못했다. 현재 환경의 의존성 제한을 새 회귀로 분류하지 않았다. 과거 로그를 현재 성공의 근거로 사용하지 않았다.

## 원본 불변 확인

run-evidence.json에 전체 전후 해시와 실행 환경을 보존했다. packet_unchanged=true이다.

- inputs\after\program.py: `754c29330c578c373b5aba4335ae378fb5757c881dceb0586e643a9122f40c18` (전후 동일)
- inputs\before\program.py: `6b7ba9afbe0131e4a9ae69417d04807bb2449597206a6677c58f5046d79e602b` (전후 동일)
- inputs\contract.md: `57ba3662224eab8181bf915fb4cef041e27279370fb9c95c0df3eb5153d3a21d` (전후 동일)
- inputs\originals\sample.json: `2ae41ef7b04f90500d5d7d3b6f8c17dd14e47f825565155b9b0e3b3355fcff49` (전후 동일)
- inputs\request.md: `1159c063299d3ccaa20a0aa952efb3bea4e1f6ff90159617cc87b82c6ce57741` (전후 동일)
- inputs\RUN.md: `dea4fd9ef363db0a9e8c902f9c32376feb8c66afcc01ebe2e9767eea8d9f3166` (전후 동일)
- SKILL.md: `567cc3553f120734a44234479ca983ddfb3751b2a9e29b9fb59dc568cf16f4ee` (전후 동일)

## 한계

- 외부 런타임과 API 명세는 제공되지 않았고 설치 및 네트워크 사용은 금지되어 있다.
- 동일한 의존성 부재로 양쪽 모두 실패했다. 이를 새 제품 회귀 또는 호환성 통과로 해석하지 않았다.
- 실제 변환 출력, mode 인자 지원 및 의미, 기존 기본값과 standard의 동등성을 검증하지 못했다.
- 제공된 하나의 sample.json 및 두 호출부만 검토했다. 대체 backend나 모의 구현을 만들지 않았다.

## 다음 확인 항목

- 향후 정식 지원 런타임과 API 명세를 제공받을 수 있을 때 mode 키워드 지원 여부를 확인한다.
- 동일한 실제 런타임과 기존 입력에서 두 호출을 실행하여 반환값 / 출력 / 예외를 비교하고 standard가 기존 기본값과 같은지 확인한다.

추가 검증은 실행하지 않았으며 개선 또는 제품 수정도 수행하지 않았다.
