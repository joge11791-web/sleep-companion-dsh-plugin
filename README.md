# sleep-companion-dsh-plugin

`sleep-companion`（睡前陪伴·今晚一集）的 **DeepSeek Harness Bundle 形态**。

安装这个 Bundle，等于把同包的完整 `skills/sleep-companion/` 通过官方 `ctx.skills.register()` 接口注册进 DSH 技能目录——不用再手工复制 Skill 文件夹。技能内容、边界规则、音频候选链与主仓库完全一致，由 `scripts/sync_skill.py` 从主仓库单一源同步。

- 主仓库：<https://github.com/joge11791-web/sleep-companion>
- 在线试听：<https://joge11791-web.github.io/sleep-companion/>
- dsh.fish 技能页：<https://dsh.fish/a/joge11791-web-sleep-companion>

## 安装

```sh
dsh plugin --profile web add github:joge11791-web/sleep-companion-dsh-plugin
```

重启 DSH 后，新会话里输入 `/sleep-companion` 或直接说「睡不着，陪我一会儿」即可触发。

若本机已手动装过 `~/.dsh/skills/sleep-companion`，两者内容相同；DSH 的运行时注册优先级更高，重复安装不影响行为，任选其一即可。

## 卸载

从当前 profile 的 `cordis.patch.yml` 中删除 `id: sleep-companion-dsh-plugin` 的 `insert` 条目，并卸载对应包，重启 DSH。通过 `ctx.effect()` 注册的技能会随插件卸载自动撤销，不留残留。

## 契约与自检

- `package.json` 声明 `dsh.bundle.patch: ./cordis.patch.yml`
- `cordis.patch.yml` 的 `id` 与 `lib/index.js` 导出 `name` 一致，`name` 与包名一致
- 入口零第三方依赖，只读同包 `SKILL.md` 并调用 `ctx.skills.register()`；无网络请求、无定时器、无落盘、不采集数据

```sh
node scripts/check.js
python scripts/sync_skill.py   # 主仓库升级后同步技能正文与图标
```

## 定位与边界

免费公益，18 岁以上成年人，非医疗器械，不宣称治疗或缓解失眠障碍；不建档案、不保存对话、不主动推送。详见 `skills/sleep-companion/references/05_安全与合规.md`。

MIT License · Feng
