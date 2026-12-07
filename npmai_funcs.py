"""مولّد تلقائياً — مكتبة npmai لـ APL.

مكتبة npmai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية npmai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NPMAI_FUNCS = {
    "نبمي_نبمي_راج": "npmai.npmai.Rag",
    "نبمي_نبمي_راج_سيند": "npmai.npmai.Rag.send",
    "نبمي_نبمي_راج_فيكتور_دب_وس": "npmai.npmai.Rag.vector_db_use",
    "نبمي_نبمي_ميموري": "npmai.npmai.Memory",
    "نبمي_نبمي_ميموري_امسح_ميموري": "npmai.npmai.Memory.clear_memory",
    "نبمي_نبمي_ميموري_حمّل_ميموري_فاريابليس": "npmai.npmai.Memory.load_memory_variables",
    "نبمي_نبمي_ميموري_ساف_كونتيكست": "npmai.npmai.Memory.save_context",
    "نبمي_نبمي_ولاما": "npmai.npmai.Ollama",
    "نبمي_نبمي_ولاما_ينفوك": "npmai.npmai.Ollama.invoke",
}

NPMAI_CONSTS = {
}

IMPORT_MODULES = ['npmai', 'npmai.npmai']
IMPORT_CHECK = r"(?<![\w.])(?:npmai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NPMAI_HELP = [
    "# npmai - مكتبة npmai للغة APL",
]

_NPMAI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _npmai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NPMAI_CONSTS:
        return NPMAI_CONSTS[word]
    if word in NPMAI_FUNCS:
        return NPMAI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NPMAI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NPMAI_TOKEN.sub(_npmai_replace, text)
