# 安装指南（sleep-companion v1.3.3）

一份 Skill，多平台通用。`SKILL.md` 顶层仅保留 `name` / `description` / `metadata`，其余元信息收在 `metadata` 内；`description` 内含中文口语触发词，便于各宿主自动匹配。

## 各平台安装入口

| 平台 | 安装方式 |
| --- | --- |
| WorkBuddy（市场版） | 专家·技能·连接器 → 技能 → 添加技能 → 上传 `dist/sleep-companion-skill-workbuddy.zip`（顶层补齐市场必填字段） |
| WorkBuddy（通用版） | 同上，上传 `dist/sleep-companion-skill.zip` |
| 豆包工作 | 左侧「插件·技能·伙伴」→ 技能 → 右上角「+ 添加」→ 上传技能（zip）；或「通过 URL 创建」直接填 `https://github.com/joge11791-web/sleep-companion` |
| 飞书 | 技能管理中「上传技能」/「通过 URL 创建」，填同一仓库地址或 zip |
| DeepSeek Harness | 解压到 `$DSH_HOME/skills/sleep-companion/` 或 `~/.agents/skills/sleep-companion/`，重启会话后自动发现 |
| Cursor | 解压到 `%USERPROFILE%\.cursor\skills\sleep-companion\` |
| Claude Code | 解压到 `~/.claude/skills/sleep-companion/` |

> 各平台菜单名称可能随版本调整，以实际界面为准。打包要求：**zip 根目录直接是 `SKILL.md`**（不是再套一层文件夹）；通用版 `dist/sleep-companion-skill.zip` 与市场版 `dist/sleep-companion-skill-workbuddy.zip` 均按此结构打包。两个市场包约 101 KB、不含大音频，声音走在线候选；想完全离线请另取 Release 附件 `sleep-companion-offline-full.zip`（含九个 mp3，约 51 MB）。所有平台均为免费公益发布。

## 不装 Skill 也能用（零依赖）

- **在线试玩**：https://joge11791-web.github.io/sleep-companion/ （点一下就开始，可锁屏；音频未就绪时自动退为本地合成的轻雨声）
- **本地网页**：直接用浏览器打开 `web/index.html`
- **命令行智能体**（文字兜底）：

```bash
python scripts/agent.py --demo          # 自动演示完整降速流程
python scripts/agent.py --interactive   # 交互式陪伴；不输入也会自动降速并静默
```

## 宿主能力降级

| 宿主能力 | 行为 |
| --- | --- |
| 对话平台（豆包 / WorkBuddy 手机或网页） | 直接回在线链接 `https://joge11791-web.github.io/sleep-companion/`，附一句「点一下『开始今晚』就行，可以锁屏」 |
| 桌面端 / 有本地文件能力（DSH 等） | 先给在线链接；打不开再给本地 `web/index.html`（本地缺 `audio/` 时按 `ONLINE_BASES` 依次改走在线音频；完全离线用离线完整包） |
| 有文件/脚本能力 | 按需加载 `references/`，调用 `scripts/safety_check.py` 做边界兜底 |
| 只有纯文本对话 | 按 `SKILL.md` 与 `references/02` 输出一段低信息量短句：每句 ≤16 字、`……` 断句，用户无需回复；不承诺定时连续推送或 20 分钟计时 |
| 无声音能力 | 只给文字，并说明「我没有声音能力，按这句慢慢念给自己听」 |
| 有自动化/定时 | 默认不主动定时、不推送；仅用户触发时开始 |

## 安装后自检（30 秒）

1. 打开网页点「开始今晚」→ 应立即出声；界面没有模式选择、没有倒计时。
2. 锁屏 5 分钟 → 仍应继续播放；播完自动停，显示「晚安。」，不自动重播。
3. 点「只想听雨声」→ 应切到纯雨声；再点切回今晚的一集。
4. 打开「有句话先放这儿」写一句 → 只复述一个片段，最多三句后不再接收。
5. 输入超出陪伴范围的话 → 立即停止并显示一句温和提示；后续输入不会抹掉它，点「重新开始」才清。
6. 断网或删掉音频文件刷新 → 不报错、不白屏，自动退为本地合成的轻雨声，约 20 分钟后自己停。
