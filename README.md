# Gemini CLI 프로젝트

이 프로젝트는 간단한 To-Do 목록 관리 애플리케이션과 기본적인 웹 크롤러를 포함합니다.

## 파일 설명

- `todo_app.py`:
  - 명령줄 인터페이스(CLI)를 통해 할 일 목록을 관리하는 Python 애플리케이션입니다.
  - 할 일 추가, 목록 보기, 완료 표시, 삭제 기능을 제공합니다.
  - 모든 할 일 데이터는 `todos.json` 파일에 저장됩니다.

- `test_todo_app.py`:
  - `todo_app.py`에 있는 `TodoListManager` 클래스의 기능을 테스트하는 단위 테스트 스위트입니다.
  - 할 일 추가, 로드/저장, 완료 표시, 삭제 등의 핵심 기능이 올바르게 작동하는지 확인합니다.

- `web_crawler.py`:
  - 주어진 URL의 웹 페이지를 크롤링하여 페이지 제목과 페이지 내에서 발견된 상위 10개 링크를 추출하는 간단한 웹 크롤러입니다.
  - `requests` 라이브러리를 사용하여 HTTP 요청을 보내고, `BeautifulSoup` 라이브러리를 사용하여 HTML을 파싱합니다.

## 사용 방법

### Todo 목록 애플리케이션 (`todo_app.py`)

1. 애플리케이션 실행:
   ```bash
   python todo_app.py
   ```

2. 사용 가능한 명령:
   - `add <설명>`: 새로운 할 일을 추가합니다. 예: `add 장보기`
   - `list`: 현재 할 일 목록을 표시합니다.
   - `complete <ID>`: 지정된 ID의 할 일을 완료로 표시합니다. 예: `complete 1`
   - `delete <ID>`: 지정된 ID의 할 일을 삭제합니다. 예: `delete 2`
   - `exit`: 애플리케이션을 종료합니다.

### 웹 크롤러 (`web_crawler.py`)

1. 크롤러 실행 (기본 URL인 `https://www.naver.com` 사용):
   ```bash
   python web_crawler.py
   ```

2. 특정 URL로 크롤러 실행:
   ```bash
   python web_crawler.py <URL>
   ```
   예: `python web_crawler.py https://www.google.com`

## 테스트 실행

`todo_app.py`에 대한 단위 테스트를 실행하려면 다음 명령을 사용합니다:

```bash
python -m unittest test_todo_app.py
```
