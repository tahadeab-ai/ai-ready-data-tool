# AI Ready Data Tool

أداة بسيطة لمعالجة ملفات CSV وتجهيز البيانات للتحليل أو الاستخدام مع تطبيقات الذكاء الاصطناعي.

## المزايا

- قراءة ملفات CSV وتحليل بنيتها.
- معالجة القيم المفقودة وفق إعدادات قابلة للتخصيص.
- اختبارات تلقائية للوظائف الأساسية.
- إعدادات واضحة عبر ملف `config.yaml`.

## المتطلبات

- Python 3.10 أو أحدث.
- pip.

## التثبيت

```bash
git clone https://github.com/tahadeab-ai/ai-ready-data-tool.git
cd ai-ready-data-tool
python -m venv .venv
```

فعّل البيئة الافتراضية:

```bash
# Windows
.venv\\Scripts\\activate

# macOS / Linux
source .venv/bin/activate
```

ثم ثبّت الاعتماديات:

```bash
pip install -r requirements.txt
```

## الاستخدام

راجع `config.yaml` لتحديد إعدادات معالجة البيانات، ثم شغّل الأداة من نقطة الدخول الموجودة في المشروع.

مثال عام:

```bash
python -m src.main --help
```

> إذا كان اسم نقطة الدخول مختلفًا في نسختك المحلية، استخدم ملف التشغيل الموثق داخل المشروع.

## الاختبارات

```bash
python -m pytest -q
```

## هيكل المشروع

```text
ai-ready-data-tool/
├── src/             # منطق معالجة البيانات
├── tests/           # الاختبارات
├── config.yaml      # إعدادات المعالجة
├── requirements.txt # الاعتماديات
└── README.md
```

## المساهمة

1. أنشئ فرعًا جديدًا للميزة أو الإصلاح.
2. أضف اختبارًا مناسبًا.
3. شغّل الاختبارات قبل فتح Pull Request.
4. اشرح التغيير بوضوح في وصف الطلب.

## الترخيص

راجع ملف `LICENSE` لمعرفة شروط الاستخدام.
