# Docker 使用说明

## 快速开始

### 1. 准备配置

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env，填入 API Key
# OPENAI_API_KEY=sk-xxx
# OPENAI_BASE_URL=https://xxx
# MODEL_NAME=deepseek/deepseek-chat-v3-0324
```

### 2. 构建并启动

```bash
# 虚拟盘自动交易（循环模式，交易时段每10分钟执行）
docker compose up -d

# 查看日志
docker compose logs -f
```

### 3. 运行 CrewAI 多智能体分析（可选）

```bash
# 单次分析
docker compose run --rm stock-analyst

# 查看 AI 分析报告
cat result_latest.md
```

## 常用命令

```bash
# 停止
docker compose down

# 重启
docker compose restart

# 查看实时日志
docker compose logs -f stock-crewai

# 进入容器调试
docker compose exec stock-crewai bash

# 重建镜像（代码更新后）
docker compose build --no-cache
docker compose up -d
```

## 数据持久化

| 容器路径 | 宿主机路径 | 说明 |
|---------|-----------|------|
| `/app/portfolio.json` | `./data/portfolio.json` | 持仓数据（compose 已设 `DVPACK_PORTFOLIO_FILE`，容器删除不丢） |
| `/app/history/` | `./history/` | 运行日志（compose 已设 `DVPACK_HISTORY_DIR`） |
| `/app/data/` | `./data/` | 其他数据 |
| `/app/recommendations/` | `./data/recommendations/` | 每日推荐与追踪记录（compose 已设 `DVPACK_RECOMMENDATIONS_DIR`） |

## 定时任务

### 方案 A: Docker 内部循环（推荐）

容器以 `--loop` 模式运行，自动在交易时段执行。

### 方案 B: 宿主机 Cron

```bash
# 编辑 crontab
crontab -e

# 交易日 09:35 自动运行 CrewAI 分析
35 9 * * 1-5 cd /path/to/stock-crewai && docker compose run --rm stock-analyst
```

## 注意事项

1. **API Key** 必须在 `.env` 中配置，否则 LLM 分析无法运行
2. **时区** 默认为 `Asia/Shanghai`，确保交易时段判断正确
3. **数据持久化** 挂载了 `data/` 与 `history/`，删除容器不丢数据；`portfolio.json` 落在 `./data/` 下，由应用自己创建
4. **内存** 建议 Docker 分配至少 1GB 内存给容器

5. **数据落盘位置** 由 `DVPACK_PORTFOLIO_FILE` / `DVPACK_HISTORY_DIR` / `DVPACK_RECOMMENDATIONS_DIR` 决定；`docker compose` 已替你设好。绕过 compose 直接 `docker run` 时要自己带上，否则持仓与记录写在容器的 `/app` 内层，删容器即丢。
