"""مولّد تلقائياً — مكتبة betacal لـ APL.

مكتبة betacal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية betacal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BETACAL_FUNCS = {
    "بيتاكال_بيتا_كاليبراتيون": "betacal.BetaCalibration",
    "بيتاكال_بيتا_كاليبراتيون_بريديكت": "betacal.BetaCalibration.predict",
    "بيتاكال_بيتا_كاليبراتيون_ضبط_بريديكت_ريكويست": "betacal.BetaCalibration.set_predict_request",
    "بيتاكال_بيتا_كاليبراتيون_ضبط_سكور_ريكويست": "betacal.BetaCalibration.set_score_request",
    "بيتاكال_بيتا_كاليبراتيون_ضبط_فيت_ريكويست": "betacal.BetaCalibration.set_fit_request",
    "بيتاكال_بيتا_كاليبراتيون_فيت": "betacal.BetaCalibration.fit",
}

BETACAL_CONSTS = {
}

IMPORT_MODULES = ['betacal']
IMPORT_CHECK = r"(?<![\w.])(?:betacal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BETACAL_HELP = [
    "# betacal - مكتبة betacal للغة APL",
]

_BETACAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _betacal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BETACAL_CONSTS:
        return BETACAL_CONSTS[word]
    if word in BETACAL_FUNCS:
        return BETACAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BETACAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BETACAL_TOKEN.sub(_betacal_replace, text)
