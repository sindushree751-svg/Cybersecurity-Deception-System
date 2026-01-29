#!/usr/bin/env python3
import json
import time
import requests
import os

BOT_TOKEN = os.getenv("COWRIE_BOT_TOKEN", "YOUR_BOT_TOKEN")
CHAT_ID = os.getenv("COWRIE_CHAT_ID", "YOUR_CHAT_ID")
LOG_FILE = os.getenv("COWRIE_LOGFILE", "/home/vboxuser/cowrie/var/log/cowrie.json")

SEND_ALL = False
important_events = {
    "cowrie.login.success",
    "cowrie.command.input",
    "cowrie.session.file_download",
    "cowrie.login.failed"
}

def send_telegram_message(ip, eventid, data_dict):
    raw_json = json.dumps(data_dict, ensure_ascii=False)
    msg = (
        "🚨 <b>Cowrie Alert</b> 🚨\n"
        f"IP: <a href=\"http://{ip}\">{ip}</a>\n"
        f"Event: <code>{eventid}</code>\n"
        f"Log: <pre>{raw_json}</pre>"
    )
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": msg,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }
    try:
        r = requests.post(url, data=payload, timeout=10)
        if r.status_code != 200:
            print("Telegram API error:", r.status_code, r.text)
    except Exception as e:
        print("Error sending Telegram message:", e)

def follow(fd):
    fd.seek(0, 2)
    while True:
        line = fd.readline()
        if not line:
            time.sleep(0.5)
            continue
        yield line

def main():
    if BOT_TOKEN == "YOUR_BOT_TOKEN" or CHAT_ID == "YOUR_CHAT_ID":
        print("ERROR: Please set BOT_TOKEN and CHAT_ID (or use env variables). Exiting.")
        return
    try:
        with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as f:
            for line in follow(f):
                try:
                    ev = json.loads(line)
                except Exception:
                    continue
                ip = ev.get("src_ip", "unknown")
                eventid = ev.get("eventid", "unknown")
                if SEND_ALL or (eventid in important_events):
                    send_telegram_message(ip, eventid, ev)
    except FileNotFoundError:
        print(f"Log file not found: {LOG_FILE}")

if __name__ == "__main__":
    main()
