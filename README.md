# OrderLab — Python CI/CD 실습

가격 계산 → 할인/배송 규칙 → CSV 집계 → FastAPI → 정적 보고서 배포까지
한 프로젝트를 5단계로 확장하며 Ruff · pytest · GitHub Actions 로 검증합니다.

## 로컬 실행
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt

ruff check .
ruff format --check .
python -m pytest -q
python -m pytest --cov=orderlab --cov-report=term-missing
python generate_report.py          # site/index.html 생성
```

## CI/CD
- `lint` : ruff check / ruff format --check
- `test` : ubuntu + windows matrix, pytest + coverage.xml artifact
- `deploy` : main push 이고 lint/test 가 모두 성공했을 때만 GitHub Pages 배포
  (Settings → Pages → Build and deployment → Source: **GitHub Actions**)
