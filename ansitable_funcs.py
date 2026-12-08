"""مولّد تلقائياً — مكتبة ansitable لـ APL.

مكتبة ansitable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansitable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSITABLE_FUNCS = {
    "انسيتابل_تابل_ANSI_تابل": "ansitable.table.ANSITable",
    "انسيتابل_تابل_ANSI_تابل_ادكولومن": "ansitable.table.ANSITable.addcolumn",
    "انسيتابل_تابل_ANSI_تابل_بانداس": "ansitable.table.ANSITable.Pandas",
    "انسيتابل_تابل_ANSI_تابل_بانداس_2": "ansitable.table.ANSITable.pandas",
    "انسيتابل_تابل_ANSI_تابل_برينت": "ansitable.table.ANSITable.print",
    "انسيتابل_تابل_ANSI_تابل_رتّب": "ansitable.table.ANSITable.sort",
    "انسيتابل_تابل_ANSI_تابل_رو": "ansitable.table.ANSITable.row",
    "انسيتابل_تابل_ANSI_تابل_رول": "ansitable.table.ANSITable.rule",
    "انسيتابل_تابل_ANSI_تابل_ريست": "ansitable.table.ANSITable.rest",
    "انسيتابل_تابل_ANSI_تابل_كسف": "ansitable.table.ANSITable.csv",
    "انسيتابل_تابل_ANSI_تابل_لاتيكس": "ansitable.table.ANSITable.latex",
    "انسيتابل_تابل_ANSI_تابل_ماركدون": "ansitable.table.ANSITable.markdown",
    "انسيتابل_تابل_ANSI_تابل_هتمل": "ansitable.table.ANSITable.html",
    "انسيتابل_تابل_ANSI_تابل_ويكيتابل": "ansitable.table.ANSITable.wikitable",
    "انسيتابل_تابل_ANSI_تابل_يكسبورت": "ansitable.table.ANSITable.export",
    "انسيتابل_تابل_ANSI_ماتريكس": "ansitable.table.ANSIMatrix",
    "انسيتابل_تابل_ANSI_ماتريكس_برينت": "ansitable.table.ANSIMatrix.print",
    "انسيتابل_تابل_ANSI_ماتريكس_نص": "ansitable.table.ANSIMatrix.str",
    "انسيتابل_تابل_خيارات": "ansitable.table.options",
    "انسيتابل_تابل_سيل": "ansitable.table.Cell",
    "انسيتابل_تابل_كولومن": "ansitable.table.Column",
}

ANSITABLE_CONSTS = {
    "انسيتابل_تابل_TYPE_تشيكينج": "ansitable.table.TYPE_CHECKING",
}

IMPORT_MODULES = ['ansitable', 'ansitable.table']
IMPORT_CHECK = r"(?<![\w.])(?:ansitable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSITABLE_HELP = [
    "# ansitable - مكتبة ansitable للغة APL",
]

_ANSITABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansitable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSITABLE_CONSTS:
        return ANSITABLE_CONSTS[word]
    if word in ANSITABLE_FUNCS:
        return ANSITABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSITABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSITABLE_TOKEN.sub(_ansitable_replace, text)
