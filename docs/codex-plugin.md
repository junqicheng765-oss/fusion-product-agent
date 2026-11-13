# Codex 插件 v0.3.6-rc.15

本仓库提供融合产品锤的公司内网安装来源。插件包位于 `package/`，市场入口 `.agents/plugins/marketplace.json` 指向该目录。标识仍为 `fusion-product-agent@fusion-product-agent`，版本与 GitHub 已正式发布的 rc.15 一致。

## 安装与更新

需要公司 GitLab 仓库读取权限及可用的 SSH 配置。

```sh
codex plugin marketplace add git@git.17usoft.com:matrix-expert/product.git --ref main
codex plugin add fusion-product-agent@fusion-product-agent
```

已安装且市场来源就是本仓库时：

```sh
codex plugin marketplace upgrade fusion-product-agent
codex plugin add fusion-product-agent@fusion-product-agent
```

若已有同名市场指向 GitHub 或本地候选目录，先确认需要切换，再移除旧市场来源并重新添加：

```sh
codex plugin marketplace remove fusion-product-agent
codex plugin marketplace add git@git.17usoft.com:matrix-expert/product.git --ref main
codex plugin add fusion-product-agent@fusion-product-agent
```

同名市场只能使用一个来源，`marketplace upgrade` 不会将来源自动改为本仓库。本次仓库初始化未执行维护者本机插件安装或切换。

更新后新建聊天；运行中的旧会话不保证加载新版本，菜单未刷新时重新打开 Codex。

## 能力与验证边界

本版包含产品主入口、三项设计 Skill 及一项 Figma 执行 Skill。插件声明 IconScout MCP，仍需实际账号及授权；安装不代表 Figma、浏览器、Computer Use、生图或付费素材权限已具备。宿主发现、实际调用和设计效果分别验证。

不使用插件时，可按[项目级安装](../package/README.md)选择 Skill 或 Subagent 方式；已装插件无需重复建立同名入口。

来源与完整性校验见[首次初始化记录](gitlab-initial-import.md)。完整 Figma、多轮生成稳定性及整包正式评估仍未完成。
