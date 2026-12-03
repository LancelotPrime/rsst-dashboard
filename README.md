# RSST 持仓与多空敞口研究看板（GitHub Pages 自动部署包）

## 目录结构
- `index.html`：私行静奢 · 亚太红多绿空响应式看板（自动读取 `data/latest.json`）
- `data/latest.json`：最新仓位与指标快照（已预置最新披露基准数据）
- `data/history.jsonl`：历史快照追加日志（用于追踪 1D / 1W / 1M 变动）
- `scripts/update_rsst.py`：每日美股收盘后自动抓取并更新 `data/latest.json`
- `.github/workflows/update_rsst.yml`：GitHub Actions 定时任务工作流

## 部署步骤（约 2 分钟完成）
1. 在 GitHub 新建一个仓库（例如 `rsst-dashboard`）。
2. 解压本压缩包，将所有文件（包括隐藏目录 `.github`）上传并推送到仓库 `main` 分支根目录。
3. 打开仓库 **Settings -> Pages**，将 **Source** 设为 `Deploy from a branch`，分支选择 `main` / `/ (root)` 并保存。
4. 等待约 1 分钟即可获得固定网址：`https://<你的GitHub用户名>.github.io/rsst-dashboard/`，在手机浏览器打开并“添加到主屏幕”即可随时查看。
5. 打开仓库 **Actions** 页面，点击 `Update RSST GitHub Pages Dashboard` -> `Run workflow` 可立即测试一次自动更新。
