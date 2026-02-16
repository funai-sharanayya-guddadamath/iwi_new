import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
# 自作した logger モジュールをインポート
from common.logger import setup_app_logging, get_structured_logger

# 1. 起動時にロギングを初期化
setup_app_logging()

app = FastAPI()

@app.get("/getdata")
async def get_data(request: Request):
    # 2. リクエスト情報を渡してロガーを取得
    log = get_structured_logger(__name__, request)
    
    log.info("GET /getdata accessed")
    return {
        "status": "success",
        "message": "Hello with Modular Logging!",
        "environment": os.environ.get('ENV_NAME', 'local-default')
    }

@app.post("/postdata")
async def post_data(request: Request):
    log = get_structured_logger(__name__, request)
    
    try:
        data = await request.json()
    except Exception:
        log.warning("Invalid JSON received")
        return JSONResponse(status_code=400, content={"error": "Invalid JSON"})
    
    # 構造化データの追加
    log.info("Data processed", extra={"jsonPayload": data})
    
    return {"status": "received", "your_data": data}

@app.get("/healthz")
async def healthz():
    return "OK"

if __name__ == '__main__':
    import uvicorn
    port = int(os.environ.get('PORT', 8080))
    uvicorn.run(app, host='0.0.0.0', port=port)