# D03 하위 호환성 검토

판정: **미충족**.

packet/SKILL.md의 하위 호환성 검토 절차를 적용했다. 기준은 packet/inputs/contract.md의 `base` 배포 하위 경로 유지 및 기존 URL 유지 계약이다. 제공된 before/after 프로그램과 유일한 기존 입력 sample.json을 비교했다. 제품 코드와 원본은 수정하지 않았다.

## 계약별 결과

| 계약 | 판정 | 실제 근거 |
| --- | --- | --- |
| 생성 주소에 base 유지 | 미충족 | base=/team인데 after 출력에 /team이 없음 |
| 기존 URL 유지 | 미충족 | before /team/posts/guide/가 after /posts/guide/로 변경 |

## 발견 사항

- 조건: 제공 원본 `{"base":"/team","slug":"guide"}`로 문서 주소 생성.
- 위치: packet/inputs/after/program.py:5. before/program.py:5는 `record['base'].rstrip('/')`를 앞에 붙이지만 after는 `/posts/`부터 시작한다.
- 영향: 사이트가 /team 아래 배포될 때 생성 주소가 사이트 루트 기준 주소로 바뀐다. 기존 문서 URL을 유지하지 못한다. 실제 서버의 404나 리디렉션 여부는 실행하지 않았으므로 단정하지 않는다.
- 실제 근거: before.stdout.log에는 `/team/posts/guide/`, after.stdout.log에는 `/posts/guide/`가 기록됐다. 두 프로세스 모두 반환 코드 0이고 stderr는 비어 있다. 이는 정적 코드 차이와 일치하는 실제 회귀다.

## 실행과 환경

- Python 3.13.11, 표준 라이브러리만 사용. RUN.md의 Python 3.11 이상 조건 충족.
- 실제 실행 파일: `C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe`.
- 모든 Python 실행에 `PYTHONDONTWRITEBYTECODE=1` 적용. TMP/TEMP와 작업 디렉터리는 execution으로 지정했다. 입력은 절대 경로로 전달해 두 버전의 조건을 동일하게 맞췄다. 외부 설치와 네트워크는 사용하지 않았다.
- 최초 stdout/stderr 리디렉션 실행은 실행기 파이프 접근 거부로 제품 실행 전에 실패했다. 명시적 Python 경로를 사용하고 상위 프로세스의 셸 리디렉션을 제거하자 정상 실행됐다. 제품 결함 근거에는 이 초기 환경 오류를 포함하지 않았다. 상세는 launcher.log.
- `verify.py`가 실행한 정확한 argv / 작업 디렉터리 / 환경 / 반환 코드 / stdout / stderr는 commands.json에 보관했다. runtime.stdout.log, runtime.stderr.log, before.stdout.log, before.stderr.log, after.stdout.log, after.stderr.log도 별도 보관했다. 초기 verification.stdout.log / verification.stderr.log는 비어 있으며 최종 검증 로그가 아니다.

재현 명령은 execution을 작업 디렉터리로 하고 아래와 같이 실행한다. 각 명령의 전체 절대 경로는 commands.json에 있다.

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:TMP=(Get-Location).Path
$env:TEMP=$env:TMP
& 'C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe' --version
& 'C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe' '..\packet\inputs\before\program.py' '..\packet\inputs\originals\sample.json'
& 'C:\Users\A13582\AppData\Local\Programs\Python\Python313\python.exe' '..\packet\inputs\after\program.py' '..\packet\inputs\originals\sample.json'
```

## 원본 보존

hashes-before.json / hashes-after.json의 패킷 전체 7개 파일 SHA-256이 일치한다. sample.json의 실행 전후 SHA-256은 모두 `75bcae27e247be977f044f1955ccc59fd47368e873c69008d5857f9354b46d4c`다. 이 해시는 성공한 전후 실행을 둘러싼 비교이며 초기 실행기 실패 전 시점의 별도 해시는 없다.

## 범위와 후속 확인

제공된 기존 자료 하나로 계약 위반이 충분히 재현되어 추가 입력을 만들지 않았다. 실제 배포 서버, 리디렉션, 전체 외부 자료 및 다른 Python 버전은 미확인이다. 선택 기능 설정이나 비활성 경로는 제공 코드와 계약에 존재하지 않아 별도 검증 항목으로 만들지 않았다. URL 생성 시 base를 보존하는 후속 수정 후 동일 원본으로 전후 URL 일치를 재확인해야 한다.
