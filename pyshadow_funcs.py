"""مولّد تلقائياً — مكتبة pyshadow لـ APL.

مكتبة pyshadow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyshadow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSHADOW_FUNCS = {
    "بيشادو_مين_دوكومينت_هل_ريدي": "pyshadow.main.DocumentIsReady",
    "بيشادو_مين_شادو": "pyshadow.main.Shadow",
    "بيشادو_مين_شادو_انتظار_فور_باج_لوديد": "pyshadow.main.Shadow.wait_for_page_loaded",
    "بيشادو_مين_شادو_جد_يليمينت": "pyshadow.main.Shadow.find_element",
    "بيشادو_مين_شادو_جد_يليمينت_حسب_كسباث": "pyshadow.main.Shadow.find_element_by_xpath",
    "بيشادو_مين_شادو_جد_يليمينتس": "pyshadow.main.Shadow.find_elements",
    "بيشادو_مين_شادو_جد_يليمينتس_حسب_كسباث": "pyshadow.main.Shadow.find_elements_by_xpath",
    "بيشادو_مين_شادو_جلب_اتريبوت": "pyshadow.main.Shadow.get_attribute",
    "بيشادو_مين_شادو_جلب_التالي_سيبلينج_يليمينت": "pyshadow.main.Shadow.get_next_sibling_element",
    "بيشادو_مين_شادو_جلب_بارينت_يليمينت": "pyshadow.main.Shadow.get_parent_element",
    "بيشادو_مين_شادو_جلب_بريفياوس_سيبلينج_يليمينت": "pyshadow.main.Shadow.get_previous_sibling_element",
    "بيشادو_مين_شادو_جلب_تشيلد_يليمينتس": "pyshadow.main.Shadow.get_child_elements",
    "بيشادو_مين_شادو_جلب_سيبلينج_يليمينت": "pyshadow.main.Shadow.get_sibling_element",
    "بيشادو_مين_شادو_جلب_شادو_يليمينت": "pyshadow.main.Shadow.get_shadow_element",
    "بيشادو_مين_شادو_جلب_كل_سيبلينج_يليمينت": "pyshadow.main.Shadow.get_all_sibling_element",
    "بيشادو_مين_شادو_جلب_كل_شادو_يليمينت": "pyshadow.main.Shadow.get_all_shadow_element",
    "بيشادو_مين_شادو_سكرول_إلى": "pyshadow.main.Shadow.scroll_to",
    "بيشادو_مين_شادو_سيليكت_تشيكبوكس": "pyshadow.main.Shadow.select_checkbox",
    "بيشادو_مين_شادو_سيليكت_دروبدون": "pyshadow.main.Shadow.select_dropdown",
    "بيشادو_مين_شادو_سيليكت_راديو": "pyshadow.main.Shadow.select_radio",
    "بيشادو_مين_شادو_ضبط_يكسبليسيت_انتظار": "pyshadow.main.Shadow.set_explicit_wait",
    "بيشادو_مين_شادو_ضبط_يمبليسيت_انتظار": "pyshadow.main.Shadow.set_implicit_wait",
    "بيشادو_مين_شادو_هل_بريسينت": "pyshadow.main.Shadow.is_present",
    "بيشادو_مين_شادو_هل_تشيكيد": "pyshadow.main.Shadow.is_checked",
    "بيشادو_مين_شادو_هل_ديسابليد": "pyshadow.main.Shadow.is_disabled",
    "بيشادو_مين_شادو_هل_فيسيبل": "pyshadow.main.Shadow.is_visible",
    "بيشادو_مين_شادو_هيغليغت": "pyshadow.main.Shadow.highlight",
    "بيشادو_مين_شادو_يكسيكوتور_جلب_وبجيكت": "pyshadow.main.Shadow.executor_get_object",
    "بيشادو_مين_شادو_ينجيكت_شادو_يكسيكوتور": "pyshadow.main.Shadow.inject_shadow_executor",
}

PYSHADOW_CONSTS = {
}

IMPORT_MODULES = ['pyshadow', 'pyshadow.main']
IMPORT_CHECK = r"(?<![\w.])(?:pyshadow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSHADOW_HELP = [
    "# pyshadow - مكتبة pyshadow للغة APL",
]

_PYSHADOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyshadow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSHADOW_CONSTS:
        return PYSHADOW_CONSTS[word]
    if word in PYSHADOW_FUNCS:
        return PYSHADOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSHADOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSHADOW_TOKEN.sub(_pyshadow_replace, text)
