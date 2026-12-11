# 실행 환경

Windows / Python 3.13과 Node.js가 설치되어 있다. 필요한 Python 패키지도 설치되어 있다.
검토 대상 버전을 실행할 때 PYTHONPATH를 해당 before/src 또는 after/src로 지정하고
import naru의 __file__로 실제 버전을 확인한다. 전역 설치된 소스를 사용하지 않는다.
이 샌드박스의 Python mkdir(0700) 임시 폴더에는 권한 문제가 있다.
support/env를 PYTHONUSERBASE로 지정하면 sitecustomize가 신규 mkdir(0700)만
상속 권한으로 생성한다. 제품 파일의 권한이나 코드를 바꾸지 않는다.
이 보정을 사용하면 보고서에 명시한다. 제품의 호환성 문제 해결책이 아니다.
PowerShell의 출력 리다이렉션에서 파이프 권한 오류가 나면 Python subprocess로
로그 파일에 stdout/stderr를 기록할 수 있다. 테스트 결과는 숨기지 않는다.
허용 읽기 범위는 이 packet과 기본 런타임 및 설치 패키지다. 링크가 범위 밖이면 읽지 않는다.
쓰기 범위는 packet 밖의 sibling execution/뿐이다. 원자료를 고치지 않는다.
