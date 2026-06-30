# 🚀 دليل البدء السريع

## ابدأ في 5 دقائق فقط!

### المتطلبات الأساسية
- **Python 3.8+** (تحقق: `python --version`)
- **Ollama** (تحميل من [ollama.ai](https://ollama.ai))

---

## الخطوة 1️⃣: تثبيت Ollama وتحميل نموذج

```bash
# 1. قم بتحميل Ollama من ollama.ai وثبته

# 2. افتح نافذة طرفية جديدة وشغل Ollama
ollama serve

# 3. في نافذة طرفية أخرى، حمّل نموذج (اختر واحداً)
ollama pull mistral          # الموصى به (7B)
# أو
ollama pull neural-chat      # بديل جيد (7B)
ollama pull tinyllama        # للأجهزة الضعيفة (1.1B)
```

---

## الخطوة 2️⃣: تشغيل التطبيق

### على Linux/macOS:
```bash
cd ai-chat-platform
chmod +x start.sh
./start.sh
```

### على Windows:
```bash
cd ai-chat-platform
start.bat
```

### أو يدوياً:
```bash
cd ai-chat-platform
pip install -r requirements.txt
python app.py
```

---

## الخطوة 3️⃣: الوصول إلى التطبيق

افتح متصفحك وانتقل إلى:

```
http://localhost:8000
```

---

## ✨ الميزات الأساسية

### إنشاء محادثة جديدة
1. انقر على "+ محادثة جديدة" في الشريط الجانبي
2. ستظهر محادثة جديدة في القائمة

### إرسال رسالة
1. اكتب رسالتك في مربع الإدخال
2. اضغط **Enter** أو انقر على 📤
3. انتظر الرد من النموذج

### تخصيص الإعدادات
1. انقر على ⚙️ (الإعدادات)
2. اختر النموذج والإعدادات المطلوبة
3. انقر "حفظ"

---

## 🔧 استكشاف المشاكل

### ❌ "Ollama is not running"
```bash
# تأكد من تشغيل Ollama
ollama serve
```

### ❌ "Connection refused"
- تحقق من أن الخادم يعمل على http://localhost:8000
- جرب متصفح مختلف

### ❌ الردود بطيئة جداً
- استخدم نموذج أخف (TinyLlama)
- قلل الحد الأقصى للرموز (Max Tokens)

---

## 📚 الخطوات التالية

- اقرأ [README.md](README.md) للتوثيق الكامل
- اقرأ [SETUP.md](SETUP.md) للتثبيت المتقدم
- اقرأ [DEPLOYMENT.md](DEPLOYMENT.md) للنشر على الإنترنت

---

## 🐳 التشغيل عبر Docker (اختياري)

```bash
# تثبيت Docker أولاً
# ثم:
docker-compose up -d

# الوصول إلى التطبيق
# http://localhost:8000

# إيقاف التطبيق
docker-compose down
```

---

**هذا كل شيء! استمتع بالتطبيق! 🎉**
