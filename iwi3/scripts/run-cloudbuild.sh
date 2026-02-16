#!/bin/bash

# エラー時に中断
set -e

echo "--------------------------------------------------"
echo "  Cloud Build ターゲットを選択してください"
echo "--------------------------------------------------"
echo "1) test01      (services/test01/cloudbuild.yaml)"
echo "2) userauth01  (services/userauth01/cloudbuild.yaml)"
echo "3) oauth01     (services/oauth01/cloudbuild.yaml)"
echo "4) All         (すべてのサービスを順次ビルド)"
echo "--------------------------------------------------"
read -p "選択 (1-4): " CHOICE

# ビルド実行関数
run_build() {
    local service_name=$1
    local yaml_path="services/${service_name}/cloudbuild.yaml"
    
    echo ""
    echo " [${service_name}] のビルドを開始します..."
    echo " 設定ファイル: ${yaml_path}"
    
    # プロジェクトルートから実行
    gcloud builds submit . --config "${yaml_path}"
}

case $CHOICE in
    1)
        run_build "test01"
        ;;
    2)
        run_build "userauth01"
        ;;
    3)
        run_build "oauth01"
        ;;
    4)
        echo " 全サービスのビルドを連続実行します..."
        run_build "test01"
        run_build "userauth01"
        run_build "oauth01"
        ;;
    *)
        echo " 無効な選択です。"
        exit 1
        ;;
esac

echo ""
echo "--------------------------------------------------"
echo " Cloud Build プロセスが完了しました。"
echo "--------------------------------------------------"