######### Build stage #########

FROM python:3.11-slim as builder
WORKDIR /code
RUN apt-get update && apt-get install -y --no-install-recommends build-essential
COPY requirements.txt .
RUN pip wheel --no-cache-dir --no-deps --wheel-dir /wheels -r requirements.txt

######### Runtime stage #########

FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN adduser --disabled-password --gecos '' appuser
WORKDIR /code

# copy pre-built wheels

COPY --from=builder /wheels /wheels
RUN pip install --no-cache /wheels/*
COPY . .
RUN chown -R appuser:appuser /code
USER appuser
EXPOSE 5000

# no --reload in prod

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
