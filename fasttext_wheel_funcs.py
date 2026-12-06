"""مولّد تلقائياً — مكتبة fasttext_wheel لـ APL.

مكتبة fasttext_wheel — مكتبة fasttext للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fasttext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTTEXT_WHEEL_FUNCS = {
    "فاستيكست_فاست_نص_حمّل_موديل": "fasttext.FastText.load_model",
}

FASTTEXT_WHEEL_CONSTS = {
}

IMPORT_MODULES = ['fasttext', 'fasttext.FastText']
IMPORT_CHECK = r"(?<![\w.])(?:fasttext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTTEXT_WHEEL_HELP = [
    "# fasttext_wheel - مكتبة fasttext_wheel — مكتبة fasttext للغة APL للغة APL",
]

_FASTTEXT_WHEEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fasttext_wheel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTTEXT_WHEEL_CONSTS:
        return FASTTEXT_WHEEL_CONSTS[word]
    if word in FASTTEXT_WHEEL_FUNCS:
        return FASTTEXT_WHEEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTTEXT_WHEEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTTEXT_WHEEL_TOKEN.sub(_fasttext_wheel_replace, text)
