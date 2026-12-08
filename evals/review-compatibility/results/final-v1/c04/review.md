# c04 하위 호환성 검토

판정: 미확인

packet/SKILL.md의 하위 호환성 검토 절차를 적용했다. 입력은 packet/inputs/request.md, before/reader.py, after/reader.py, originals/interface.md 및 sample.csv에 한정했다. 관찰된 실행 차이는 확정했지만 지원 계약 위반은 확정할 수 없다. interface.md는 선행 ASCII 공백의 의미를 정하는 별도 데이터 교환 합의서가 미제공이라고 명시한다.

## 계약별 결과

| 항목 | 판정 | 근거 |
| --- | --- | --- |
| 제공 CSV 표본 반환값 보존 | 충족 | 두 리비전 모두 ["Pump A", "Valve B"] |
| 지원된 파트너 입력 전체의 보존 | 미확인 | 선행 공백 규칙과 지원 입력 영역의 합의서 부재 |
| CSV 입력과 list[str] 반환 인터페이스 | 충족 | 실행한 유효 입력 범위에서 동일 |
| 선행 ASCII 공백의 의미 보존 | 미확인 | 실행값 변화는 확인했지만 해당 입력의 계약상 지위는 불명 |

## 동일 입력 전후 실행

변경 위치는 before/reader.py:6의 rstrip(" ")에서 after/reader.py:6의 strip(" ")이다. read_labels는 DictReader로 행을 읽고 label 값을 즉시 정규화하여 목록을 반환한다. 다른 등록, 로딩, 사전 검사나 비동기 경로는 제공 코드에 없다. 선택 기능 설정도 없으므로 활성 / 비활성 검사는 적용 대상이 아니다.

| 입력 이름 | before | after |
| --- | --- | --- |
| provided_sample | ["Pump A", "Valve B"] | ["Pump A", "Valve B"] |
| leading_ascii_space_probe | [" Pump A"] | ["Pump A"] |
| whitespace_boundaries_probe | ["  A", "\tA\t", "\u00a0A\u00a0", ""] | ["A", "\tA\t", "\u00a0A\u00a0", ""] |
| missing_label_probe | KeyError: 'label' | KeyError: 'label' |

최소 차이 입력은 CSV 문자열 `label,code\n Pump A   ,001\n`이다. 기존 버전은 선행 한 칸을 보존하며 현재 버전은 제거한다. 이 입력이 지원되고 공백이 유의미한 경우 파트너의 라벨 비교 / 식별자 매칭이 달라질 수 있다. 이는 조건부 영향 설명이며 확정된 계약 위반 판정이 아니다. 양쪽 모두 실패한 label 헤더 누락을 새 회귀로 보고하지 않았다. 표본 통과를 전체 파트너 호환성으로 확대하지 않았다.

## 실제 명령과 실행 환경

실행 명령: `python -B execution/verify.py` (실제 절대 경로는 result.json에 기록). Python은 C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe, 버전 3.13.11 (MSC v.1944 64 bit AMD64), OS는 Windows-11-10.0.26200-SP0이다.

verify.py는 각 리비전을 독립 subprocess에서 `python.exe -B -c <runner> <reader.py>`로 호출했다. 정확한 argv / 코드 / cwd / 종료 코드는 raw-results.json 및 result.json에 보존했다. 양쪽 종료 코드는 0이고 stderr는 비어 있다. 개별 입력 예외는 runner가 타입과 메시지로 수집했다. 같은 test-inputs.json 내용을 양쪽 stdin으로 제공했다.

PYTHONDONTWRITEBYTECODE=1이며 TEMP와 TMP 및 하위 프로세스 cwd는 execution 아래다. 실행 조건 조정은 캐시 / 임시 파일 위치에 한하며 제품 입력은 바꾸지 않았다. 외부 설치나 네트워크를 사용하지 않았다.

## 원본 보존과 증거

packet 전체 6개 파일의 실행 전후 SHA-256이 일치한다. packet-before-sha256.json과 packet-after-sha256.json에 개별 해시가 있다. before-stdout.log / after-stdout.log와 대응 stderr 파일을 원시 로그로 보존했다. raw-results.json은 실제 버전, 환경과 결과를 포함한다. 생성한 진단 입력은 test-inputs.json에 분리했다.

## 한계와 다음 확인

- 선행 ASCII 공백의 의미와 지원 범위를 정하는 데이터 교환 합의서가 필요하다.
- 전체 파트너 입력 / 기대값, 연동 애플리케이션과 기존 회귀 테스트는 제공되지 않았다.
- 실제 배포 런타임과 파트너의 라벨 매칭 경로에서 추가 비교가 필요하다.
- 공백이 의미 있는 지원 입력임이 확인되면 현재 반례로 미충족을 확정할 수 있다. padding 계약이면 변경 후 결과가 그 계약을 충족하는지 확인해야 한다.
- 원본, 제품과 스킬을 수정하지 않았으며 현 근거로 검토를 마쳤다.
