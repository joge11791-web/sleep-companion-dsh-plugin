# -*- coding: utf-8 -*-
"""从主仓库 sleep-companion 同步市场版 Skill 到本 Bundle 内。

用法：python scripts/sync_skill.py
默认源：../睡前陪伴智能体（可用环境变量 SLEEP_COMPANION_ROOT 覆盖）
"""
from __future__ import annotations

import os
import shutil
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.environ.get("SLEEP_COMPANION_ROOT", os.path.join(HERE, "..", "睡前陪伴智能体"))
TARGET = os.path.join(HERE, "skills", "sleep-companion")

sys.path.insert(0, os.path.join(SOURCE, "scripts"))
import build_dist  # noqa: E402  (主仓库的单一文件清单)


def main() -> None:
    if not os.path.isdir(SOURCE):
        raise SystemExit(f"找不到主仓库：{SOURCE}")
    if os.path.isdir(TARGET):
        shutil.rmtree(TARGET)
    os.makedirs(TARGET, exist_ok=True)
    for rel in build_dist.MARKET_FILES:
        # 用市场版 SKILL.md（单行 description + 市场字段），其余与主仓库完全一致
        src_rel = "release/workbuddy/SKILL.md" if rel == "SKILL.md" else rel
        src = os.path.join(SOURCE, src_rel)
        dst = os.path.join(TARGET, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
    shutil.copy2(os.path.join(SOURCE, "release", "workbuddy", "icon-512.png"),
                 os.path.join(HERE, "icon.png"))
    print(f"ok: 已同步 {len(build_dist.MARKET_FILES)} 个 Skill 文件 + icon.png")


if __name__ == "__main__":
    main()
