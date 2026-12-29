Last updated: 2026-12-04

# مكتبة jsonfield للغة APL

مكتبة jsonfield للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonfield`.

## التثبيت

```
عمار مكتبة تحميل jsonfield
```

أو من داخل مشروعك:

```apl
استورد jsonfield
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonfield`، فلازم تكون متسطبة:

```
pip install jsonfield
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 20، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونفيلد_جسون_JSON_نص` | `jsonfield.json.JSONString` | دالة |
| `جسونفيلد_جسون_تشيكيد_لودس` | `jsonfield.json.checked_loads` | دالة |
| `جسونفيلد_فورمس_JSON_فيلد` | `jsonfield.forms.JSONField` | دالة |
| `جسونفيلد_فورمس_JSON_فيلد_إلى_بيثون` | `jsonfield.forms.JSONField.to_python` | دالة |
| `جسونفيلد_فورمس_JSON_فيلد_باوند_بيانات` | `jsonfield.forms.JSONField.bound_data` | دالة |
| `جسونفيلد_فورمس_JSON_فيلد_بريبار_قيمة` | `jsonfield.forms.JSONField.prepare_value` | دالة |
| `جسونفيلد_فورمس_ينفاليد_JSON_ينبوت` | `jsonfield.forms.InvalidJSONInput` | دالة |
| `جسونفيلد_فيلدس_JSON_حرف_فيلد` | `jsonfield.fields.JSONCharField` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد` | `jsonfield.fields.JSONField` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_فورمفيلد` | `jsonfield.fields.JSONField.formfield` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين` | `jsonfield.fields.JSONFieldMixin` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين_إلى_بيثون` | `jsonfield.fields.JSONFieldMixin.to_python` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين_جلب_افتراضي` | `jsonfield.fields.JSONFieldMixin.get_default` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين_جلب_بريب_قيمة` | `jsonfield.fields.JSONFieldMixin.get_prep_value` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين_ديكونستروكت` | `jsonfield.fields.JSONFieldMixin.deconstruct` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين_فروم_دب_قيمة` | `jsonfield.fields.JSONFieldMixin.from_db_value` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين_فورمفيلد` | `jsonfield.fields.JSONFieldMixin.formfield` | دالة |
| `جسونفيلد_فيلدس_JSON_فيلد_ميكسين_قيمة_إلى_نص` | `jsonfield.fields.JSONFieldMixin.value_to_string` | دالة |
| `جسونفيلد_ينكودير_JSON_ينكودير` | `jsonfield.encoder.JSONEncoder` | دالة |
| `جسونفيلد_ينكودير_JSON_ينكودير_افتراضي` | `jsonfield.encoder.JSONEncoder.default` | دالة |
| `جسونفيلد_فيلدس_ينفاليد_JSON_وارنينج` | `jsonfield.fields.INVALID_JSON_WARNING` | ثابت |
