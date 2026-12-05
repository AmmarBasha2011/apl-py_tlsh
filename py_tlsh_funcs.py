"""مولّد تلقائياً — مكتبة py_tlsh لـ APL.

مكتبة tlsh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tlsh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_TLSH_FUNCS = {
    "تلش_تلش": "tlsh.Tlsh",
    "تلش_تلش_إلى_بيت_اري": "tlsh.Tlsh.toByteArray",
    "تلش_تلش_بوكيت_قيمة": "tlsh.Tlsh.bucket_value",
    "تلش_تلش_تشيكسوم": "tlsh.Tlsh.checksum",
    "تلش_تلش_حدّث": "tlsh.Tlsh.update",
    "تلش_تلش_ديف": "tlsh.Tlsh.diff",
    "تلش_تلش_فروم_تلش_نص": "tlsh.Tlsh.fromTlshStr",
    "تلش_تلش_فينال": "tlsh.Tlsh.final",
    "تلش_تلش_هيكسديجيست": "tlsh.Tlsh.hexdigest",
    "تلش_ديف": "tlsh.diff",
    "تلش_ديفكسلين": "tlsh.diffxlen",
    "تلش_فورسيهاش": "tlsh.forcehash",
    "تلش_كونسيرفاتيفيهاش": "tlsh.conservativehash",
    "تلش_هاش": "tlsh.hash",
    "تلش_ولدكونسيرفاتيفيهاش": "tlsh.oldconservativehash",
    "تلش_ولدهاش": "tlsh.oldhash",
}

PY_TLSH_CONSTS = {
}

IMPORT_MODULES = ['tlsh']
IMPORT_CHECK = r"(?<![\w.])(?:tlsh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_TLSH_HELP = [
    "# py_tlsh - مكتبة tlsh للغة APL",
]

_PY_TLSH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_tlsh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_TLSH_CONSTS:
        return PY_TLSH_CONSTS[word]
    if word in PY_TLSH_FUNCS:
        return PY_TLSH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_TLSH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_TLSH_TOKEN.sub(_py_tlsh_replace, text)
