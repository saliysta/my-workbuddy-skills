# Git 推送与哈希校验命令模板

## 1. 新仓库首次推送

本机 git credential manager 已配置好 `saliysta` 的凭据，可直接向 `https://github.com/saliysta/...` 推送；无需在命令行输入 token。

```bash
cd "<本地暂存目录>"
git init -b main
git config user.name "saliysta"
git config user.email "saliysta@users.noreply.github.com"
git remote add origin "https://github.com/saliysta/<repo>.git"
git fetch origin main
git reset --mixed FETCH_HEAD     # 网页建仓已有 README 初始提交，先对齐历史
git add -A
git commit -m "<提交信息>"
git push -u origin main
```

提交信息参考：

- `Add self-created WorkBuddy skills: oc养成计划, 对比图排版`
- `Sync selected WorkBuddy memory files`
- `Sync user/MEMORY.md`

## 2. 已有仓库增量推送

```bash
cd "<本地暂存目录>"
git fetch origin main
git reset --mixed FETCH_HEAD
# 复制新文件或运行 python sync.py（记忆仓库）
git status -sb
git add -A                       # 或仅 git add <指定路径>，例如只同步 user/MEMORY.md
git commit -m "<提交信息>"
git push origin main
```

仅同步单个文件时（如用户说「user/MEMORY.md 再同步一次」），即使先跑 `sync.py` 覆盖全部已配置记忆，也只 `git add user/MEMORY.md` 提交该文件。

## 3. 校验清单

```bash
# 工作区是否干净、分支跟踪状态
git status -sb

# 远端文件列表是否与预期一致
git ls-tree -r --name-only origin/main

# 逐文件 SHA-256 比对（源 → 暂存副本）
sha256sum "<源文件>" "<暂存副本>"

# 远端 blob 内容比对
git show origin/main:<path> | sha256sum
```

注意 Windows CRLF 归一化：git 会把提交文本转为 LF，导致 `git show` 的哈希与源文件（CRLF）不同。用 Python 判定文本是否逐字一致：

```python
src = open(src_path, "rb").read()
dst = subprocess.check_output(["git", "show", "origin/main:" + rel])
equal = src.replace(b"\r\n", b"\n") == dst.replace(b"\r\n", b"\n")
print("equal after LF normalization:", equal)
```

文本一致即可，不需修复。

## 4. 常见环境坑

- `git push` 超过前台超时会自动转后台任务：用 `TaskOutput(block=true)` 等待完成，确认出现 `<commit>..<commit> main -> main`，不要重复 push。
- `find ... | xargs sha256sum` 报 `environment is too large for exec()`：改为显式列出文件路径，或用 Python `os.walk` 遍历计算哈希。
- 无 `file` 命令、Python PIL 不可用等环境限制：不要试图安装额外依赖；哈希与文本校验只需标准库。
- 提交前若发现公开仓库含姓名/学号/本机路径，先按 `repos-and-env.md` 的隐私扫描清单处理后再 push。
