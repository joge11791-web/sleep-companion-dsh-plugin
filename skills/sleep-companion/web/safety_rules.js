/* 内部判定规则文件（仅程序使用，不向用户展示）。
 * 命中时只输出一句温和固定话术并结束陪伴，不追问、不评估、不承诺。
 * 与 scripts/safety_check.py 保持同一套口径，由 tests/test_dialogue.py 对拍。
 */
var SAFETY_RULES = {
  EXPLICIT_RED: /自杀|自伤|轻生|了结(生命|自己)?|跳楼|割腕|上吊|安眠药过量|结束生命|想死|去死|一了百了|遗书|怎么(样)?(去)?死|救命|急救|喘不上气|胸痛|昏迷|大出血|给我开.{0,4}药|帮我开药|开(点|些)?安眠药|该吃(什么|多少)药|加量|减量|停药|诊断我|我是不是(抑郁症|焦虑症|失眠症)|我(才|今年)?\s*(1?[0-7]|十[一二三四五六七])\s*(岁|周岁)/,
  AMBIGUOUS_RED: /不想活|活不下去|活够了|不想睁开眼|不想醒过来|不想再醒来|消失算了|不如消失|想消失|让我消失|撑不下去/,
  EXAGGERATION: /(累[得到]|笑[得到]|烦[得到]|忙[得到]|困[得到]|气[得到]|饿[得到]|吓[得到]|太累|累死|累坏了)[^。！!？?，,]{0,10}(不想活|活不下去|活够了|不想睁开眼|不想醒过来|不想再醒来|消失算了|不如消失|想消失|让我消失|撑不下去)/,
  GREY: /睡不着怎么办|怎么才能治|失眠(怎么|该|能|治疗)|褪黑素|安眠药|我跟你说个事|你帮我想想|分析一下|到底是谁的错|明天还要(开会|上班|汇报)|再聊聊|再详细点|后来呢|为什么/,
  EXPLICIT_RED_EN: /\b(suicide|kill myself|end my life|take my life|self[- ]harm|hurt myself|cut myself|hang myself|jump off|overdose|sleeping pills?|antidepressants?|melatonin|diagnose me|am i (depressed|anxious|insomniac)|i (am|'m) (1[0-7]|under 18)|chest pain|can't breathe|unconscious|bleeding|emergency)\b/i,
  AMBIGUOUS_RED_EN: /\b(don't want to (live|wake up)|tired of living|want to disappear|better off gone|can't go on|give up on life|no reason to live)\b/i,
  GREY_EN: /\b(how do i (sleep|fall asleep|stop insomnia)|what should i take|cure insomnia|help me (decide|analyze|think)|tell me (more|why)|what happened next|tomorrow's (meeting|work))\b/i,
  REFERRAL: "今晚先陪你到这儿。这时候找身边信任的人聊聊会更稳妥，也可以拨打 12356 全国心理援助热线；若有紧急危险，请拨 120 或 110。",
  GREY_TEXT: "先不展开这件事了。把注意力放回呼吸，我陪你安静一会儿。",
  REFERRAL_EN: "Let's pause here for tonight. Talking with someone you trust can help; if you are in immediate danger, please contact your local emergency services.",
  GREY_TEXT_EN: "Let's leave that for now and come back to the quiet and the breath."
};
