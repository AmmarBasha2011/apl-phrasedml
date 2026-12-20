"""مولّد تلقائياً — مكتبة phrasedml لـ APL.

مكتبة phrasedml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phrasedml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHRASEDML_FUNCS = {
    "فريز_دي_إم_إل_فراسيدمل_أضف_دوت_XML_إلى_موديل_ساورسيس": "phrasedml.phrasedml.addDotXMLToModelSources",
    "فريز_دي_إم_إل_فراسيدمل_امسح_ريفيرينسيد_SBML": "phrasedml.phrasedml.clearReferencedSBML",
    "فريز_دي_إم_إل_فراسيدمل_جلب_آخر_SEDML": "phrasedml.phrasedml.getLastSEDML",
    "فريز_دي_إم_إل_فراسيدمل_جلب_آخر_خطأ": "phrasedml.phrasedml.getLastError",
    "فريز_دي_إم_إل_فراسيدمل_جلب_آخر_خطأ_سطر": "phrasedml.phrasedml.getLastErrorLine",
    "فريز_دي_إم_إل_فراسيدمل_جلب_آخر_فرا_SEDML": "phrasedml.phrasedml.getLastPhraSEDML",
    "فريز_دي_إم_إل_فراسيدمل_جلب_فراسيد_وارنينجس": "phrasedml.phrasedml.getPhrasedWarnings",
    "فريز_دي_إم_إل_فراسيدمل_ضبط_اكتب_SEDML_تيميستامب": "phrasedml.phrasedml.setWriteSEDMLTimestamp",
    "فريز_دي_إم_إل_فراسيدمل_ضبط_ريفيرينسيد_SBML": "phrasedml.phrasedml.setReferencedSBML",
    "فريز_دي_إم_إل_فراسيدمل_ضبط_وركينج_ديريكتوري": "phrasedml.phrasedml.setWorkingDirectory",
    "فريز_دي_إم_إل_فراسيدمل_فري_كل_فراسيد": "phrasedml.phrasedml.freeAllPhrased",
    "فريز_دي_إم_إل_فراسيدمل_كونفيرت_ملف": "phrasedml.phrasedml.convertFile",
    "فريز_دي_إم_إل_فراسيدمل_كونفيرت_نص": "phrasedml.phrasedml.convertString",
}

PHRASEDML_CONSTS = {
}

IMPORT_MODULES = ['phrasedml', 'phrasedml.phrasedml']
IMPORT_CHECK = r"(?<![\w.])(?:phrasedml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHRASEDML_HELP = [
    "# phrasedml - مكتبة phrasedml للغة APL",
]

_PHRASEDML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _phrasedml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHRASEDML_CONSTS:
        return PHRASEDML_CONSTS[word]
    if word in PHRASEDML_FUNCS:
        return PHRASEDML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHRASEDML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHRASEDML_TOKEN.sub(_phrasedml_replace, text)
