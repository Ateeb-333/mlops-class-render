FROM python:3.12.16-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    MODEL_PATH=/service/artifacts/model.joblib \
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1

WORKDIR /service
COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt \
    && groupadd --gid 1000 triage \
    && useradd --uid 1000 --gid 1000 --create-home triage

COPY app/main.py ./app/main.py
COPY artifacts/model.joblib artifacts/model_card.json ./artifacts/
COPY sample.json ./

USER 1000:1000
EXPOSE 7860
CMD ["sh", "-c", "exec python -m uvicorn app.main:app --host 0.0.0.0 --port \"${PORT:-7860}\""]
