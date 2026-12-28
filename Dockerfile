FROM python:3.15-slim

WORKDIR /app

COPY python_wordstop/requirements.txt .
RUN pip install -r requirements.txt

COPY python_wordstop/ .

RUN chown -R 65532:65532 /app
USER 65532:65532

EXPOSE 5000

CMD ["python", "wordstop.py"]
