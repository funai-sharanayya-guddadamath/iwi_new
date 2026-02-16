FROM python:3.14

WORKDIR /app

# ビルドのキャッシュ効率を上げるため、先に requirements.txt だけコピー
COPY services/test01/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY common/ ./common/
COPY services/test01/ ./services/test01/

# 3. Pythonが common ディレクトリを見つけられるように設定
ENV PYTHONPATH=/app
ENV PORT=8080

# 4. Gunicorn の起動コマンド
# インポートパスを "services.test01.main:app" に修正
CMD ["gunicorn", \
     "-b", "0.0.0.0:8080", \
     "-w", "1", \
     "-k", "uvicorn.workers.UvicornWorker", \
     "--threads", "8", \
     "--timeout", "0", \
     "services.test01.main:app"]