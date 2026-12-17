FROM python:3.13-alpine

LABEL version="1.0"
LABEL description="Python 3.13.18 Alpine 3.25"

WORKDIR /app

# PostgreSQL-Client und Build-Abhängigkeiten
RUN apk update && \
    apk add --no-cache --upgrade bash && \
    apk add --no-cache postgresql-client && \
    apk add --no-cache --virtual .build-deps

# Python-Abhängigkeiten installieren
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt && \
    apk del .build-deps

# Projektdateien kopieren
COPY . .

# Entrypoint ausführbar machen
RUN chmod +x backend.entrypoint.sh

EXPOSE 8000

ENTRYPOINT [ "./backend.entrypoint.sh" ]
