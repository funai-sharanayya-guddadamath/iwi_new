#!/bin/bash

# エラー時に中断
set -e

# --- 基本設定 ---
# プロジェクトルートから見た各ディレクトリのベース

echo "--------------------------------------------------"
echo "ターゲットを選択してください (Dockerfile & Test)"
echo "--------------------------------------------------"
echo "1) userauth01 (Dockerfile: services/userauth01/Dockerfile)"
echo "2) oauth01    (Dockerfile: services/oauth01/Dockerfile)"
echo "3) test01    (Dockerfile: services/test01/Dockerfile)"
echo "--------------------------------------------------"
read -p "選択 (1-3): " CHOICE

case $CHOICE in
    1) 
        TAG="userauth01"
        DOCKERFILE="services/userauth01/Dockerfile"
        TARGET_DIR="services/userauth01/tests"
        ;;
    2) 
        TAG="oauth01"
        DOCKERFILE="services/oauth01/Dockerfile"
        TARGET_DIR="services/oauth01/tests"
        ;;
    3) 
        TAG="test01"
        DOCKERFILE="services/test01/Dockerfile"
        TARGET_DIR="services/test01/tests"
        ;;
    *) echo "無効な選択です。"; exit 1 ;;
esac

IMAGE_NAME="${TAG}:local"

echo ""
echo "使用するDockerfile: $DOCKERFILE"
echo " [1/2] イメージビルド中: $IMAGE_NAME"

# ビルドコンテキストは常にルート(.)に設定し、common等を参照可能にする
sudo docker build -t "$IMAGE_NAME" -f "$DOCKERFILE" .

echo ""
echo " [2/2] Pytestを実行中: $TARGET_DIR"
# 作成した各専用イメージでテストを実行
sudo docker run --rm -e ENV_NAME=test "$IMAGE_NAME" python3 -m pytest -v "$TARGET_DIR"

echo ""
echo "--------------------------------------------------"
echo " 完了: $IMAGE_NAME"
echo "使用Dockerfile: $DOCKERFILE"
echo "検証パス: $TARGET_DIR"
echo "--------------------------------------------------"