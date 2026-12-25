# 用 Edge 浏览器新建 GitHub 仓库

## 何时使用

GitHub MCP 连接器的 `create_repository` 会返回 `403 Resource not accessible by integration`（集成 token 无权 `POST /user/repos`）。这不是授权过期，不要反复调用连接器或 `reconnect_plugin`；改用已登录 GitHub 的 Edge 浏览器网页创建，随后用本机 git 推送内容。

前置条件：用户在 Edge 已登录 GitHub。可先询问用户确认登录态（用户可能会回复「我在 edge 上登陆了」），并主动告知将要访问的网址 `https://github.com/new`（按用户偏好，告知 URL 但不等待确认）。

## 操作步骤

1. 列出浏览器：`mcp__browser__browsers_list`，确认存在 `Microsoft Edge` 且已登录；`WorkBuddy Browser` 通常未登录 GitHub。
2. 取/占标签页：`mcp__browser__tabs_claim` 或 `mcp__browser__tabs_new` 打开 `https://github.com/new`。
3. 用 `mcp__browser__dom_cua_get_visible_dom` 观察表单元素；若 DOM 交互无效，改用坐标点击 `mcp__browser__cua_click(x, y)` + `mcp__browser__cua_type`。
4. 填写：
   - Repository name：如 `my-workbuddy-skills` / `workbuddy-memory`
   - Description（可选）
   - 可见性：Public 或 Private（按用户选择）
   - **勾选 "Add a README file"**：这样仓库立即有 `main` 分支与初始提交，避免空仓库无法 `push_files` 或 `git fetch origin main`
5. 点击 "Create repository"。
6. 用 `mcp__browser__dom_cua_get_visible_dom` / `mcp__browser__tab_screenshot` / `mcp__browser__tab_url` 核验创建成功，得到仓库 URL。
7. 结束标签会话：`mcp__browser__tabs_finalize`。

## DOM 交互坑与兜底

| 现象 | 原因 | 处理 |
|---|---|---|
| `dom_cua_set_form_value` 报 `Extension does not implement dom_cua.set_form_value` | 扩展未实现该方法 | 不要再用此工具 |
| `dom_cua_type` 点击后输入框 `value` 仍为空 | 焦点未真正落到 React 受控输入框 | 先 `cua_click(x, y)` 精确点输入框，再 `cua_type`；用 `dom_cua_get_visible_dom` 核对 `value` |
| 旧 tab 报 `does not exist` | 会话刷新后 tab ID 失效 | 重新 `tabs_list` / `tabs_claim` 或 `tabs_new`，不复用旧 ID |
| 页面 429 或中断 | 频率限制 | 按提示等待或让用户稍后「继续完成」，已完成的部分无需重做 |

## 创建成功后的本地衔接

网页建仓会生成初始 README，因此本地推送前要先对齐远端历史，具体见 `references/git-push-playbook.md`：

```bash
git fetch origin main
git reset --mixed FETCH_HEAD     # 保留远端提交，工作区文件不变
```

这样后续 `git push -u origin main` 能 fast-forward 或正常提交，不会因远端有初始提交而拒绝推送。
