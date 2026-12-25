# 仓库、路径映射与清单

## 1. 两个 GitHub 仓库

| 用途 | 仓库 | 可见性 | 本地暂存目录 | 备注 |
|---|---|---|---|---|
| 自建 Skill 备份 | `https://github.com/saliysta/my-workbuddy-skills` | Public | `D:/常用文件夹/WorkBuddy/<当前会话>/output/my-workbuddy-skills/` | 目录结构 `README.md` + `skills/<skill名>/...` |
| 选定记忆备份 | `https://github.com/saliysta/workbuddy-memory` | Private | `D:/常用文件夹/WorkBuddy/<当前会话>/output/workbuddy-memory/` | 含 `README.md`、`sync.py`、`ai生图/`、`毕设/`、`毕设/ai生图/`、`user/MEMORY.md` |

两个仓库均由 Edge 浏览器网页创建（GitHub MCP 连接器无建仓权限）。GitHub 账号为 `saliysta`。

本地暂存目录按会话隔离，若当前会话下 `output/` 中尚无仓库副本，直接 `git clone` 对应仓库即可：

```bash
git clone https://github.com/saliysta/my-workbuddy-skills.git
git clone https://github.com/saliysta/workbuddy-memory.git
```

## 2. 本机路径映射

| 资产 | 路径 |
|---|---|
| 用户级 skills | `C:/Users/saliyasta/.workbuddy/skills/` |
| 项目级 skills | `<工作区>/.workbuddy/skills/` |
| 工作区根 | `D:/常用文件夹/WorkBuddy/` |
| 项目记忆 | `D:/常用文件夹/WorkBuddy/<项目>/.workbuddy/memory/*.md`（含二级项目目录，如 `毕设/ai生图/.workbuddy/memory/`） |
| 用户级记忆与身份文件 | `C:/Users/saliyasta/.workbuddy/user-45208a3d-4918-4fd7-8a90-9f722d6e895e-personal/`（`MEMORY.md`、`SOUL.md`、`IDENTITY.md`、`USER.md`、`BOOTSTRAP.md`） |
| 云端长期记忆 | 无批量导出接口，只能通过 `MemoryRecall` 按问题检索，不可整库同步 |

## 3. 自建 Skill 判定清单

判定规则：目录内有 `SKILL.md`，frontmatter 含 `agent_created: true`，**且**目录内没有 `_skillhub_meta.json`。

截至本次流程执行时：

- 自建（已备份到公开仓库）：
  - `oc养成计划`：`SKILL.md`、`references/project-archive.md`、`references/workflow-details.md`、`scripts/archive_images.py`
  - `对比图排版`：`SKILL.md`、`assets/comparison-template.html`、`references/ffmpeg-stitch.md`
- 本 skill 新建、尚未同步到公开仓库：`GitHubBackup`（目录名 `GitHub备份`）
- 市场安装（不备份）：含 `_skillhub_meta.json` 的其他 skill，例如 `docx-redline`、`global-biblio-base`、`skill-creator`、`image-gen` 等；即使其 frontmatter 带 `agent_created: true` 也不算自建。

每次执行前重新扫描目录，不依赖静态清单：

```bash
for d in "C:/Users/saliyasta/.workbuddy/skills/"*/; do
  if [ -f "${d}SKILL.md" ] && grep -q '^agent_created:[[:space:]]*true' "${d}SKILL.md" && [ ! -f "${d}_skillhub_meta.json" ]; then
    echo "SELF: $d"
  fi
done
```

## 4. 隐私扫描清单

公开仓库必须扫描；私有仓库可原样保存，但要提醒用户将来改公开前需脱敏。

```bash
grep -rniE '(api[_-]?key|secret|token|password|sk-[A-Za-z0-9]{10,}|3123001913|高益鸣|saliyasta|C:\\Users\\|D:\\常用)' <待上传目录>
```

关注项：

- 凭据类：`api_key`、`token`、`secret`、`password`、`sk-...`、Cookie、OAuth client secret
- 个人身份：真实姓名、学号、手机号、邮箱、家庭住址
- 本机路径：`C:\Users\...`、`D:\常用文件夹\...`（路径中可能含用户名）
- 私有 URL、内部文档链接

命中后：公开仓库先脱敏或询问用户是否排除；私有仓库记录「含个人信息」并在 README 标注不可转为 Public。

## 5. 用户决策复述规则

用户明确偏好（已写入 `user/MEMORY.md` 并纳入私有备份）：

1. 访问外部网址时主动告知 URL，但**不因访问网址等待确认**；敏感凭证/令牌不透露。
2. **提问后复述**：向用户提问后，输出结果时必须复述提问内容和用户给出的回答；若提问附带选项，还需列出用户未被选择的回答。

涉及备份范围、仓库名、公开/私有等选择时，用 `AskUserQuestion` 提问后务必在结果中完整复述选项与未选项（例如：选择「仅自建 2 个 / my-workbuddy-skills / Public」时，同时列出未选的「全部 skill」「其他仓库名」「Private」）。
