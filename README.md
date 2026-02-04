# Ollama - Context-Aware LLM API

یک API مبتنی بر FastAPI که از مدل‌های زبانی بزرگ (LLM) محلی برای تولید پاسخ‌های هوشمندانه استفاده می‌کند. این سرویس به‌ویژه برای پاسخ‌گویی به نظرات کاربران تجارت الکترونیک بر اساس زمینه محصول طراحی شده است.

## ویژگی‌ها ✨
- استفاده از مدل Llama 2 (یا دیگر مدل‌های HuggingFace)
- API RESTful با FastAPI
- پشتیبانی فارسی (Farsi) کامل
- اجرا در محیط محلی یا Docker
- بارگذاری خودکار مدل هنگام راه‌اندازی سرویس

## نیازمندی‌ها 📋
- Python 3.8+
- GPU (توصیه می‌شود برای عملکرد بهتر)
- حداقل 16GB RAM (برای مدل Llama 2 7B)
- اتصال اینترنت برای بارگذاری مدل از HuggingFace

## نصب و اجرا 🚀

### 1. محیط محلی

```bash
# Clone کردن ریپو
git clone <your-repo-url>
cd Ollama

# ایجاد و فعال‌کردن virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# یا
venv\Scripts\activate  # Windows

# نصب وابستگی‌ها
pip install -r requirements.txt

# تنظیم متغیرهای محیطی
cp .env.example .env
# سپس .env را ویرایش کنید و مقادیر مورد نیاز را وارد کنید

# اجرای سرور
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

سرور در `http://localhost:8000` اجرا می‌شود.

### 2. Docker

```bash
# ساخت image
docker build -t ollama-api .

# اجرای container
docker run -p 8000:8000 --env-file .env ollama-api
```

## متغیرهای محیطی 🔧

لطفاً فایل `.env` را بر اساس `.env.example` ایجاد کنید:

| متغیر | شرح | مقدار پیش‌فرض |
|-------|-----|--------------|
| `FASTAPI_HOST` | آدرس میزبان سرور | `0.0.0.0` |
| `FASTAPI_PORT` | پورت سرور | `8000` |
| `LLAMA_MODEL_ID` | شناسه مدل در HuggingFace | `NousResearch/Llama-2-7b-chat-hf` |

## API Endpoints 📡

### POST `/api/v1/generate_response`

تولید پاسخ بر اساس متن محصول و کامنت کاربر.

**درخواست (Request):**
```json
{
  "product_context": "این محصول یک لپ‌تاپ با پردازنده قدرتمند است...",
  "user_comment": "آیا این لپ‌تاپ برای بازی‌های سنگین مناسب است؟"
}
```

**پاسخ (Response):**
```json
{
  "reply_text": "بر اساس مشخصات محصول، بله این لپ‌تاپ برای بازی‌های سنگین مناسب است..."
}
```

## تست‌ها 🧪

```bash
# اجرای تست‌ها
pytest test_main.py -v

# تست با coverage
pytest test_main.py --cov=.
```

## ساختار پروژه 📁

```
.
├── main.py                 # کد اصلی FastAPI
├── requirements.txt        # وابستگی‌های Python
├── Dockerfile             # تنظیم Docker
├── .gitignore            # فایل‌های مستثنی از git
├── .env.example          # نمونه متغیرهای محیطی
├── README.md             # این فایل
├── LICENSE               # لایسنس MIT
├── test_main.py          # تست‌های واحد
└── .github/
    └── workflows/
        └── ci.yml        # GitHub Actions CI/CD
```

## توجهات مهم ⚠️

1. **فایل `.env`**: هرگز فایل `.env` را به git commit نکنید. متغیرهای حساس را در environment variables ذخیره کنید.

2. **لایسنس مدل**: مدل Llama 2 تحت لایسنس خاص HuggingFace است. قبل از استفاده تجاری، شرایط لایسنس را مطالعه کنید.

3. **حافظه GPU**: برای مدل‌های بزرگ‌تر، ممکن است نیاز به GPU با حافظه بیشتر یا quantization داشته باشید.

4. **بهره‌وری**: برای محیط production، توصیه می‌شود از load balancer و caching استفاده کنید.

## مساهمه 🤝

برای بهتر شدن این پروژه می‌توانید:
1. مشکلات (Issues) را گزارش دهید
2. بهبودی‌ها را پیشنهاد دهید
3. Pull Request ارسال کنید

## لایسنس 📄

این پروژه تحت لایسنس MIT منتشر شده است. برای جزئیات بیشتر فایل `LICENSE` را ببینید.

---

**سوالات؟** GitHub Issues یا Discussions را باز کنید.
