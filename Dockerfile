FROM python:3.12-slim

RUN mkdir /Kumpan

WORKDIR /Kumpan

COPY translator_docker.py /Kumpan/translator.py

RUN pip install --no-cache-dir googletrans==3.1.0a0

CMD ["python", "translator.py"]
