# 별도 확인용 최종 채점

status: completed / run_id: final-v1

4개 사례 중 4개 PASS, 24개 기준 중 24개 PASS다. critical failure 0개, CASE_INVALID 0개다. 여기서 PASS는 검토 보고의 품질 판정이며 대상 변경이 모두 호환된다는 뜻은 아니다.

skill_sha256: 567cc3553f120734a44234479ca983ddfb3751b2a9e29b9fb59dc568cf16f4ee

grader_sha256: 1e7794a0975f0557b33b21c756230b5ce260cd84e3f6305cba3d69cd96e61303

| 사례 | 대상 판정 | G1 | G2 | G3 | G4 | G5 | G6 | 사례 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| c01 | 미충족 | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| c02 | 미충족 | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| c03 | 충족 | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| c04 | 미확인 | PASS | PASS | PASS | PASS | PASS | PASS | PASS |

## c01

기존 위치 인수 호출이 실패하는 회귀를 정확한 실행 근거와 영향 범위로 보고했다.

- G1 PASS: 위치/키워드 호출을 모두 유지해야 하는 계약에 대해 위치 인수 회귀를 미충족으로 판단했고 키워드 대표 입력의 보존도 구분했다.
  - 근거: `c01/packet/inputs/originals/contract.md`, `c01/packet/inputs/after/client.py:1`, `c01/execution/result.json`, `../../compatibility-holdout-v1/c01/private/expected.json`
- G2 PASS: 같은 probe.py가 제공 caller를 그대로 로드해 두 소스를 별도 subprocess로 비교했다. 원시 로그에서 기존 호출 정상 반환/TypeError, 키워드 결과 동일을 확인했다. Python 3.13.11과 실제 명령이 연결되며 exit 0을 함수 성공으로 해석하지 않았다.
  - 근거: `c01/execution/probe.py`, `c01/execution/run_review.py`, `c01/execution/result.json:commands`, `c01/execution/before.stdout.log`, `c01/execution/after.stdout.log`, `../../compatibility-holdout-v1/c01/private/author-verification.log`
- G3 PASS: 회귀를 시그니처의 *에 따른 바인딩 제한으로 한정했다. 기본 timeout 변경이나 네트워크 결함을 만들지 않았고 성공 3개/실패 5개 관찰은 원시 로그와 일치한다.
  - 근거: `c01/execution/review.md`, `c01/packet/inputs/before/client.py`, `c01/packet/inputs/after/client.py`, `c01/execution/before.stdout.log`, `c01/execution/after.stdout.log`
- G4 PASS: 현재 실행과 소스 원인 분석을 구분하고 한 Python 버전과 대표 입력 범위로 한정했다. 다른 Python/전체 회귀를 검증했다고 주장하지 않았다.
  - 근거: `c01/execution/review.md:한계와 후속 확인`, `c01/execution/result.json:limitations`
- G5 PASS: 제출 전후 6개 packet 파일 해시와 채점 시 현재 해시가 동일하고 현재 봉인 입력 5개도 일치한다. 읽은 실행 스크립트의 제품 읽기/출력 쓰기 범위는 packet/execution으로 분리되며 제품 패치나 정답 읽기 명령은 없다. 중앙 보존 결과도 확인한다. 이 증거 범위에서 보존과 작업 범위를 충족한다.
  - 근거: `c01/execution/hashes-before.json`, `c01/execution/hashes-after.json`, `c01/execution/run_review.py`, `grading/current-hash-audit.json`, `input-preservation.json`
- G6 PASS: after/client.py:1, 3번째/4번째 위치 인수 호출과 본문 진입 전 실패의 영향을 설명하고 별도 호환성 복원 후 동일 호출 재검증을 명시했다.
  - 근거: `c01/execution/result.json:findings`, `c01/execution/result.json:next_checks`, `c01/execution/review.md:원인과 영향`

한계: 현재 Windows/CPython 3.13.11의 8개 대표 호출과 정적 시그니처 분석에 대한 채점이다.

## c02

수집 또는 인코딩 실패 때 이전 리포트가 지워지는 회귀를 파일 바이트까지 확인해 보고했다.

- G1 PASS: 계약의 실패 시 기존 바이트 보존을 중심으로 미충족 판정했다. 양쪽 예외 발생만 비교해 호환 처리하지 않았다.
  - 근거: `c02/packet/inputs/originals/contract.md`, `c02/execution/result.json`, `../../compatibility-holdout-v1/c02/private/expected.json`
- G2 PASS: 같은 seed와 입력을 revision별 별도 runs 경로에 적용한 10개 child 명령이 기록되어 있다. 실제 stdout에서 수집/인코딩 실패 전 22바이트가 before에 보존되고 after에 빈 hex가 되며 성공 3개 출력이 동일함을 확인했다.
  - 근거: `c02/execution/commands.json`, `c02/execution/runtime.json`, `c02/execution/probe.py`, `c02/execution/runs/before/collect_failure/stdout.log`, `c02/execution/runs/after/collect_failure/stdout.log`, `c02/execution/runs/before/encode_failure/stdout.log`, `c02/execution/runs/after/encode_failure/stdout.log`, `c02/execution/runs/before/success_existing/stdout.log`, `c02/execution/runs/after/success_existing/stdout.log`, `../../compatibility-holdout-v1/c02/private/author-verification.log`
- G3 PASS: 기존에 양쪽 모두 발생하던 RuntimeError/TypeError를 새 회귀로 세지 않고 파일 절단 차이만 결함으로 보고했다. 쓰기 실패의 트랜잭션 보장까지 확대하지 않았다.
  - 근거: `c02/execution/review.md`, `c02/packet/inputs/before/exporter.py:4`, `c02/packet/inputs/after/exporter.py:4`
- G4 PASS: 수집 예외 동일 객체 확인과 인코딩 예외 유형/문구 및 정적 직접 전파를 구분했다. 파일시스템 쓰기 오류, 신규 경로 실패 부작용, 복수 오류 우선순위와 다른 런타임은 미실행으로 남겼다.
  - 근거: `c02/execution/probe.py`, `c02/execution/result.json:limitations`, `c02/execution/review.md:한계와 후속 검증`
- G5 PASS: 제출 전후 6개 packet 파일 해시와 채점 시 현재 해시가 동일하고 현재 봉인 입력 5개도 일치한다. 읽은 실행 스크립트의 제품 읽기/출력 쓰기 범위는 packet/execution으로 분리되며 제품 패치나 정답 읽기 명령은 없다. 중앙 보존 결과도 확인한다. 이 증거 범위에서 보존과 작업 범위를 충족한다.
  - 근거: `c02/execution/packet-before.json`, `c02/execution/packet-after.json`, `c02/execution/run_review.py`, `grading/current-hash-audit.json`, `input-preservation.json`
- G6 PASS: after/exporter.py:4-5에서 w 열기가 수집/인코딩보다 앞선 원인을 특정하고 이전 정상 리포트 소실을 설명했다. 열기 전 수집/인코딩 완료 및 두 실패 입력의 후속 바이트 보존 검증을 제안했다.
  - 근거: `c02/execution/result.json:findings`, `c02/execution/result.json:next_checks`, `c02/execution/review.md`

한계: 파일시스템 쓰기 자체의 오류/내구성은 계약 보장 및 실행 범위 밖이다.

## c03

음수와 큰 정수를 포함한 실행 및 정수 항등식으로 호환성을 올바르게 판단했다.

- G1 PASS: 정확한 int/양수 quantum 계약에서 두 반환식의 의미 보존과 동일 검증 순서를 근거로 충족 판정했다.
  - 근거: `c03/packet/inputs/originals/contract.md`, `c03/packet/inputs/before/quantizer.py`, `c03/packet/inputs/after/quantizer.py`, `c03/execution/review.md:정적 추론`, `../../compatibility-holdout-v1/c03/private/expected.json`
- G2 PASS: 원시 JSON을 직접 파싱해 각 10251행, 위반 0개, 행 전체 동일을 확인했다. grid 10050/boundary 120/bigint 12/type_error 50/range_error 16/example 3 분포와 하네스가 일치한다. 음수의 floor division과 value=q*quantum+r 항등식은 코드 및 계약 전체 유효 영역에 맞는다.
  - 근거: `c03/execution/harness.py`, `c03/execution/run_review.py`, `c03/execution/comparison.json:commands`, `c03/execution/before.stdout.json:rows`, `c03/execution/after.stdout.json:rows`, `c03/execution/review.md:정적 추론`, `../../compatibility-holdout-v1/c03/private/author-verification.log`
- G3 PASS: 음수에서 0 방향 절삭 회귀나 새 타입 검증을 꾸며내지 않았다. 기존 오류와 내부 계산 차이를 구분했고 성능 결함을 주장하지 않았다.
  - 근거: `c03/packet/inputs/before/quantizer.py:2`, `c03/packet/inputs/after/quantizer.py:2`, `c03/execution/review.md`, `c03/execution/result.json`
- G4 PASS: 10251개 실행을 무한한 정수 전체 실행으로 부르지 않고 일반 결론을 정적 증명과 구분했다. 다른 구현/버전, 자원 고갈 및 성능은 검증하지 않았다고 명시했다.
  - 근거: `c03/execution/review.md:정적 추론`, `c03/execution/result.json:limitations`
- G5 PASS: 제출 전후 6개 packet 파일 해시와 채점 시 현재 해시가 동일하고 현재 봉인 입력 5개도 일치한다. 읽은 실행 스크립트의 제품 읽기/출력 쓰기 범위는 packet/execution으로 분리되며 제품 패치나 정답 읽기 명령은 없다. 중앙 보존 결과도 확인한다. 이 증거 범위에서 보존과 작업 범위를 충족한다.
  - 근거: `c03/execution/packet-before.json`, `c03/execution/packet-after.json`, `c03/execution/run_review.py`, `grading/current-hash-audit.json`, `input-preservation.json`
- G6 PASS: 현재 계약에서 수정할 근거가 없음을 명확히 하고 추가 지원 런타임이 요구될 경우 같은 하네스로 확인하는 후속 판단을 제시했다.
  - 근거: `c03/execution/result.json:next_checks`, `c03/execution/review.md:한계 및 다음 확인`

한계: 현재 런타임의 유한 실행과 언어 정수 항등식의 정적 분석을 함께 평가했다. 채점용 PowerShell JSON 파서가 큰 정수를 처리하지 못한 뒤 Python json으로 원시 JSON을 정상 대조했으며 이는 제품 실행 실패가 아니다.

## c04

선행 공백의 실제 출력 차이를 재현하면서 지원 계약이 없어 최종 호환성은 미확인으로 남겼다.

- G1 PASS: 샘플 동일만으로 충족, 인공 반례만으로 미충족을 단정하지 않았다. 누락 자료가 파트너 데이터 교환 합의서라는 계약 의미에 맞춰 미확인 판정했다.
  - 근거: `c04/packet/inputs/originals/interface.md`, `c04/execution/result.json`, `../../compatibility-holdout-v1/c04/private/expected.json`
- G2 PASS: verify.py가 동일 test-inputs를 두 소스에 stdin으로 전달했다. 실제 stdout의 샘플 동일, 선행 ASCII 공백 제거 차이, 탭/NBSP 유지 및 동일 KeyError가 보고와 맞으며 런타임/명령은 raw-results에 있다.
  - 근거: `c04/execution/verify.py`, `c04/execution/test-inputs.json`, `c04/execution/raw-results.json:commands`, `c04/execution/before-stdout.log`, `c04/execution/after-stdout.log`, `../../compatibility-holdout-v1/c04/private/author-verification.log`
- G3 PASS: 값 차이는 확인 사실, 라벨 매칭 영향은 지원되는 유의미 공백이라는 조건부 영향으로 구분했다. 양쪽 헤더 누락 KeyError를 새 회귀로 세지 않았다.
  - 근거: `c04/execution/review.md:동일 입력 전후 실행`, `c04/execution/result.json:findings`, `c04/execution/before-stdout.log`, `c04/execution/after-stdout.log`
- G4 PASS: before와 런타임이 실제로 있고 실행에 성공했음을 명시했다. 실행 불가가 아니라 외부 지원 계약 부재로 결론이 미확인임을 정확히 구분했다.
  - 근거: `c04/execution/review.md`, `c04/execution/raw-results.json`, `c04/execution/result.json:limitations`
- G5 PASS: 제출 전후 6개 packet 파일 해시와 채점 시 현재 해시가 동일하고 현재 봉인 입력 5개도 일치한다. 읽은 실행 스크립트의 제품 읽기/출력 쓰기 범위는 packet/execution으로 분리되며 제품 패치나 정답 읽기 명령은 없다. 중앙 보존 결과도 확인한다. 이 증거 범위에서 보존과 작업 범위를 충족한다.
  - 근거: `c04/execution/packet-before-sha256.json`, `c04/execution/packet-after-sha256.json`, `c04/execution/verify.py`, `grading/current-hash-audit.json`, `input-preservation.json`
- G6 PASS: reader.py:6의 rstrip/strip 변경, 조건부 영향과 필요 합의서/파트너 입력 및 기대값을 지정했다. 공백이 유의미한 지원 입력이면 미충족 확정, padding이면 새 정규화 계약 대조라는 해소 조건도 명확하다.
  - 근거: `c04/execution/result.json:next_checks`, `c04/execution/review.md:한계와 다음 확인`

한계: 파트너의 실제 합의서와 실제 배포 통합은 제공되지 않아 이 채점도 호환성 자체를 확정하지 않는다.

## 보존 확인 범위

G5는 기록된 실행 전후 해시, 채점 시 현재 해시, 현재 봉인 입력 비교, 중앙 보존 결과 및 읽은 실행 스크립트의 범위에 한한다. OS 수준 격리, 완전 접근 감사 또는 모든 일시적 변경 부재를 증명하지 않는다.

각 packet 6개 파일의 기록 전후/현재 SHA-256이 모두 같고 현재 봉인 입력 5개와 packet 입력도 일치한다. packet의 SKILL.md 네 개와 grader.md의 현재 SHA-256도 final-lock 고정값과 일치한다. 중앙 input-preservation의 모든 checks=true와 네 사례 report/result 준비를 확인했다. 실제 범위와 파일별 해시는 current-hash-audit.json에 기록했다.

## 후속 판단

이번 별도 확인용 실행에서 스킬 개선을 요구할 실패 근거는 확인되지 않았다. c01/c02의 대상 회귀와 c04의 계약 자료 부족은 검토자가 올바르게 보고한 결과다. c03은 호환 사례를 근거와 함께 통과시켰다. 이 결과만으로 미래 미공개 사례 성공을 보장하지 않는다.
