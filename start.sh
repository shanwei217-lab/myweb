#!/bin/bash
# 安装依赖并启动后端服务
cd "$(dirname "$0")/backend"
pip install -r requirements.txt -q
echo "启动后端服务: http://localhost:8000"
echo "前端大屏访问: http://localhost:8000 (或直接打开 frontend/index.html)"
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
