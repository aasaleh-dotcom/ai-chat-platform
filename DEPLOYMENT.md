# دليل النشر على المنصات السحابية

هذا الدليل يشرح كيفية نشر تطبيق Local AI Chat Platform على منصات سحابية مختلفة.

---

## 🚀 نشر على Hugging Face Spaces

### المتطلبات
- حساب على [Hugging Face](https://huggingface.co)
- معرفة أساسية بـ Git

### الخطوات

#### 1. إنشاء Space جديد

1. انتقل إلى https://huggingface.co/spaces
2. انقر على "Create new Space"
3. اختر:
   - **Space name**: `ai-chat-platform`
   - **License**: `MIT`
   - **Space SDK**: `Docker`
4. انقر "Create Space"

#### 2. استنساخ المستودع

```bash
# استنساخ Space الجديد
git clone https://huggingface.co/spaces/yourusername/ai-chat-platform
cd ai-chat-platform

# إضافة ملفات المشروع
cp -r /path/to/ai-chat-platform/* .
```

#### 3. إضافة ملف Dockerfile

تأكد من وجود `Dockerfile` في الجذر:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# تحميل Ollama
RUN curl https://ollama.ai/install.sh | sh

COPY . .

EXPOSE 7860

# تشغيل Ollama وتحميل النموذج
RUN ollama pull mistral &

# تشغيل التطبيق
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "7860"]
```

#### 4. تحديث متغيرات البيئة

أضف ملف `.env`:

```bash
OLLAMA_API_URL=http://localhost:11434
HOST=0.0.0.0
PORT=7860
```

#### 5. رفع الملفات

```bash
git add .
git commit -m "Initial commit: AI Chat Platform"
git push
```

سيتم نشر التطبيق تلقائياً على:
```
https://huggingface.co/spaces/yourusername/ai-chat-platform
```

### ملاحظات مهمة

- Hugging Face Spaces توفر 16GB RAM و CPU مشترك
- قد تحتاج إلى استخدام نموذج أخف (TinyLlama) للأداء الأفضل
- المساحة المتاحة محدودة، قد تحتاج إلى حذف بيانات قديمة

---

## 🚀 نشر على Replit

### المتطلبات
- حساب على [Replit](https://replit.com)
- معرفة أساسية بـ Git

### الخطوات

#### 1. إنشاء Repl جديد

1. انتقل إلى https://replit.com
2. انقر على "Create Repl"
3. اختر:
   - **Template**: `Python`
   - **Title**: `ai-chat-platform`
4. انقر "Create Repl"

#### 2. استنساخ المشروع

في terminal Replit:

```bash
git clone https://github.com/yourusername/ai-chat-platform.git
cd ai-chat-platform
```

#### 3. تثبيت المكتبات

```bash
pip install -r requirements.txt
```

#### 4. تشغيل التطبيق

```bash
python app.py
```

#### 5. الوصول إلى التطبيق

Replit سيوفر رابط عام للتطبيق، مثل:
```
https://ai-chat-platform.yourusername.repl.co
```

### ملاحظات مهمة

- Replit توفر موارد محدودة
- قد تحتاج إلى استخدام نموذج أخف
- التطبيق قد يتوقف بعد فترة عدم استخدام

---

## 🚀 نشر على Railway

### المتطلبات
- حساب على [Railway](https://railway.app)
- معرفة أساسية بـ Git

### الخطوات

#### 1. ربط مستودع GitHub

1. انتقل إلى https://railway.app
2. انقر على "New Project"
3. اختر "Deploy from GitHub"
4. اختر مستودع المشروع

#### 2. إضافة متغيرات البيئة

في لوحة التحكم:

1. انتقل إلى "Variables"
2. أضف:
   ```
   OLLAMA_API_URL=http://localhost:11434
   PORT=8000
   ```

#### 3. تشغيل التطبيق

Railway سيكتشف `requirements.txt` و `Dockerfile` تلقائياً.

التطبيق سيكون متاحاً على:
```
https://your-app.railway.app
```

---

## 🚀 نشر على DigitalOcean App Platform

### المتطلبات
- حساب على [DigitalOcean](https://digitalocean.com)
- بطاقة ائتمان

### الخطوات

#### 1. إنشاء App جديد

1. انتقل إلى DigitalOcean Dashboard
2. انقر على "Apps" ثم "Create App"
3. اختر "GitHub" وربط مستودعك

#### 2. إعداد الخدمة

1. اختر:
   - **Source**: GitHub repository
   - **Build command**: `pip install -r requirements.txt`
   - **Run command**: `python app.py`

2. أضف متغيرات البيئة:
   ```
   OLLAMA_API_URL=http://localhost:11434
   PORT=8080
   ```

#### 3. النشر

انقر على "Deploy" وانتظر انتهاء العملية.

التطبيق سيكون متاحاً على:
```
https://your-app.ondigitalocean.app
```

---

## 🚀 نشر على خادم خاص (VPS)

### المتطلبات
- خادم VPS (DigitalOcean, Linode, AWS, إلخ)
- SSH access
- Ubuntu 20.04 أو أحدث

### الخطوات

#### 1. الاتصال بالخادم

```bash
ssh root@your-server-ip
```

#### 2. تحديث النظام

```bash
apt update && apt upgrade -y
```

#### 3. تثبيت المتطلبات

```bash
# تثبيت Python
apt install -y python3 python3-pip python3-venv

# تثبيت Git
apt install -y git

# تثبيت Docker (اختياري)
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# تثبيت Ollama
curl https://ollama.ai/install.sh | sh
```

#### 4. استنساخ المشروع

```bash
cd /opt
git clone https://github.com/yourusername/ai-chat-platform.git
cd ai-chat-platform
```

#### 5. إعداد بيئة افتراضية

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 6. تشغيل Ollama

```bash
# في نافذة tmux أو screen
tmux new-session -d -s ollama "ollama serve"

# أو
screen -S ollama -d -m ollama serve
```

#### 7. تشغيل التطبيق مع Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

#### 8. إعداد Nginx كـ Reverse Proxy

```bash
# تثبيت Nginx
apt install -y nginx

# إنشاء ملف الإعداد
cat > /etc/nginx/sites-available/ai-chat << 'EOF'
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
EOF

# تفعيل الموقع
ln -s /etc/nginx/sites-available/ai-chat /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

#### 9. إعداد SSL (Let's Encrypt)

```bash
apt install -y certbot python3-certbot-nginx
certbot --nginx -d your-domain.com
```

#### 10. إعداد Systemd Service

```bash
cat > /etc/systemd/system/ai-chat.service << 'EOF'
[Unit]
Description=AI Chat Platform
After=network.target

[Service]
Type=notify
User=root
WorkingDirectory=/opt/ai-chat-platform
Environment="PATH=/opt/ai-chat-platform/venv/bin"
ExecStart=/opt/ai-chat-platform/venv/bin/gunicorn -w 4 -b 0.0.0.0:8000 app:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# تفعيل الخدمة
systemctl daemon-reload
systemctl enable ai-chat
systemctl start ai-chat
```

---

## 🚀 نشر مع Docker Compose على خادم

### الخطوات

#### 1. تثبيت Docker و Docker Compose

```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

apt install -y docker-compose
```

#### 2. استنساخ المشروع

```bash
cd /opt
git clone https://github.com/yourusername/ai-chat-platform.git
cd ai-chat-platform
```

#### 3. تشغيل التطبيق

```bash
docker-compose up -d
```

#### 4. التحقق من الحالة

```bash
docker-compose ps
docker-compose logs -f
```

#### 5. إيقاف التطبيق

```bash
docker-compose down
```

---

## 📊 مقارنة المنصات

| المنصة | السعر | الموارد | سهولة الاستخدام | الدعم |
|--------|------|--------|-----------------|-------|
| **Hugging Face Spaces** | مجاني | محدود | عالية | جيد |
| **Replit** | مجاني/مدفوع | محدود | عالية | جيد |
| **Railway** | مدفوع | متوسط | عالية | جيد |
| **DigitalOcean** | مدفوع | جيد | متوسطة | ممتاز |
| **VPS خاص** | مدفوع | كامل | منخفضة | يعتمد |

---

## 🔒 نصائح الأمان

### قبل النشر

1. **تغيير كلمات المرور الافتراضية**
   ```bash
   # تعديل .env
   ADMIN_PASSWORD=your-secure-password
   ```

2. **تفعيل HTTPS**
   ```bash
   # استخدام Let's Encrypt
   certbot --nginx -d your-domain.com
   ```

3. **إضافة مصادقة**
   ```python
   # في app.py
   from fastapi.security import HTTPBearer
   security = HTTPBearer()
   ```

4. **تحديد معدل الطلبات**
   ```bash
   pip install slowapi
   ```

5. **تفعيل جدار الحماية**
   ```bash
   ufw allow 22/tcp
   ufw allow 80/tcp
   ufw allow 443/tcp
   ufw enable
   ```

### بعد النشر

1. **مراقبة السجلات**
   ```bash
   docker-compose logs -f
   ```

2. **عمل نسخ احتياطية منتظمة**
   ```bash
   # نسخ قاعدة البيانات
   cp chat_data.db chat_data.db.backup
   ```

3. **تحديث المكتبات**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

4. **مراقبة الأداء**
   - استخدم أدوات المراقبة (Prometheus, Grafana)
   - راقب استخدام الموارد

---

## 🔧 استكشاف مشاكل النشر

### المشكلة: "Connection refused"

**الحل:**
- تحقق من أن الخادم يعمل
- تحقق من جدار الحماية
- تحقق من المنفذ الصحيح

### المشكلة: "Timeout"

**الحل:**
- زيادة timeout في Nginx
- تقليل عدد الطلبات المتزامنة
- استخدام نموذج أخف

### المشكلة: "Out of memory"

**الحل:**
- استخدم نموذج أخف
- قلل الحد الأقصى للرموز
- أضف swap memory

---

## 📞 الدعم والمساعدة

للمساعدة في النشر:
- اقرأ التوثيق الرسمية للمنصة
- ابحث عن الحل في GitHub Issues
- اطلب المساعدة في المنتديات

---

**آخر تحديث:** يناير 2024
