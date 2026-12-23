# Агент поддержки магазина онлайн-курсов

Проект сдвоен с курсом «Жизненный цикл ML и LLM моделей», поэтому помимо требуемых фич также реализованы Apache Airflow, MLflow Registry, quality gate и другие компоненты жизненного цикла модели.

Агент использует `qwen3.6-27b` через предоставленный преподавателем endpoint.

Реализованы Feedback loop, RAG, безопасность, Human-in-the-loop, лимиты, анализ ошибок, трейсы, Skill и пользовательский интерфейс.

## Запуск в Linux

Необходим Python 3.11-3.12. Из корня репозитория:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Параметры LLM endpoint указываются в `.env`.

Запуск чата:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

- Чат: http://127.0.0.1:8000/
- Swagger: http://127.0.0.1:8000/docs

## Автоматические проверки

```bash
python -m pytest -q
```

Основной eval:

```bash
python -m eval.evaluate --model llm --output artifacts/runs/llm/evaluation.json
```

Проверка дополнительных фич:

```bash
python -m eval.evaluate --model llm --cases eval/feature_cases.jsonl --output artifacts/features/evaluation.json
```

Проверка без RAG:

```bash
python -m eval.evaluate --model llm --no-rag --cases eval/feature_cases.jsonl --output artifacts/rag-ablation/evaluation.json
```

## Результаты

| Версия | Eval | Gate 0,80 |
|---|---:|---|
| Keyword baseline | 57/75 | Failed |
| Multinomial Naive Bayes | 75/75 | Passed |
| Qwen qwen3.6-27b | 75/75 | Passed |

## Документация

- [Отчёт по проекту](REPORT.md)
- [Репозиторий по жизненному циклу ML и LLM моделей](https://github.com/Siuuuuuu0/course-shop-agent-mlops)
