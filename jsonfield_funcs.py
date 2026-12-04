"""مولّد تلقائياً — مكتبة jsonfield لـ APL.

مكتبة jsonfield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonfield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONFIELD_FUNCS = {
    "جسونفيلد_جسون_JSON_نص": "jsonfield.json.JSONString",
    "جسونفيلد_جسون_تشيكيد_لودس": "jsonfield.json.checked_loads",
    "جسونفيلد_فورمس_JSON_فيلد": "jsonfield.forms.JSONField",
    "جسونفيلد_فورمس_JSON_فيلد_إلى_بيثون": "jsonfield.forms.JSONField.to_python",
    "جسونفيلد_فورمس_JSON_فيلد_باوند_بيانات": "jsonfield.forms.JSONField.bound_data",
    "جسونفيلد_فورمس_JSON_فيلد_بريبار_قيمة": "jsonfield.forms.JSONField.prepare_value",
    "جسونفيلد_فورمس_ينفاليد_JSON_ينبوت": "jsonfield.forms.InvalidJSONInput",
    "جسونفيلد_فيلدس_JSON_حرف_فيلد": "jsonfield.fields.JSONCharField",
    "جسونفيلد_فيلدس_JSON_فيلد": "jsonfield.fields.JSONField",
    "جسونفيلد_فيلدس_JSON_فيلد_فورمفيلد": "jsonfield.fields.JSONField.formfield",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين": "jsonfield.fields.JSONFieldMixin",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين_إلى_بيثون": "jsonfield.fields.JSONFieldMixin.to_python",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين_جلب_افتراضي": "jsonfield.fields.JSONFieldMixin.get_default",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين_جلب_بريب_قيمة": "jsonfield.fields.JSONFieldMixin.get_prep_value",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين_ديكونستروكت": "jsonfield.fields.JSONFieldMixin.deconstruct",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين_فروم_دب_قيمة": "jsonfield.fields.JSONFieldMixin.from_db_value",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين_فورمفيلد": "jsonfield.fields.JSONFieldMixin.formfield",
    "جسونفيلد_فيلدس_JSON_فيلد_ميكسين_قيمة_إلى_نص": "jsonfield.fields.JSONFieldMixin.value_to_string",
    "جسونفيلد_ينكودير_JSON_ينكودير": "jsonfield.encoder.JSONEncoder",
    "جسونفيلد_ينكودير_JSON_ينكودير_افتراضي": "jsonfield.encoder.JSONEncoder.default",
}

JSONFIELD_CONSTS = {
    "جسونفيلد_فيلدس_ينفاليد_JSON_وارنينج": "jsonfield.fields.INVALID_JSON_WARNING",
}

IMPORT_MODULES = ['jsonfield', 'jsonfield.encoder', 'jsonfield.fields', 'jsonfield.forms', 'jsonfield.json']
IMPORT_CHECK = r"(?<![\w.])(?:jsonfield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONFIELD_HELP = [
    "# jsonfield - مكتبة jsonfield للغة APL",
]

_JSONFIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonfield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONFIELD_CONSTS:
        return JSONFIELD_CONSTS[word]
    if word in JSONFIELD_FUNCS:
        return JSONFIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONFIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONFIELD_TOKEN.sub(_jsonfield_replace, text)
