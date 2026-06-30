# دليل التثبيت والإعداد

## المتطلبات الأساسية

### نظام التشغيل
- **Windows 10/11** (مع WSL2 اختياري)
- **macOS** (10.14+)
- **Linux** (أي توزيعة حديثة)

### المتطلبات البرمجية

#### الطريقة 1: التشغيل المباشر
- **Python 3.8 أو أحدث**
- **Ollama** (للنماذج المفتوحة المصدر)

#### الطريقة 2: Docker
- **Docker Desktop** أو **Docker Engine**
- **Docker Compose**

---

## التثبيت والإعداد

### الخطوة 1: تحميل المشروع

```bash
# استنساخ المستودع
git clone https://github.com/yourusername/ai-chat-platform.git
cd ai-chat-platform

# أو تحميل الملفات مباشرة
# قم بتحميل ملفات المشروع من GitHub
```

### الخطوة 2: تثبيت Ollama

#### على Windows

1. قم بتحميل Ollama من [ollama.ai](https://ollama.ai)
2. قم بتشغيل المثبت (.exe)
3. اتبع خطوات التثبيت
4. سيتم إضافة Ollama إلى متغيرات البيئة تلقائياً

#### على macOS

```bash
# باستخدام Homebrew
brew install ollama

# أو تحميل المثبت من ollama.ai
```

#### على Linux

```bash
# Ubuntu/Debian
curl https://ollama.ai/install.sh | sh

# Fedora/RHEL
sudo dnf install ollama

# Arch
yay -S ollama
```

### الخطوة 3: تشغيل Ollama

```bash
# تشغيل خادم Ollama
ollama serve

# سيظهر:
# Listening on 127.0.0.1:11434
```

### الخطوة 4: تحميل نموذج

في نافذة طرفية جديدة:

```bash
# تحميل نموذج Mistral (الموصى به)
ollama pull mistral

# أو نماذج أخرى:
ollama pull neural-chat
ollama pull orca-mini
ollama pull tinyllama
```

سيستغرق التحميل بعض الوقت حسب سرعة الإنترنت وحجم النموذج.

### الخطوة 5: تثبيت مكتبات Python

#### باستخدام pip

```bash
# التأكد من أن Python مثبت
python --version
# أو
python3 --version

# تثبيت المكتبات
pip install -r requirements.txt
# أو
pip3 install -r requirements.txt
```

#### باستخدام Virtual Environment (موصى به)

```bash
# إنشاء بيئة افتراضية
python -m venv venv

# تفعيل البيئة الافتراضية
# على Windows:
venv\Scripts\activate
# على macOS/Linux:
source venv/bin/activate

# تثبيت المكتبات
pip install -r requirements.txt
```

### الخطوة 6: تشغيل التطبيق

```bash
# تأكد من أن Ollama يعمل في نافذة أخرى

# تشغيل التطبيق
python app.py

# سيظهر:
# INFO:     Uvicorn running on http://0.0.0.0:8000
```

### الخطوة 7: الوصول إلى التطبيق

افتح متصفحك وانتقل إلى:

```
http://localhost:8000
```

---

## التشغيل عبر Docker

### المتطلبات

- Docker Desktop أو Docker Engine
- Docker Compose

### الخطوات

```bash
# 1. الانتقال إلى مجلد المشروع
cd ai-chat-platform

# 2. بناء وتشغيل الحاويات
docker-compose up -d

# 3. التحقق من حالة الحاويات
docker-compose ps

# 4. عرض السجلات
docker-compose logs -f

# 5. الوصول إلى التطبيق
# http://localhost:8000

# 6. إيقاف التطبيق
docker-compose down

# 7. حذف البيانات (اختياري)
docker-compose down -v
```

### تحميل نموذج جديد عبر Docker

```bash
# الدخول إلى حاوية Ollama
docker exec -it ollama-server ollama pull mistral

# أو استخدام الأمر مباشرة
docker exec ollama-server ollama pull neural-chat
```

---

## التحقق من التثبيت

### التحقق من Ollama

```bash
# التحقق من تشغيل Ollama
curl http://localhost:11434/api/tags

# يجب أن يظهر:
# {"models":[{"name":"mistral:latest",...}]}
```

### التحقق من التطبيق

```bash
# التحقق من صحة API
curl http://localhost:8000/api/health

# يجب أن يظهر:
# {"status":"ok","ollama_running":true,"available_models":["mistral"],...}
```

### اختبار الواجهة

1. افتح http://localhost:8000 في المتصفح
2. انقر على "+ محادثة جديدة"
3. اكتب رسالة واختبرها

---

## استكشاف المشاكل الشائعة

### المشكلة: "ModuleNotFoundError: No module named 'fastapi'"

**الحل:**
```bash
# تأكد من تثبيت المكتبات
pip install -r requirements.txt

# أو إذا كنت تستخدم بيئة افتراضية
source venv/bin/activate  # على macOS/Linux
pip install -r requirements.txt
```

### المشكلة: "Connection refused" عند الاتصال بـ Ollama

**الحل:**
```bash
# تأكد من تشغيل Ollama
ollama serve

# تحقق من المنفذ
netstat -an | grep 11434  # على Linux/macOS
netstat -ano | findstr 11434  # على Windows
```

### المشكلة: "Address already in use"

**الحل:**
```bash
# البحث عن العملية التي تستخدم المنفذ 8000
lsof -i :8000  # على macOS/Linux
netstat -ano | findstr 8000  # على Windows

# إيقاف العملية
kill -9 <PID>  # على macOS/Linux
taskkill /PID <PID> /F  # على Windows

# أو استخدام منفذ مختلف
python app.py --port 8001
```

### المشكلة: الردود بطيئة جداً

**الحل:**
- استخدم نموذج أخف (TinyLlama)
- قلل الحد الأقصى للرموز
- استخدم GPU إذا كان متاحاً

### المشكلة: قاعدة البيانات تالفة

**الحل:**
```bash
# حذف قاعدة البيانات القديمة
rm chat_data.db

# إعادة تشغيل التطبيق
python app.py
```

---

## الإعدادات المتقدمة

### استخدام GPU

#### NVIDIA CUDA

```bash
# تثبيت CUDA Toolkit
# https://developer.nvidia.com/cuda-downloads

# تشغيل Ollama مع GPU
CUDA_VISIBLE_DEVICES=0 ollama serve
```

#### AMD ROCm

```bash
# تثبيت ROCm
# https://rocmdocs.amd.com/

# تشغيل Ollama مع GPU
HSA_OVERRIDE_GFX_VERSION=gfx90a ollama serve
```

### تغيير المنفذ

```bash
# تعديل ملف .env
PORT=9000

# أو تشغيل مع متغير بيئة
PORT=9000 python app.py
```

### تغيير عنوان Ollama

```bash
# تعديل ملف .env
OLLAMA_API_URL=http://remote-server:11434

# أو متغير بيئة
OLLAMA_API_URL=http://192.168.1.100:11434 python app.py
```

---

## النسخ الاحتياطية والاستعادة

### عمل نسخة احتياطية من البيانات

```bash
# نسخ قاعدة البيانات
cp chat_data.db chat_data.db.backup

# أو باستخدام tar
tar -czf chat_backup.tar.gz chat_data.db
```

### استعادة البيانات

```bash
# استعادة من نسخة احتياطية
cp chat_data.db.backup chat_data.db

# أو من tar
tar -xzf chat_backup.tar.gz
```

---

## التحديثات والصيانة

### تحديث المكتبات

```bash
# تحديث جميع المكتبات
pip install --upgrade -r requirements.txt

# أو تحديث مكتبة معينة
pip install --upgrade fastapi
```

### تحديث Ollama

```bash
# على macOS
brew upgrade ollama

# على Linux
curl https://ollama.ai/install.sh | sh

# على Windows
# قم بتحميل أحدث إصدار من ollama.ai
```

### تنظيف الملفات المؤقتة

```bash
# حذف ملفات Python المؤقتة
find . -type d -name __pycache__ -exec rm -r {} +
find . -type f -name "*.pyc" -delete

# حذف ملفات Docker المؤقتة
docker system prune -a
```

---

## الخطوات التالية

بعد التثبيت الناجح:

1. **اقرأ دليل الاستخدام** في README.md
2. **استكشف الميزات** - جرب الإعدادات المختلفة
3. **اقرأ التوثيق** - فهم API والعمليات
4. **ساهم في المشروع** - أرسل تحسينات أو ميزات جديدة

---

## الدعم والمساعدة

إذا واجهت مشاكل:

1. تحقق من **استكشاف المشاكل الشائعة** أعلاه
2. ابحث عن الحل في **GitHub Issues**
3. اطلب المساعدة في **المنتديات**
4. اتصل بـ **الدعم الفني**

---

**آخر تحديث:** يناير 2024
