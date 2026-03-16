[English](README.md) | [فارسی](README-fa.md)
# WooCommerce Telegram Poster

A simple, lightweight Python script that automatically posts WooCommerce products to a Telegram channel or group.

It reads product IDs from a text file, fetches product details using the WooCommerce REST API, formats them nicely (with discount percentage if applicable), and sends them as photo/posts with multiple images support (using sendPhoto or sendMediaGroup).

Perfect for small/medium online shops that want to quickly share their catalog on Telegram without complex plugins.

## Features

- Fetches product data from WooCommerce REST API (v3)
- Supports single & multiple product images
- Calculates and shows discount percentage (if on sale)
- Beautiful Persian/RTL formatting for price and caption
- Cleans HTML from short descriptions
- Delay between posts to avoid Telegram flood limits
- Skips products without price or images
- Easy configuration (just edit variables at the top)

## Requirements

- Python 3.6+
- `requests`
- `beautifulsoup4` (optional – for better HTML cleaning)

```bash
pip install requests beautifulsoup4
```
# Setup

## 1.Create a Telegram Bot
  Talk to @BotFather
  Get your bot token

## 2.Get WooCommerce API Keys
  Go to WordPress → WooCommerce → Settings → Advanced → REST API
  Create keys with Read permission
  Copy Consumer Key and Consumer Secret

## 3.Configure the script
  Open the script and replace these lines:

```
woocommerce_url    = "https://your-site.com/wp-json/wc/v3/"
consumer_key       = "ck_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
consumer_secret    = "cs_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

telegram_bot_token = "123456789:AAFxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
telegram_channel_id = "@yourchannelusername"   # or -1001234567890 for supergroup/channel
```
## 4.Prepare product IDs
  Create a file named products.txt in the same folder and put one product ID per line:
```
125
378
901
4567
```
## 5.Run the script
```python
python woocommerce_telegram_poster.py
```

# Important Notes

Use a channel or supergroup (not normal group) for best results
Telegram has rate limits → the script has 5-second delay by default
If you have many products, run it in parts or increase sleep time
Images larger than ~20MB may fail (Telegram limit)
Keep your API keys and bot token secret – never commit them to Git!

# Contributing
Feel free to open issues or pull requests:

Add support for product variations
Add scheduling / cron friendly mode
Better error logging
English caption option

# License
MIT License – feel free to use, modify and share.
Made with ❤️ for Persian WooCommerce shop owners
