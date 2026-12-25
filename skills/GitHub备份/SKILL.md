---
name: GitHub备份
description: 把本机 WorkBuddy 自建 skill 与选定记忆整理、同步、备份到 GitHub 仓库（公开 skill 仓库 / 私有记忆仓库）。当用户说「把 skill 整理到 GitHub」「同步记忆到 GitHub」「备份记忆和 skill」「更新 GitHub 备份」「再同步一次」时应使用本 skill。内含自建 skill 判定、隐私扫描、浏览器建仓（连接器无权新建仓库）、git 推送、哈希校验与增量同步流程。
agent_created: true
---

# GitHub 备份

## Overview

把两类本机资产备份到 GitHub：

1. **自建 Skill** → 公开仓库 `saliysta/my-workbuddy-skills`（`https://github.com/saliysta/my-workbuddy-skills`）
2. **选定记忆** → 私有仓库 `saliysta/workbuddy-memory`（`https://github.com/saliysta/workbuddy-memory`）

核心纪律：**推送前先确认范围与可见性；公开仓库必须先脱敏并扫隐私；私有仓库可原样保存；推送后必须校验远端内容与源文件一致。**

## 环境与关键事实

| 项 | 值 |
|---|---|
| GitHub 账号 | `saliysta`（`https://github.com/saliysta`） |
| 本机 skills 目录 | `C:/Users/saliyasta/.workbuddy/skills/` |
| 工作区根目录 | `D:/常用文件夹/WorkBuddy/` |
| 用户级记忆 | `C:/Users/saliyasta/.workbuddy/user-45208a3d-4918-4fd7-8a90-9f722d6e895e-personal/MEMORY.md`（另有 SOUL/IDENTITY/USER/BOOTSTRAP 模板） |
| 公开 skill 仓库 | `https://github.com/saliysta/my-workbuddy-skills`，本地暂存 `output/my-workbuddy-skills/` |
| 私有记忆仓库 | `https://github.com/saliysta/workbuddy-memory`，本地暂存 `output/workbuddy-memory/`（含 `sync.py`） |
| 连接器限制 | GitHub MCP 连接器无权新建仓库（`POST /user/repos` 403 `Resource not accessible by integration`），但可读写已有仓库内容 |
| 推送方式 | 本机 git 配有 credential manager，可直接 `git push` 到 `https://github.com/...` |
| 浏览器登录态 | Edge 浏览器已登录 GitHub（WorkBuddy 内置浏览器与未登录态的 tab 不可用） |

详细路径映射、判定规则与隐私清单见 `references/repos-and-env.md`。

## 一、备份自建 Skill

### 1. 判定哪些是自建 skill

遍历 `C:/Users/saliyasta/.workbuddy/skills/` 下每个含 `SKILL.md` 的目录：

- **自建**：`SKILL.md` frontmatter 含 `agent_created: true` **且**目录内无 `_skillhub_meta.json`
- **市场安装**：有 `_skillhub_meta.json`（即使带 `agent_created: true`，如 `docx-redline`、`global-biblio-base`、`skill-creator`、`image-gen` 等）

向用户列出候选并确认范围、仓库名、可见性（公开 / 私有）。**提问后输出结果时复述提问内容、用户回答及未被选择的选项**（用户明确偏好）。

### 2. 隐私扫描

```bash
grep -rniE '(api[_-]?key|secret|token|password|sk-[A-Za-z0-9]{10,}|3123001913|高益鸣|saliyasta|C:\\Users\\|D:\\常用)' <待上传目录>
```

- 公开仓库：发现姓名、学号、本机绝对路径、凭据等，必须先脱敏或征得用户同意
- 私有仓库：可原样保存，仍要提醒用户「若以后改公开需先脱敏」

### 3. 组装仓库内容

在暂存目录（如 `output/my-workbuddy-skills/`）按 `skills/<skill名>/` 复制被选中的 skill 全部文件，并写好 `README.md`（用途、安装命令、目录结构、许可证说明）。

### 4. 建仓与推送

- 新仓库：走浏览器建仓（`https://github.com/new`，Edge 登录态，**勾选 Add README** 以产生 main 分支），步骤与 DOM 坑见 `references/browser-create-repo.md`
- 推送：`git init -b main` → `git config user.name/email` → `git remote add origin` → `git fetch origin main` → `git reset --mixed FETCH_HEAD` → `git add -A` → `git commit` → `git push -u origin main`
- 详细命令与校验见 `references/git-push-playbook.md`

## 二、备份记忆

### 1. 清点可同步的记忆

- 项目工作日志：`D:/常用文件夹/WorkBuddy/*/.workbuddy/memory/*.md`（包括二级项目目录）
- 用户级：`...-personal/MEMORY.md` 与 SOUL/IDENTITY/USER/BOOTSTRAP 模板
- **云端长期记忆无批量导出接口**，只能按问题检索，不能整库同步

先列出清单（路径、大小、主题）给用户确认范围；同时确认公开/私有与是否脱敏。

### 2. 同步与增量更新

私有仓库 `workbuddy-memory` 的本地暂存目录自带 `sync.py`，按 `SOURCES`（目录→`.md` 批量）与 `FILES`（单文件映射）复制，只覆盖不删除、不动本机原文件：

```bash
cd output/workbuddy-memory
python sync.py          # 覆盖同步全部已配置记忆
git add -A && git commit -m "Sync memory" && git push
```

用户只要求同步其中一项（如「再同步一次 user/MEMORY.md」）时，仅 `git add <对应路径>` 提交该文件，仍可先跑 `sync.py` 确认其余文件无变化。

要修改同步范围，编辑 `sync.py` 中的 `SOURCES` / `FILES` 与 `README.md` 一并提交。

### 3. 校验

- 逐文件 SHA-256 比对暂存副本与本机源文件
- `git show origin/main:<path> | sha256sum` 与源文件比对（注意 git 会把 CRLF 归一化为 LF，文本一致即可）
- `git status -sb` 应为干净、`git ls-tree -r --name-only origin/main` 与预期一致

## 三、常见坑

1. **连接器 403 建仓失败**：不是授权过期，是集成 token 无权 `/user/repos`；改用 Edge 浏览器网页建仓，不要反复调 `create_repository`。
2. **`dom_cua_type` 对 GitHub 输入框无效、`dom_cua_set_form_value` 未实现**：改用 `cua_click(x, y)` 点输入框 + `cua_type` 输入，随后 `dom_cua_get_visible_dom` 核对 `value`。
3. **空仓库无法直接 push_files**：网页建仓时勾选 Add README，保证有 `main` 分支与初始提交；本地先 `git fetch` + `git reset --mixed FETCH_HEAD` 再提交，可保留远端历史并覆盖 README。
4. **CRLF→LF 警告**：Windows 下 git 提示 `LF will be replaced by CRLF` 属正常，提交到仓库的是 LF，内容文本未变。
5. **`find ... | xargs` 报 `environment is too large for exec()`**：直接列出文件参数或用 Python 遍历，避免 xargs。
6. **提问后必须复述**：用户明确要求提问后复述提问内容、用户回答以及未被选择的选项；同步进 `user/MEMORY.md` 后已备份到私有仓库。
7. **新增或更新的自建 skill**：建成后若用户要同步到公开仓库，把 `skills/<新skill名>/` 加入暂存并提交推送；记得先跑隐私扫描。

## Resources

- `references/repos-and-env.md`：仓库地址、本机路径映射、自建 skill 判定清单、隐私扫描清单
- `references/browser-create-repo.md`：Edge 浏览器建仓逐步操作与 DOM 交互坑
- `references/git-push-playbook.md`：git 初始化、远端对齐、提交推送、哈希校验命令模板
