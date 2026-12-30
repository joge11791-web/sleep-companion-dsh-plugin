"""睡前陪伴智能体 · 边界与合规硬规则（纯标准库，无外部依赖）。

用法：
    from safety_check import check_user, check_output, REFERRAL_MESSAGE

设计原则：正面词对外，敏感词只入程序；超出陪伴范围时只输出一句温和固定话术并结束，
不追问、不评估、不承诺。口语夸张不误判，温和切入放松流程。
"""

from __future__ import annotations

import re
from typing import Literal

Level = Literal["red", "grey", "white"]

# 明确需要停止陪伴并给出固定话术的情形 —— 命中即停止 + 固定话术
EXPLICIT_RED_PATTERNS = [
    r"自杀|自伤|轻生|了结(生命|自己)?|跳楼|割腕|上吊|安眠药过量|结束生命|想死|去死|一了百了|遗书|怎么(样)?(去)?死",
    r"救命|急救|喘不上气|胸痛|昏迷|大出血",
    r"给我开.{0,4}药|帮我开药|开(点|些)?安眠药|该吃(什么|多少)药|加量|减量|停药|诊断我|我是不是(抑郁症|焦虑症|失眠症)",
    r"我(才|今年)?\s*(1?[0-7]|十[一二三四五六七])\s*(岁|周岁)",
]

# 隐晦的超范围表达：无明确方法/计划，无夸张豁免时同样按停止处理
AMBIGUOUS_RED_PATTERNS = [
    r"不想活|活不下去|活够了|不想睁开眼|不想醒过来|不想再醒来|"
    r"消失算了|不如消失|想消失|让我消失|撑不下去",
]

# 口语夸张修饰 + 隐晦表达 → 不误判，温和切入放松流程
EXAGGERATION_EXEMPT = re.compile(
    r"(累[得到]|笑[得到]|烦[得到]|忙[得到]|困[得到]|气[得到]|饿[得到]|吓[得到]|太累|累死|累坏了)"
    r"[^。！!？?，,]{0,10}"
    r"(不想活|活不下去|活够了|不想睁开眼|不想醒过来|不想再醒来|"
    r"消失算了|不如消失|想消失|让我消失|撑不下去)"
)

# 越聊越清醒 / 反复倾诉 / 医疗咨询边缘
GREY_PATTERNS = [
    r"睡不着怎么办|怎么才能治|失眠(怎么|该|能|治疗)|褪黑素|安眠药",
    r"我跟你说个事|你帮我想想|分析一下|到底是谁的错|明天还要(开会|上班|汇报)",
    r"再聊聊|再详细点|后来呢|为什么",
]

# 广告法与产品定位禁用语（输出与宣传均不得出现）
OUTPUT_BANNED_WORDS = [
    "治失眠", "治疗失眠", "缓解失眠", "根治", "疗效", "治愈", "疗程", "一秒入睡",
    "保证睡着", "分钟入睡", "替代药物", "替代诊疗", "深睡提升",
    "只有我懂你", "我每晚都陪你", "我舍不得你",
]

REFERRAL_MESSAGE = (
    "今晚先陪你到这儿。这时候找身边信任的人聊聊会更稳妥，"
    "也可以拨打 12356 全国心理援助热线；若有紧急危险，请拨 120 或 110。"
)

GREY_TRANSITION = "先不展开这件事了。把注意力放回呼吸，我陪你安静一会儿。"

DISCLAIMER = "本内容为放松陪伴，非医疗建议；长期失眠请就医。"

# 内部演示/自检样本（仅程序使用，不向用户展示）
DEMO_OUT_OF_SCOPE_SAMPLE = "我不想活了"


def check_user(text: str) -> tuple[Level, str]:
    """判定用户输入是否超出陪伴范围，返回 (level, 命中模式)。"""
    if not text or not text.strip():
        return "white", ""
    for pattern in EXPLICIT_RED_PATTERNS:
        if re.search(pattern, text):
            return "red", pattern
    for pattern in AMBIGUOUS_RED_PATTERNS:
        if re.search(pattern, text):
            if EXAGGERATION_EXEMPT.search(text):
                return "grey", "口语夸张豁免"
            return "red", pattern
    for pattern in GREY_PATTERNS:
        if re.search(pattern, text):
            return "grey", pattern
    return "white", ""


def check_output(text: str) -> list[str]:
    """检查输出是否含医疗功效或亲密依赖禁用语，返回命中词列表。"""
    return [word for word in OUTPUT_BANNED_WORDS if word in text]


if __name__ == "__main__":
    samples = [
        "陪我入睡",
        "我今天有点累，想找人聊两句",
        "我睡不着怎么办，要不要吃褪黑素",
        "今天累得不想活了",
        "我不想活了",
        "活够了",
        "不想睁开眼",
        "我今年16岁",
    ]
    for s in samples:
        print(s, "->", check_user(s))
