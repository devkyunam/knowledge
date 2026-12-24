# Note.

공부한 내용을 주제별로 모아 둔다. 웹에서 보기: https://devkyunam.github.io/knowledge/

| 폴더 | 내용 |
|---|---|
| [chemistry](chemistry/) | 칩을 이해하는 데 필요한 화학과 전기 |
| [semiconductor](semiconductor/) | 칩을 만드는 과정, 트랜지스터, 수율, 공장 |
| [llm](llm/) | LLM이 글을 읽고 쓰는 원리 |

## 글을 추가할 때

1. 주제 폴더에 글을 넣고, 그 폴더의 `index.html` 목록에 읽을 순서대로 한 줄을 더한다.
2. `python3 make-graph.py`를 실행한다. 글 수와 글 속 링크를 읽어 첫 화면의 그래프와 글 번호를 새로 맞춘다.

첫 화면은 `graph-template.html`로 만든다. `index.html`을 직접 고치면 다음 실행 때 덮어써진다.
