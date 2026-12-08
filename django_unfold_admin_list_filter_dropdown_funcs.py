"""مولّد تلقائياً — مكتبة django_unfold_admin_list_filter_dropdown لـ APL.

مكتبة django_unfold_admin_listfilter_dropdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_unfold_admin_listfilter_dropdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_FUNCS = {
    "دجانجو_ونفولد_ادمين_ليستفيلتير_دروبدون_فيلتيرس_تشويك_دروبدون_صفّي": "django_unfold_admin_listfilter_dropdown.filters.ChoiceDropdownFilter",
    "دجانجو_ونفولد_ادمين_ليستفيلتير_دروبدون_فيلتيرس_دروبدون_صفّي": "django_unfold_admin_listfilter_dropdown.filters.DropdownFilter",
    "دجانجو_ونفولد_ادمين_ليستفيلتير_دروبدون_فيلتيرس_ريلاتيد_دروبدون_صفّي": "django_unfold_admin_listfilter_dropdown.filters.RelatedDropdownFilter",
    "دجانجو_ونفولد_ادمين_ليستفيلتير_دروبدون_فيلتيرس_ريلاتيد_فقط_دروبدون_صفّي": "django_unfold_admin_listfilter_dropdown.filters.RelatedOnlyDropdownFilter",
    "دجانجو_ونفولد_ادمين_ليستفيلتير_دروبدون_فيلتيرس_سيمبل_دروبدون_صفّي": "django_unfold_admin_listfilter_dropdown.filters.SimpleDropdownFilter",
}

DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_CONSTS = {
}

IMPORT_MODULES = ['django_unfold_admin_listfilter_dropdown', 'django_unfold_admin_listfilter_dropdown.filters']
IMPORT_CHECK = r"(?<![\w.])(?:django_unfold_admin_listfilter_dropdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_HELP = [
    "# django_unfold_admin_list_filter_dropdown - مكتبة django_unfold_admin_listfilter_dropdown للغة APL",
]

_DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_unfold_admin_list_filter_dropdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_CONSTS:
        return DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_CONSTS[word]
    if word in DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_FUNCS:
        return DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_UNFOLD_ADMIN_LIST_FILTER_DROPDOWN_TOKEN.sub(_django_unfold_admin_list_filter_dropdown_replace, text)
