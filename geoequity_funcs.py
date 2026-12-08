"""مولّد تلقائياً — مكتبة geoequity لـ APL.

مكتبة models للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية models، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOEQUITY_FUNCS = {
    "موديلس_سباتيال_سباتيال_ريجريسور": "models.spatial.SpatialRegressor",
    "موديلس_سباتيال_سباتيال_ريجريسور_بريديكت": "models.spatial.SpatialRegressor.predict",
    "موديلس_سباتيال_سباتيال_ريجريسور_سكور": "models.spatial.SpatialRegressor.score",
    "موديلس_سباتيال_سباتيال_ريجريسور_فيت": "models.spatial.SpatialRegressor.fit",
    "موديلس_سباتيال_سباتيال_ريجريسور_فيت_سكور": "models.spatial.SpatialRegressor.fit_score",
    "موديلس_ينتيربولاتيون_ينتيربولاتيون_موديل": "models.interpolation.InterpolationModel",
    "موديلس_ينتيربولاتيون_ينتيربولاتيون_موديل_بريديكت": "models.interpolation.InterpolationModel.predict",
    "موديلس_ينتيربولاتيون_ينتيربولاتيون_موديل_سكور": "models.interpolation.InterpolationModel.score",
    "موديلس_ينتيربولاتيون_ينتيربولاتيون_موديل_فيت": "models.interpolation.InterpolationModel.fit",
}

GEOEQUITY_CONSTS = {
}

IMPORT_MODULES = ['models', 'models.interpolation', 'models.spatial']
IMPORT_CHECK = r"(?<![\w.])(?:models)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOEQUITY_HELP = [
    "# geoequity - مكتبة models للغة APL",
]

_GEOEQUITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geoequity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOEQUITY_CONSTS:
        return GEOEQUITY_CONSTS[word]
    if word in GEOEQUITY_FUNCS:
        return GEOEQUITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOEQUITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOEQUITY_TOKEN.sub(_geoequity_replace, text)
