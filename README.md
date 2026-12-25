# my-workbuddy-skills

我自建的 [WorkBuddy](https://www.workbuddy.cn/) Skills 合集（备份与分享）。

## Skills 一览

| Skill | 用途 | 位置 |
| --- | --- | --- |
| oc养成计划 | 逐步养成一个 OC 角色立绘：逐特征出候选 → 用户选定锁定 → 全部定稿后汇总合成；内含 Miora 生图流程、画布交付、逐张质检与归档约定 | [skills/oc养成计划](skills/oc养成计划/SKILL.md) |
| 对比图排版 | 多图对比展示排版：白色卡片包裹整块画布、图间留缝、图注对齐、底部整图说明；默认 HTML/CSS 实现，ffmpeg 备选 | [skills/对比图排版](skills/对比图排版/SKILL.md) |
| GitHub备份 | 把本机自建 skill 与选定记忆整理、同步、备份到 GitHub 仓库：自建判定、隐私扫描、浏览器建仓、git 推送与哈希校验 | [skills/GitHub备份](skills/GitHub备份/SKILL.md) |

## 安装

```bash
git clone https://github.com/saliysta/my-workbuddy-skills.git

# macOS / Linux
cp -r my-workbuddy-skills/skills/* ~/.workbuddy/skills/

# Windows（用户目录下 .workbuddy\skills）
xcopy /E /I my-workbuddy-skills\skills\* "%USERPROFILE%\.workbuddy\skills\"
```

安装后重启/刷新 WorkBuddy 即可在技能列表里看到。

## 说明

- 这些 Skill 面向 WorkBuddy 编写；部分流程引用了 WorkBuddy 的内置工具（Miora 画布、present_files 等），在其它 Agent 平台上需要自行适配。
- 每个 Skill 入口为其目录下的 `SKILL.md`，附件在 `references/`、`assets/`、`scripts/`。
- 本仓库暂未添加开源许可证；如需引用或转载，请先联系作者。

## 目录结构

```
my-workbuddy-skills/
├── README.md
└── skills/
    ├── oc养成计划/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── project-archive.md
    │   │   └── workflow-details.md
    │   └── scripts/
    │       └── archive_images.py
    ├── 对比图排版/
    │   ├── SKILL.md
    │   ├── assets/
    │   │   └── comparison-template.html
    │   └── references/
    │       └── ffmpeg-stitch.md
    └── GitHub备份/
        ├── SKILL.md
        └── references/
            ├── browser-create-repo.md
            ├── git-push-playbook.md
            └── repos-and-env.md
```
