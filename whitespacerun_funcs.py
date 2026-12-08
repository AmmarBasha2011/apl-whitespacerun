"""مولّد تلقائياً — مكتبة whitespacerun لـ APL.

مكتبة whitespace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية whitespace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHITESPACERUN_FUNCS = {
    "وهيتيسباك_ديسبلي_شو_كلينينج_كومبليت": "whitespace.display.show_cleaning_complete",
    "وهيتيسباك_ديسبلي_شو_ينستالاتيون_كومبليت": "whitespace.display.show_installation_complete",
    "وهيتيسباك_كلي_مين": "whitespace.cli.main",
    "وهيتيسباك_كور_كلين_ساورك": "whitespace.core.clean_source",
    "وهيتيسباك_كور_كلين_ملف": "whitespace.core.clean_file",
}

WHITESPACERUN_CONSTS = {
    "وهيتيسباك_ديسبلي_SIGN_OFF": "whitespace.display.SIGN_OFF",
    "وهيتيسباك_ديسبلي_دراجون_ASCII": "whitespace.display.DRAGON_ASCII",
}

IMPORT_MODULES = ['whitespace', 'whitespace.cli', 'whitespace.core', 'whitespace.display']
IMPORT_CHECK = r"(?<![\w.])(?:whitespace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHITESPACERUN_HELP = [
    "# whitespacerun - مكتبة whitespace للغة APL",
]

_WHITESPACERUN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whitespacerun_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHITESPACERUN_CONSTS:
        return WHITESPACERUN_CONSTS[word]
    if word in WHITESPACERUN_FUNCS:
        return WHITESPACERUN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHITESPACERUN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHITESPACERUN_TOKEN.sub(_whitespacerun_replace, text)
