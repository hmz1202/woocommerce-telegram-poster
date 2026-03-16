import requests
import re
import time
import json
from requests.auth import HTTPBasicAuth
try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None

# تنظیمات API ووکامرس
woocommerce_url = "https://YOURSITE/wp-json/wc/v3/"
consumer_key = "Enter C_KEY"
consumer_secret = "Enter C_SECRET"

# تنظیمات بات تلگرام
telegram_bot_token = "Enter your telegram bot token"
telegram_channel_id = "Enter your telegram channel id"

# تابع برای فرمت قیمت با نقطه جداکننده (مثل 3.500.000)
def format_price(price):
    if not price:
        return "ناموجود"
    return '{:,.0f}'.format(float(price)).replace(',', '.')

# تابع برای پاکسازی تگ‌های HTML از توضیحات
def clean_html(text):
    if BeautifulSoup:
        soup = BeautifulSoup(text, "html.parser")
        clean_text = soup.get_text(separator=" ").strip()  # تغییر: separator به newline برای حفظ خطوط
    else:
        clean_text = re.sub(r'<[^>]+>', '', text).strip()
    return clean_text

# تابع برای گرفتن اطلاعات محصول از ووکامرس بر اساس ID
def get_product_info(product_id):
    endpoint = f"{woocommerce_url}products/{product_id}"
    auth = HTTPBasicAuth(consumer_key, consumer_secret)
    try:
        response = requests.get(endpoint, auth=auth)
        response.raise_for_status()
        product = response.json()
        image_urls = [img["src"] for img in product.get("images", []) if "src" in img]
        return {
            "name": product["name"],
            "short_description": product["short_description"] if product["short_description"] else "بدون توضیحات کوتاه",
            "regular_price": product.get("regular_price", ""),
            "sale_price": product.get("sale_price", ""),
            "image_urls": image_urls,
            "permalink": product["permalink"]
        }
    except requests.exceptions.RequestException as e:
        print(f"خطا در گرفتن اطلاعات محصول {product_id}: {e}")
    return None

# تابع برای ارسال پست به تلگرام
def post_to_telegram(name, short_description, regular_price, sale_price, image_urls, permalink):
    cleaned_short_description = clean_html(short_description)
    formatted_regular = format_price(regular_price)
    sale_line = ""
    if sale_price and float(sale_price) > 0 and float(sale_price) < float(regular_price):
        formatted_sale = format_price(sale_price)
        percent = int(((float(regular_price) - float(sale_price)) / float(regular_price)) * 100)
        sale_line = f"🔥🔥🔥 {percent} ٪ تخفیف {formatted_sale}  تومان"

    caption = f"""✅ {name}

{cleaned_short_description}

🔘قيمت {formatted_regular} تومان

{sale_line}

❌تعداد : تماس


ارسال به سراسر کشور🚚

♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️

📱 091211111111

📱 091211111111

☎️ 02111111111

خرید از سایت👇🏻👇🏻👇🏻

🖥 <a href='{permalink}'>خرید از سایت</a>

♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️♦️

🥇فروشگاه نام فروشگاه 👈🏻 @channel address"""

    try:
        if len(image_urls) == 1:
            telegram_url = f"https://api.telegram.org/bot{telegram_bot_token}/sendPhoto"
            params = {
                "chat_id": telegram_channel_id,
                "photo": image_urls[0],
                "caption": caption,
                "parse_mode": "HTML"
            }
            response = requests.post(telegram_url, params=params)
        elif len(image_urls) > 1:
            telegram_url = f"https://api.telegram.org/bot{telegram_bot_token}/sendMediaGroup"
            media = [{"type": "photo", "media": url} for url in image_urls]
            media[0]["caption"] = caption
            media[0]["parse_mode"] = "HTML"
            params = {
                "chat_id": telegram_channel_id,
                "media": json.dumps(media)
            }
            response = requests.post(telegram_url, params=params)
        else:
            print(f"محصول {name} تصویر ندارد و پست نمی‌شود.")
            return

        response.raise_for_status()
        print(f"پست برای {name} با موفقیت به تلگرام ارسال شد!")
    except requests.exceptions.RequestException as e:
        print(f"خطا در ارسال به تلگرام برای {name}: {e}")

# خوندن فایل محصولات و پردازش
try:
    with open("products.txt", "r", encoding="utf-8") as file:
        product_ids = file.readlines()
except FileNotFoundError:
    print("فایل products.txt پیدا نشد!")
    product_ids = []

for line in product_ids:
    product_id_str = line.strip()
    if product_id_str:
        try:
            product_id = int(product_id_str)
            product_info = get_product_info(product_id)
            if product_info and product_info["regular_price"] and float(product_info["regular_price"]) > 0 and product_info["image_urls"]:
                post_to_telegram(
                    product_info["name"],
                    product_info["short_description"],
                    product_info["regular_price"],
                    product_info["sale_price"],
                    product_info["image_urls"],
                    product_info["permalink"]
                )
                time.sleep(5)  # delay بین پست‌ها
            else:
                print(f"محصول {product_id} پیدا نشد، قیمت ندارد یا تصویر ندارد.")
        except ValueError:
            print(f"خطا: {product_id_str} یک ID معتبر نیست.")
