# 🤖 Local AI Chat Platform

منصة دردشة ذكية مع نموذج TinyLlama مفتوح المصدر - بدون قيود!

## ✨ الميزات

- ✅ **نموذج مفتوح المصدر 100%** - TinyLlama (بدون قيود أخلاقية)
- ✅ **واجهة دردشة تفاعلية** - تشبه ChatGPT
- ✅ **كتابة أكواد برمجية** - Python, JavaScript, إلخ
- ✅ **إدارة جلسات متعددة** - محادثات غير محدودة
- ✅ **حفظ تلقائي** - جميع المحادثات تُحفظ
- ✅ **دعم البث المباشر** (Streaming)
- ✅ **تصميم داكن حديث** - متجاوب مع جميع الأحجام
- ✅ **دعم العربية** - واجهة عربية كاملة

## 🚀 البدء السريع (5 دقائق)

### المتطلبات:
- Python 3.8+
- Ollama (لتشغيل النموذج)

### الخطوات:

1. **استنساخ المستودع:**
```bash
git clone https://github.com/yourusername/ai-chat-platform.git
cd ai-chat-platform
```

2. **تثبيت المكتبات:**
```bash
pip install -r requirements.txt
```

3. **تشغيل Ollama:**
```bash
ollama serve
```

4. **تشغيل التطبيق (في نافذة أخرى):**
```bash
python3 app.py
```

5. **افتح المتصفح:**
```
http://localhost:8000
```

## 📦 النشر الدائم

### خيار 1: Hugging Face Spaces (مجاني)
1. اذهب إلى https://huggingface.co/spaces
2. اختر "Create new Space"
3. اختر Docker
4. اختر "Duplicate this Space"
5. اتبع التعليمات

### خيار 2: Railway (سهل وسريع)
1. اذهب إلى https://railway.app
2. اختر "New Project"
3. اختر "Deploy from GitHub"
4. اختر المستودع
5. انتظر النشر

### خيار 3: Replit (الأسهل)
1. اذهب إلى https://replit.com
2. اختر "Import from GitHub"
3. الصق رابط المستودع
4. اضغط Run

## 📁 هيكل المشروع

```
ai-chat-platform/
├── app.py                 # التطبيق الرئيسي
├── static/
│   └── index.html        # الواجهة الأمامية
├── requirements.txt      # المكتبات المطلوبة
├── Dockerfile            # لتشغيل عبر Docker
├── docker-compose.yml    # تكوين Docker Compose
└── README.md             # التوثيق
```

## 🔧 الإعدادات

يمكنك تغيير إعدادات النموذج من الواجهة:
- **درجة الحرارة** (Temperature): 0.0 - 1.0
- **عدد الرموز** (Max Tokens): حد أقصى للرد
- **نص النظام** (System Prompt): تعليمات النموذج

## 📝 API Endpoints

```
GET  /api/health                              # فحص صحة الخادم
POST /api/conversations                       # إنشاء محادثة جديدة
GET  /api/conversations                       # الحصول على المحادثات
GET  /api/conversations/{id}                  # محادثة محددة
POST /api/conversations/{id}/messages         # إرسال رسالة
GET  /api/conversations/{id}/messages         # الحصول على الرسائل
GET  /api/settings                            # الإعدادات
PUT  /api/settings                            # تحديث الإعدادات
```

## 🐳 التشغيل عبر Docker

```bash
docker-compose up
```

ثم افتح: http://localhost:8000

## 📚 التوثيق الكامل

اقرأ `README.md` للتوثيق الشامل.

## 📜 الرخصة

MIT License - استخدم بحرية!

## 🤝 المساهمة

نرحب بالمساهمات! يرجى فتح Issue أو Pull Request.

## 📧 التواصل

للأسئلة والاستفسارات، يرجى فتح Issue.

---

**استمتع بمنصتك الخاصة للدردشة مع الذكاء الاصطناعي!** 🎉
