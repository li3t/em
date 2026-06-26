FROM python:3.12-slim

EXPOSE 8080

RUN groupadd -r user && useradd -r -g user user

WORKDIR /opt/backend
COPY --chown=user:user ./app.py /opt/backend/app.py

USER user

ENTRYPOINT ["python", "app.py"]
