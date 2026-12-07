"""مولّد تلقائياً — مكتبة fasttext_wheel لـ APL.

مكتبة fasttext_wheel — مكتبة fasttext للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fasttext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTTEXT_WHEEL_FUNCS = {
    "فاستيكست_فاست_نص_اقرأ_ارجس": "fasttext.FastText.read_args",
    "فاستيكست_فاست_نص_ترين_سوبيرفيسيد": "fasttext.FastText.train_supervised",
    "فاستيكست_فاست_نص_ترين_ونسوبيرفيسيد": "fasttext.FastText.train_unsupervised",
    "فاستيكست_فاست_نص_توكينيز": "fasttext.FastText.tokenize",
    "فاستيكست_فاست_نص_حمّل_موديل": "fasttext.FastText.load_model",
    "فاستيكست_فاست_نص_سكيبجرام": "fasttext.FastText.skipgram",
    "فاستيكست_فاست_نص_سوبيرفيسيد": "fasttext.FastText.supervised",
    "فاستيكست_فاست_نص_كبو": "fasttext.FastText.cbow",
    "فاستيكست_فاست_نص_يبرينت": "fasttext.FastText.eprint",
    "فاستيكست_وتيل_وتيل_تيست": "fasttext.util.util.test",
    "فاستيكست_وتيل_وتيل_جد_نيريست_نيغبور": "fasttext.util.util.find_nearest_neighbor",
    "فاستيكست_وتيل_وتيل_دونلود_موديل": "fasttext.util.util.download_model",
    "فاستيكست_وتيل_وتيل_ريدوك_موديل": "fasttext.util.util.reduce_model",
}

FASTTEXT_WHEEL_CONSTS = {
    "فاستيكست_BOW": "fasttext.BOW",
    "فاستيكست_EOS": "fasttext.EOS",
    "فاستيكست_EOW": "fasttext.EOW",
    "فاستيكست_فاست_نص_BOW": "fasttext.FastText.BOW",
    "فاستيكست_فاست_نص_EOS": "fasttext.FastText.EOS",
    "فاستيكست_فاست_نص_EOW": "fasttext.FastText.EOW",
}

IMPORT_MODULES = ['fasttext', 'fasttext.FastText', 'fasttext.util.util']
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
