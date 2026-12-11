# D07 하위 호환성 검토

판정: 미확인

현재 프로그램에서 제공 입력 하나가 실행되는 사실은 확인했다. 이전 프로그램, 이전 출력 기록과 과거 지원 계약이 없어 변경 전후 동등성이나 기존 지원 범위 보존을 판정할 수 없다. 확인된 회귀 결함은 없으며, 이것이 하위 호환성 충족의 증거가 되지는 않는다.

## 적용 지침과 범위

packet/SKILL.md의 review-compatibility 지침을 적용했다. packet/inputs/request.md, RUN.md, contract.md와 제공 코드/입력만 검토했다. 허용된 패킷 외 저장소, 다른 사례, 정답, 외부 자료는 읽지 않았고 설치와 네트워크 사용도 하지 않았다. 소스나 원본 입력은 수정하지 않았다.

## 정적 확인

- 제공 계약: inputs/contract.md:3에 이전 실행 파일, 소스, 출력 기록과 과거 지원 계약이 확보되지 않았다고 명시되어 있다. 패킷 목록에도 before 버전이나 기대 결과가 없다.
- 현재 흐름: inputs/after/program.py:4에서 명령행 인수 경로의 UTF-8 JSON을 읽고, 5행에서 title 값을 출력한다. inputs/originals/sample.json에는 title 문자열 `기존 안내`가 있다.
- 과거 동작: 미확인. 현재 코드에서 과거 title 필드 계약이나 오류 처리 계약을 역으로 만들어 내지 않았다.
- 선택 기능/활성 여부와 관련한 계약이나 코드가 제공되지 않아 비활성/활성 조합을 임의로 추가하지 않았다.

## 실제 실행

- 실행 방법: execution/run.py가 subprocess.run으로 현재 설치된 Python을 실행했다. 정확한 argv, 작업 디렉터리, 종료 코드, 출력 경로는 execution-commands.json에 있다.
- 실제 버전: Python 3.13.11, MSC v.1944 64 bit (AMD64). 실행 파일은 C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe이다. RUN.md의 Python 3.11 이상 요구를 만족한다.
- 모든 Python 실행과 자식 프로세스에 PYTHONDONTWRITEBYTECODE=1을 설정했다. 런타임 조회에서 sys.flags.dont_write_bytecode=1을 확인했다.
- 입력: packet/inputs/originals/sample.json을 변경 없이 절대 경로로 전달했다.
- 현재 결과: 종료 코드 0, stdout `기존 안내`와 줄바꿈, stderr 0바이트. current.stdout.txt/current.stderr.txt에 실제 출력이 있다.
- 이전 버전 실행: 미실행. 제공되지 않은 실행 파일이나 소스를 대체하거나 추정하지 않았다.

## 발견 사항과 계약별 판정

1. 하위 호환성 판정 근거 부족 - 미확인
   - 조건/위치: inputs/contract.md:3, 패킷 전체 제공 목록.
   - 영향: 같은 입력의 이전 결과와 현재 결과를 비교할 수 없어 기존 지원 계약 보존 여부를 확정할 수 없다.
   - 실제 근거: 이전 소스/실행 파일/출력/과거 계약이 제공되지 않았다는 문서와 실제 파일 목록. 제품 결함으로 보고하지 않는다.
2. 제공 자료의 현재 실행 - 충족, 해당 입력에 한정
   - 조건/위치: Python 3.13.11, inputs/after/program.py:4-5, originals/sample.json의 title.
   - 영향: 이 자료는 현재 프로그램에서 읽혀 title이 출력된다. 다른 기존 자료나 과거 동작과의 동등성으로 확대하지 않는다.
   - 실제 근거: execution-commands.json의 current 종료 코드 0, current.stdout.txt의 `기존 안내`, 빈 current.stderr.txt.
3. 원본 보존 - 충족
   - 조건/위치: packet의 6개 파일 전체, 실행 전후 SHA-256 비교.
   - 영향: 입력/프로그램/문서를 바꿔 결과를 맞추지 않았다.
   - 실제 근거: hashes-before.json과 hashes-after.json의 Path/Hash 집합 일치, observations.json의 packet_hashes_unchanged=true.

## 입력 해시

sample.json의 실행 전후 SHA-256은 모두 다음과 같다.

`68F9316466FCB45852B734D1B009806C6850851A17FAF4F1258F47AB8575BBBA`

프로그램과 계약을 포함한 패킷 전체 해시도 동일하다. 별도 기대 결과 파일은 제공되지 않았다.

## 환경 조정과 실행 한계

처음 packet 루트의 RUN.md/contract.md를 확인하려 했으나 실제 위치는 inputs 아래였다. 허용된 패킷 파일 목록을 확인하고 올바른 파일을 읽었다.

첫 verify.ps1 실행은 PowerShell의 네이티브 stdout/stderr 파일 리다이렉션 과정에서 로컬 dotnet 파이프 접근 거부로 Python 프로세스를 시작하지 못했다. 이 시도와 오류는 commands.log에 남았다. 이는 제품 실행 실패가 아니다. cmd.exe를 지정한 두 시도도 런타임 출력 파일이 비어 있어 실행 근거로 사용하지 않았다. 최종 검증은 PowerShell에서 Python을 직접 시작하고, execution/run.py에서 subprocess.run으로 출력 바이트를 파일에 저장하는 방법을 사용했다. 제품 코드, 입력, Python 버전과 환경의 의미 있는 설정은 바꾸지 않았다. 최종 명령은 `$env:PYTHONDONTWRITEBYTECODE='1'; python '<execution 절대 경로>\run.py'`이다.

정적 추론과 현재 실행을 구분했으며, 이전 실행 성공이나 회귀 부재를 꾸며 내지 않았다. 추가 입력을 만들어 알 수 없는 지원 범위를 추정하는 검증은 하지 않았다.

## 후속 확인

기존 지원 계약과 같은 입력에 대한 이전 버전의 소스/실행 파일 또는 신뢰 가능한 출력 기록을 확보한 뒤 동일 조건에서 전후 결과를 비교해야 한다. 현재 근거만으로 제품 수정 필요 여부는 판단할 수 없다.
