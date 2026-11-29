#!/bin/bash
# stock-crewai startup script: 把传入的 python 参数执行掉
set -e

# docker-compose command 示例: ["python", "main.py", "--dashboard"]
# 或: ["python", "run_virtual_v4.py", "--loop"]
# 去掉开头的 "python"，将剩余参数作为完整命令执行
ARGS=()
SKIP_NEXT=0
for arg in "$@"; do
    if [ "$arg" = "python" ]; then
        continue
    fi
    ARGS+=("$arg")
done

SCRIPT="${ARGS[0]:-/app/run_virtual_v4.py}"
REST_ARGS=("${ARGS[@]:1}")

echo "[START] 启动: python $SCRIPT ${REST_ARGS[*]}..."
exec python "$SCRIPT" "${REST_ARGS[@]}"
