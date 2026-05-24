# Vue Blog

## Запуск

```bash
cd blog-front
npm install
npm run build

cd ../blog-back
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Откройте http://127.0.0.1:8088

## Разработка фронтенда

```bash
# терминал 1 — бэкенд
cd blog-back && python main.py

# терминал 2 — dev-сервер Vue (прокси /api → :8088)
cd blog-front && npm run serve
```

http://localhost:8080
