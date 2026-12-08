"""مولّد تلقائياً — مكتبة fastchat_hq لـ APL.

مكتبة fastchat_hq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastchat_hq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTCHAT_HQ_FUNCS = {
    "فاستشات_هق_تشات_افتح_AI_تشات_كلينت": "fastchat_hq.chat.OpenAIChatClient",
    "فاستشات_هق_تشات_افتح_AI_تشات_كلينت_أغلق": "fastchat_hq.chat.OpenAIChatClient.close",
    "فاستشات_هق_تشات_افتح_AI_تشات_كلينت_بويلد_ميساجيس": "fastchat_hq.chat.OpenAIChatClient.build_messages",
    "فاستشات_هق_تشات_افتح_AI_تشات_كلينت_تشات": "fastchat_hq.chat.OpenAIChatClient.chat",
    "فاستشات_هق_تشات_افتح_AI_تشات_كلينت_تشات_باتش": "fastchat_hq.chat.OpenAIChatClient.chat_batch",
    "فاستشات_هق_تشات_افتح_AI_تشات_كلينت_تشات_تدفق": "fastchat_hq.chat.OpenAIChatClient.chat_stream",
}

FASTCHAT_HQ_CONSTS = {
}

IMPORT_MODULES = ['fastchat_hq', 'fastchat_hq.chat']
IMPORT_CHECK = r"(?<![\w.])(?:fastchat_hq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTCHAT_HQ_HELP = [
    "# fastchat_hq - مكتبة fastchat_hq للغة APL",
]

_FASTCHAT_HQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastchat_hq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTCHAT_HQ_CONSTS:
        return FASTCHAT_HQ_CONSTS[word]
    if word in FASTCHAT_HQ_FUNCS:
        return FASTCHAT_HQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTCHAT_HQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTCHAT_HQ_TOKEN.sub(_fastchat_hq_replace, text)
