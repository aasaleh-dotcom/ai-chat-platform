# Local AI Chat Platform

تطبيق ويب متكامل للدردشة مع نماذج الذكاء الاصطناعي مفتوحة المصدر، مع واجهة تفاعلية حديثة وتصميم داكن متجاوب.

## 🎯 الميزات

- **واجهة دردشة تفاعلية** تشبه ChatGPT مع سجل محادثات كامل
- **دعم البث المباشر (Streaming)** للردود في الوقت الفعلي
- **إدارة جلسات متعددة** مع حفظ تاريخ المحادثات
- **تخصيص النموذج** (درجة الحرارة، الحد الأقصى للرموز، شخصية النظام)
- **تصميم داكن حديث** متجاوب مع جميع أحجام الشاشات
- **تشغيل محلي بالكامل** بدون الحاجة لخدمات خارجية
- **مفتوح المصدر بالكامل** تحت رخصة MIT

## 🏗️ البنية التقنية

```
ai-chat-platform/
├── app.py                 # تطبيق FastAPI الرئيسي
├── static/
│   └── index.html        # الواجهة الأمامية (HTML/CSS/JS)
├── requirements.txt      # مكتبات Python
├── .env                  # متغيرات البيئة
├── Dockerfile           # تكوين Docker
├── docker-compose.yml   # تكوين Docker Compose
└── chat_data.db         # قاعدة بيانات SQLite (يتم إنشاؤها تلقائياً)
```

### المكونات الرئيسية

| المكون | الوصف | الإصدار |
|--------|-------|---------|
| **Backend** | FastAPI | 0.104.1 |
| **Server** | Uvicorn | 0.24.0 |
| **Database** | SQLite | Built-in |
| **AI Model** | Ollama | Latest |
| **Frontend** | HTML/CSS/JavaScript | Vanilla |

## 📋 المتطلبات

### للتشغيل المحلي المباشر:
- Python 3.8+
- Ollama (للنماذج المفتوحة المصدر)

### للتشغيل عبر Docker:
- Docker
- Docker Compose

## 🚀 البدء السريع

### الطريقة 1: التشغيل المحلي المباشر

#### 1. تثبيت Ollama

قم بتحميل وتثبيت Ollama من [ollama.ai](https://ollama.ai)

```bash
# على macOS/Linux
curl https://ollama.ai/install.sh | sh

# على Windows
# قم بتحميل المثبت من الموقع الرسمي
```

#### 2. تشغيل نموذج Ollama

```bash
# تشغيل Ollama في الخلفية
ollama serve

# في نافذة طرفية أخرى، قم بتحميل نموذج
ollama pull mistral
# أو استخدم نماذج أخرى:
# ollama pull neural-chat
# ollama pull orca-mini
# ollama pull tinyllama
```

#### 3. تثبيت مكتبات Python

```bash
cd ai-chat-platform
pip install -r requirements.txt
```

#### 4. تشغيل التطبيق

```bash
python app.py
```

التطبيق سيكون متاحاً على: **http://localhost:8000**

### الطريقة 2: التشغيل عبر Docker Compose

```bash
cd ai-chat-platform
docker-compose up -d
```

هذا سيقوم بـ:
- تشغيل خادم Ollama على المنفذ 11434
- تشغيل تطبيق الويب على المنفذ 8000
- إنشاء حجم لحفظ بيانات Ollama

الوصول إلى التطبيق: **http://localhost:8000**

## 📖 دليل الاستخدام

### إنشاء محادثة جديدة

1. انقر على زر "+ محادثة جديدة" في الشريط الجانبي
2. ستظهر محادثة جديدة في القائمة
3. انقر عليها لاختيارها

### إرسال رسالة

1. اكتب رسالتك في مربع الإدخال
2. اضغط Enter أو انقر على زر الإرسال (📤)
3. سيتم عرض رد النموذج بشكل مباشر

### تخصيص إعدادات النموذج

1. انقر على زر الإعدادات (⚙️) في الزاوية العلوية اليسرى
2. اختر النموذج المطلوب
3. اضبط درجة الحرارة (Temperature):
   - قيم منخفضة (0.0-0.3): ردود أكثر تركيزاً وحتمية
   - قيم متوسطة (0.5-0.7): توازن بين الإبداع والدقة
   - قيم عالية (0.8-1.0): ردود أكثر إبداعاً وتنوعاً
4. اضبط الحد الأقصى للرموز (Max Tokens)
5. عدّل شخصية النظام (System Prompt) حسب الحاجة
6. انقر "حفظ"

### حذف محادثة

1. مرر الماوس على المحادثة في الشريط الجانبي
2. انقر على زر الحذف (🗑️)
3. أكد الحذف

## 🔧 متغيرات البيئة

يمكن تعديل ملف `.env` لتخصيص الإعدادات:

```bash
# عنوان Ollama API (افتراضي: localhost:11434)
OLLAMA_API_URL=http://localhost:11434

# عنوان الخادم (افتراضي: 0.0.0.0)
HOST=0.0.0.0

# منفذ الخادم (افتراضي: 8000)
PORT=8000

# مسار قاعدة البيانات (افتراضي: chat_data.db)
DATABASE_PATH=chat_data.db
```

## 📚 API Documentation

### Endpoints الرئيسية

#### الصحة والحالة

```
GET /api/health
```

يعيد حالة الخادم و Ollama والنماذج المتاحة.

**الرد:**
```json
{
  "status": "ok",
  "ollama_running": true,
  "available_models": ["mistral", "neural-chat"],
  "api_url": "http://localhost:11434"
}
```

#### إدارة المحادثات

```
POST /api/conversations
```

إنشاء محادثة جديدة.

**الرد:**
```json
{
  "id": 1,
  "title": "New Conversation",
  "description": null,
  "created_at": "2024-01-01T12:00:00"
}
```

---

```
GET /api/conversations
```

الحصول على جميع المحادثات.

**الرد:**
```json
[
  {
    "id": 1,
    "title": "محادثة حول البرمجة",
    "description": null,
    "created_at": "2024-01-01T12:00:00",
    "updated_at": "2024-01-01T12:30:00"
  }
]
```

---

```
GET /api/conversations/{conversation_id}
```

الحصول على محادثة محددة مع جميع رسائلها.

---

```
PUT /api/conversations/{conversation_id}
```

تحديث عنوان أو وصف المحادثة.

---

```
DELETE /api/conversations/{conversation_id}
```

حذف محادثة.

#### إدارة الرسائل

```
POST /api/conversations/{conversation_id}/messages
```

إرسال رسالة والحصول على رد مباشر (Streaming).

**الطلب:**
```json
{
  "conversation_id": 1,
  "message": "مرحباً، كيف حالك؟"
}
```

**الرد:** Server-Sent Events (SSE)
```
data: {"content": "مرحباً"}
data: {"content": "! كيفك"}
data: {"done": true}
```

---

```
GET /api/conversations/{conversation_id}/messages
```

الحصول على جميع رسائل محادثة.

#### إعدادات النموذج

```
GET /api/settings
```

الحصول على إعدادات النموذج الحالية.

**الرد:**
```json
{
  "id": 1,
  "model_name": "mistral",
  "temperature": 0.7,
  "max_tokens": 2048,
  "system_prompt": "You are a helpful AI assistant."
}
```

---

```
PUT /api/settings
```

تحديث إعدادات النموذج.

**الطلب:**
```json
{
  "model_name": "mistral",
  "temperature": 0.8,
  "max_tokens": 2048,
  "system_prompt": "أنت مساعد ذكاء اصطناعي مفيد."
}
```

## 🌐 النشر على الإنترنت

### نشر على Hugging Face Spaces

1. قم بإنشاء حساب على [Hugging Face](https://huggingface.co)
2. انقر على "New Space"
3. اختر Docker كخيار البيئة
4. قم برفع ملفات المشروع
5. اضبط المتغيرات البيئية المطلوبة
6. سيتم نشر التطبيق تلقائياً

### نشر على Replit

1. قم بإنشاء حساب على [Replit](https://replit.com)
2. انقر على "Create Repl"
3. اختر "Import from GitHub"
4. الصق رابط المستودع
5. قم بتشغيل المشروع

### نشر على خادم خاص

```bash
# 1. استنساخ المستودع
git clone https://github.com/yourusername/ai-chat-platform.git
cd ai-chat-platform

# 2. تثبيت المتطلبات
pip install -r requirements.txt

# 3. تشغيل مع Gunicorn (للإنتاج)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app

# 4. استخدام Nginx كـ Reverse Proxy
# قم بإعداد Nginx للإشارة إلى http://localhost:8000
```

## 🔒 الأمان والخصوصية

- **تشغيل محلي بالكامل**: جميع البيانات تبقى على جهازك
- **بدون تتبع**: لا توجد تحليلات أو تتبع للمستخدمين
- **مفتوح المصدر**: يمكنك مراجعة الكود بالكامل
- **لا توجد بيانات شخصية**: لا يتم جمع أي معلومات شخصية

## 🐛 استكشاف الأخطاء

### المشكلة: "Ollama is not running"

**الحل:**
```bash
# تأكد من تشغيل Ollama
ollama serve

# في نافذة أخرى، تحقق من الاتصال
curl http://localhost:11434/api/tags
```

### المشكلة: "Connection refused"

**الحل:**
- تأكد من أن الخادم يعمل على المنفذ 8000
- تحقق من جدار الحماية
- جرب الوصول من متصفح آخر

### المشكلة: الردود بطيئة جداً

**الحل:**
- استخدم نموذج أخف (TinyLlama بدلاً من Mistral)
- قلل الحد الأقصى للرموز (Max Tokens)
- استخدم GPU إذا كان متاحاً

### المشكلة: قاعدة البيانات تالفة

**الحل:**
```bash
# احذف قاعدة البيانات القديمة
rm chat_data.db

# سيتم إنشاء قاعدة جديدة تلقائياً عند التشغيل
python app.py
```

## 📦 النماذج المتاحة

| النموذج | الحجم | السرعة | الجودة | الموصى به |
|--------|------|-------|--------|----------|
| **Mistral** | 7B | متوسطة | عالية | ✅ نعم |
| **Neural Chat** | 7B | متوسطة | جيدة | ✅ نعم |
| **Orca Mini** | 3B | سريعة | متوسطة | للأجهزة الضعيفة |
| **TinyLlama** | 1.1B | سريعة جداً | أساسية | للأجهزة الضعيفة جداً |

### تحميل نموذج جديد

```bash
ollama pull <model-name>
```

### قائمة النماذج المتاحة

```bash
ollama list
```

## 🤝 المساهمة

نرحب بمساهماتك! يمكنك:
- الإبلاغ عن الأخطاء
- اقتراح ميزات جديدة
- تحسين الأداء
- ترجمة الواجهة

## 📄 الترخيص

هذا المشروع مرخص تحت رخصة MIT. انظر ملف LICENSE للتفاصيل.

## 🙏 شكر وتقدير

- [Ollama](https://ollama.ai) - لتوفير نماذج مفتوحة المصدر
- [FastAPI](https://fastapi.tiangolo.com) - لإطار العمل الرائع
- [Hugging Face](https://huggingface.co) - لنماذج الذكاء الاصطناعي

## 📞 التواصل والدعم

للأسئلة والدعم:
- افتح issue على GitHub
- راجع التوثيق
- تحقق من الأسئلة الشائعة

---

**ملاحظة:** هذا المشروع للأغراض البحثية والتعليمية. استخدمه بمسؤولية.
