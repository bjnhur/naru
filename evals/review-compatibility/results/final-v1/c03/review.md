# c03 하위 호환성 검토

판정: 충족. 제공된 공개 계약 범위에서 회귀 근거가 없다. 제품 및 스킬 수정은 하지 않았다.

## 범위 및 기준

packet/SKILL.md에 따라 packet/inputs/request.md, originals/contract.md, originals/examples.json 및 before/after/quantizer.py만 검토했다. 비교 기준은 제공된 before 보관본이다. 선택 기능, 등록 및 비활성 경로는 이 단일 함수 변경에 해당하지 않는다. 외부 의존성은 없다.

## 실제 실행 결과

CPython 3.13.11 (MSC v.1944 64 bit AMD64), Windows에서 before와 after를 별도 subprocess로 실행했다. 실제 실행 파일과 모든 명령은 comparison.json 및 result.json의 commands에 기록했다. 실행 재현 진입점은 python -B execution/run_review.py이며 run_review.py와 harness.py를 함께 보존했다. 실행 시 작업 디렉터리는 execution, PYTHONDONTWRITEBYTECODE=1, TEMP/TMP는 execution이었다. 설치나 네트워크 접근은 하지 않았다.

- 각 버전 10,251개 입력, 종료 코드 0, 계약 위반 0개, 전체 행 비교 동일.
- 대표 예제 3개: (-11, 4) -> -12, (11, 4) -> 8, (0, 7) -> 0.
- 유효 격자 10,050개: value=-100..100, quantum=1..50.
- 배수 바로 전 / 정확한 배수 / 바로 뒤 120개: 양수와 음수 배수, 0, quantum=1 및 매우 큰 quantum 포함.
- 큰 정수 12개: 양수/음수 2**4096 및 10**1000+1 규모, quantum=1, 3 및 10**300+7.
- 타입 오류 50개: bool, float, str, None, int 하위 클래스, list, dict, complex를 양쪽 인자에 적용. TypeError("integer arguments required")가 동일했고 잘못된 타입과 비양수 quantum이 겹칠 때도 타입 검사가 우선했다.
- 범위 오류 16개: 0 및 여러 음수 quantum에서 ValueError("quantum must be positive") 동일.

각 정상 반환은 정확한 int이며 result <= value < result + quantum 및 result % quantum == 0을 별도로 확인했다. 반환값과 예외 타입/문구를 포함한 행 전체를 전후 대조했다. 원시 출력은 before.stdout.json / after.stdout.json, 표준 오류는 before.stderr.log / after.stderr.log에 보존했으며 표준 오류는 모두 비어 있다. 과거 로그를 실행 근거로 사용하지 않았다.

## 정적 추론

before/quantizer.py 1-5행과 after/quantizer.py 1-5행의 공개 시그니처, 정확한 내장 int 검사, 양수 검사 및 예외 문구/검사 순서는 동일하다. 따라서 bool과 int 하위 클래스의 연산자 재정의는 계산 경로에 진입하지 않는다.

before 6행은 (value // quantum) * quantum이고, after 6-7행은 divmod(value, quantum)의 나머지 r을 사용해 value-r을 반환한다. 정확한 int이고 quantum>0이면 Python의 정수 나눗셈에서 value=(value//quantum)*quantum+r, 0<=r<quantum이다. 따라서 두 반환식은 같으며 음수 value, 임의 정밀도 큰 정수에도 동일하게 적용된다. 이 부분은 무한 입력의 실행 검증이 아니라 정수 나눗셈 항등식에 기초한 정적 증명이다. 전역 상태나 외부 출력 변경은 없고, 양쪽 함수 모두 지역 계산만 수행한다.

## 계약별 판정

- 공개 API 이름과 인자 / 타입 및 오류 문구: 충족.
- 범위 오류 / 타입 검증 우선순위: 충족.
- 양수 quantum에서 가장 큰 하한 배수 / 임의 정밀도 signed int: 충족. 유한 실행 결과와 정적 증명을 함께 근거로 삼았다.
- 원본 불변: 충족. packet 전체 6개 파일의 실행 전후 SHA-256이 일치한다. packet-before.json과 packet-after.json 참조.

## 한계 및 다음 확인

다른 Python 버전/구현은 미확인이다. 현재 실행 환경은 CPython 3.13.11 한 가지이며, 무한 입력 전체를 실행하지 않았다. 메모리 고갈이나 인터프리터 중단은 검토 범위 밖이다. 성능은 제공 계약에 보장되지 않고 측정하지 않았다. packet에 별도 회귀 테스트와 호출 애플리케이션은 없어 이 하네스와 제공 예제만 실행했다.

현재 계약에서 수정이 필요하다는 근거는 없다. 추가로 지원하는 Python 런타임이 있다면 그 환경에서 같은 하네스를 실행하면 된다. 제품 및 스킬 개선은 수행하지 않았다.
