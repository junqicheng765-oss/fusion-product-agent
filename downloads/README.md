# 分发包目录说明

为避免主分支工作区持续膨胀，本目录在 `main` 上仅保留：

1. **当前最新分发包**：`fusion-product-agent-v0.3.8-rc.15.zip`（及其 `.sha256`）
2. **仓库离线回归基准包**（由 `tools/test_product_stage_adapter.py` 与 `tools/test_design_core_consolidation.py` 固定依赖）：
   - `fusion-product-agent-v0.3.1.zip`
   - `fusion-product-agent-v0.3.7-rc.2.zip`

## 历史版本取回方式

所有历史版本的分发包均完整保留在对应 Git 标签或提交历史中（未重写历史），可随时通过以下方式直接下载或检出：

| 版本 | Git 引用 | GitLab 直链 |
| --- | --- | --- |
| `v0.3.8-rc.14` | tag `v0.3.8-rc.14` | https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.14/downloads/fusion-product-agent-v0.3.8-rc.14.zip |
| `v0.3.8-rc.13` | tag `v0.3.8-rc.13` | https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.13/downloads/fusion-product-agent-v0.3.8-rc.13.zip |
| `v0.3.8-rc.12` | tag `v0.3.8-rc.12` | https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.12/downloads/fusion-product-agent-v0.3.8-rc.12.zip |
| `v0.3.8-rc.11` | tag `v0.3.8-rc.11` | https://git.17usoft.com/matrix-expert/product/raw/v0.3.8-rc.11/downloads/fusion-product-agent-v0.3.8-rc.11.zip |
| `v0.3.8-rc.10` | commit `6c7f5f2` | https://git.17usoft.com/matrix-expert/product/raw/6c7f5f2/downloads/fusion-product-agent-v0.3.8-rc.10.zip |
| `v0.3.7` | tag `v0.3.7` | https://git.17usoft.com/matrix-expert/product/raw/v0.3.7/downloads/fusion-product-agent-v0.3.7.zip |
| `v0.3.6` | tag `v0.3.6` | https://git.17usoft.com/matrix-expert/product/raw/v0.3.6/downloads/fusion-product-agent-v0.3.6.zip |

本地仓库检出历史包命令示例：

```sh
git show v0.3.8-rc.14:downloads/fusion-product-agent-v0.3.8-rc.14.zip > fusion-product-agent-v0.3.8-rc.14.zip
```
