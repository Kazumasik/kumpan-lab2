FROM python:3.12-slim
WORKDIR /Kumpan
COPY translator_docker.py translator.py
RUN pip install googletrans==3.1.0a0
CMD ["python", "translator.py"]
