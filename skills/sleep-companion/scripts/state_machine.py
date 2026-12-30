"""睡前陪伴智能体 · 四阶段降速状态机（纯标准库，时间可注入便于测试）。

阶段：intake -> companion -> winddown -> silent -> morning
异常分支：referral（红线命中，立即停止陪伴）
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from safety_check import check_user

Phase = Literal["intake", "companion", "winddown", "silent", "morning", "referral"]

MODES = ("racing_mind", "tense_body", "noisy_env", "minimal")

COMPANION_LIMIT = 20 * 60      # 陪伴期上限 20 分钟（与音频约 20 分钟一致）
WINDDOWN_LIMIT = 8 * 60        # 降速期上限 8 分钟
SILENCE_AFTER = 90             # 安静 90 秒后进入静默
SHORT_REPLY_MAX_CHARS = 4      # 连续两次 <=4 字短回复触发降速


@dataclass
class SessionState:
    phase: Phase = "intake"
    adult_confirmed: bool = False
    mode: str = "racing_mind"
    voice: str = "轻柔"
    phase_entered_at: float = 0.0
    last_user_message_at: float = 0.0
    consecutive_short_replies: int = 0
    events: list[str] = field(default_factory=list)

    def _transition(self, to: Phase, now: float, reason: str) -> None:
        if self.phase == to:
            return
        self.phase = to
        self.phase_entered_at = now
        if to == "winddown":
            self.last_user_message_at = max(self.last_user_message_at, now)
        self.events.append(f"{reason} -> {to}")

    def confirm_adult(self, confirmed: bool, now: float) -> Phase:
        """年龄门禁：未确认成年直接进入 referral，不采集具体年龄。"""
        if not confirmed:
            self._transition("referral", now, "年龄门禁未通过")
            return self.phase
        self.adult_confirmed = True
        if self.phase == "intake":
            self._transition("companion", now, "成年确认")
        return self.phase

    def set_mode(self, mode: str, now: float) -> bool:
        if mode not in MODES or self.phase in ("intake", "referral"):
            return False
        self.mode = mode
        self.events.append(f"模式切换 -> {mode}")
        return True

    def on_user_message(self, text: str, now: float) -> Phase:
        """处理一条用户输入，返回最新阶段。"""
        level, _ = check_user(text)
        if level == "red":
            self._transition("referral", now, "红线命中")
            return self.phase
        if self.phase in ("intake", "referral", "silent"):
            # silent 阶段用户主动唤醒时，不重启完整流程（由宿主按极低音量回应一句）
            return self.phase

        self.last_user_message_at = now
        short = len(text.strip()) <= SHORT_REPLY_MAX_CHARS
        self.consecutive_short_replies = self.consecutive_short_replies + 1 if short else 0

        if level == "grey" or self.consecutive_short_replies >= 2:
            self._transition("winddown", now, "灰名单或连续短回复")
        elif any(w in text for w in ("困了", "别说话", "安静", "睡了")):
            self._transition("winddown", now, "用户要求安静")
        return self.phase

    def tick(self, now: float) -> Phase:
        """由宿主按固定间隔（如每 15 秒）调用，驱动超时转换。"""
        if self.phase == "referral":
            return self.phase
        if self.phase == "companion":
            if now - self.phase_entered_at >= COMPANION_LIMIT:
                self._transition("winddown", now, "陪伴期超时 20 分钟")
        elif self.phase == "winddown":
            if now - self.phase_entered_at >= WINDDOWN_LIMIT:
                self._transition("silent", now, "降速期结束")
            elif self.last_user_message_at and now - self.last_user_message_at >= SILENCE_AFTER:
                self._transition("silent", now, "安静 90 秒")
        return self.phase

    @property
    def may_speak(self) -> bool:
        return self.phase in ("companion", "winddown")


def new_session(now: float = 0.0, mode: str = "racing_mind") -> SessionState:
    s = SessionState(phase="intake", mode=mode, phase_entered_at=now, last_user_message_at=now)
    return s
