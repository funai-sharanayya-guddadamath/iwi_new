import os
import logging
import google.cloud.logging

# プロジェクトIDは環境変数から取得（Cloud Runでは自動設定されますが、ローカル用にデフォルトを空に）
PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT")

def setup_app_logging():
    env = os.environ.get("ENV_NAME", "local")
    
    if env in ["local", "test"]:
        # --- ローカル環境: 標準出力 (print文形式) ---
        logging.basicConfig(
            level=logging.INFO,
            format="%(levelname)s: [%(name)s] %(message)s"
        )
        logging.info(f"Logging initialized in {env} mode (Standard Output)")
    else:
        # --- 本番環境: Cloud Logging ---
        try:
            client = google.cloud.logging.Client(project=PROJECT_ID)
            client.setup_logging()
            logging.info("Cloud Logging initialized.")
        except Exception as e:
            # 万が一の認証エラー等に備えて標準出力へフォールバック
            logging.basicConfig(level=logging.INFO)
            logging.error(f"Failed to setup Cloud Logging: {e}")

def get_structured_logger(name: str, request=None):
    base_logger = logging.getLogger(name)
    trace_context = {}

    # リクエストがある場合、Cloud Trace ID を抽出
    if request:
        trace_header = request.headers.get("X-Cloud-Trace-Context")
        if trace_header and PROJECT_ID:
            trace_id = trace_header.split("/")[0]
            # Google Cloud Logging が認識する特別なフィールド名
            trace_context["logging.googleapis.com/trace"] = f"projects/{PROJECT_ID}/traces/{trace_id}"

    # LoggerAdapter を使うことで、extra 引数を毎回渡さなくてもログに context が含まれる
    return logging.LoggerAdapter(base_logger, trace_context)