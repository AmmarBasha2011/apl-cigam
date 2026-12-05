"""مولّد تلقائياً — مكتبة cigam لـ APL.

مكتبة cigam للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cigam، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CIGAM_FUNCS = {
    "سيجام_طابق": "cigam.Match",
    "سيجام_طابق_هل_ابك": "cigam.Match.is_apk",
    "سيجام_طابق_هل_ارسك": "cigam.Match.is_arsc",
    "سيجام_طابق_هل_اكسمل": "cigam.Match.is_axml",
    "سيجام_طابق_هل_ب_7_ب": "cigam.Match.is_p7b",
    "سيجام_طابق_هل_بنج": "cigam.Match.is_png",
    "سيجام_طابق_هل_تار": "cigam.Match.is_tar",
    "سيجام_طابق_هل_جبج": "cigam.Match.is_jpg",
    "سيجام_طابق_هل_جيف": "cigam.Match.is_gif",
    "سيجام_طابق_هل_ديكس": "cigam.Match.is_dex",
    "سيجام_طابق_هل_سقليت": "cigam.Match.is_sqlite",
    "سيجام_طابق_هل_وج": "cigam.Match.is_ogg",
    "سيجام_طابق_هل_وديكس": "cigam.Match.is_odex",
    "سيجام_طابق_هل_يكو": "cigam.Match.is_ico",
    "سيجام_طابق_هل_يلف": "cigam.Match.is_elf",
    "سيجام_ماجيك": "cigam.Magic",
    "سيجام_ماجيك_جلب_ديسك": "cigam.Magic.get_desc",
    "سيجام_ماجيك_جلب_ميم": "cigam.Magic.get_mime",
    "سيجام_ماجيك_جلب_نوع": "cigam.Magic.get_type",
    "سيجام_ماجيك_جلب_يكستينسيون": "cigam.Magic.get_extension",
    "سيجام_ماجيك_يستيكست": "cigam.Magic.istext",
}

CIGAM_CONSTS = {
}

IMPORT_MODULES = ['cigam']
IMPORT_CHECK = r"(?<![\w.])(?:cigam)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CIGAM_HELP = [
    "# cigam - مكتبة cigam للغة APL",
]

_CIGAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cigam_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CIGAM_CONSTS:
        return CIGAM_CONSTS[word]
    if word in CIGAM_FUNCS:
        return CIGAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CIGAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CIGAM_TOKEN.sub(_cigam_replace, text)
