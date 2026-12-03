import datetime
import json
import os
import re
import urllib.request

URL = "https://www.returnstackedetfs.com/rsst-return-stacked-us-stocks-managed-futures/"
LATEST_PATH = "data/latest.json"
HISTORY_PATH = "data/history.jsonl"


def fetch_page(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        },
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def parse_metrics(html: str) -> dict:
    # 提取页面中的 As of 日期、Net Assets、NAV、Closing Price 等公开文本字段
    as_of = re.search(r"As of\s+(\d{1,2}/\d{1,2}/\d{4})", html, re.I)
    net_assets = re.search(r"Net Assets[^$\d]*\$([\d.,]+\s*[mbMB]?)", html, re.I)
    nav = re.search(r"\bNAV\b[^$\d]*\$([\d.,]+)", html, re.I)
    close_px = re.search(r"Closing Price[^$\d]*\$([\d.,]+)", html, re.I)
    return {
        "as_of": as_of.group(1) if as_of else None,
        "net_assets": f"${net_assets.group(1)}" if net_assets else None,
        "nav": f"${nav.group(1)}" if nav else None,
        "closing_price": f"${close_px.group(1)}" if close_px else None,
    }


def main():
    os.makedirs("data", exist_ok=True)
    with open(LATEST_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    now_utc = datetime.datetime.now(datetime.timezone.utc)
    et_str = (now_utc - datetime.timedelta(hours=5)).strftime("%Y-%m-%d %H:%M ET")

    try:
        html = fetch_page(URL)
        metrics = parse_metrics(html)
        if metrics.get("as_of"):
            data["holdings_date"] = metrics["as_of"]
        if metrics.get("net_assets") and data.get("kpis"):
            data["kpis"][-1]["value"] = metrics["net_assets"]
            sub_parts = []
            if metrics.get("as_of"):
                sub_parts.append(f"As of {metrics['as_of']}")
            if metrics.get("nav"):
                sub_parts.append(f"NAV {metrics['nav']}")
            if metrics.get("closing_price"):
                sub_parts.append(f"收盘 {metrics['closing_price']}")
            if sub_parts:
                data["kpis"][-1]["sub"] = " · ".join(sub_parts)
        data["fetch_status"] = "ok"
    except Exception as e:
        data["fetch_status"] = f"fallback: {e}"

    data["updated_at_et"] = et_str

    with open(LATEST_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    with open(HISTORY_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")

    print("Updated latest.json:", data["updated_at_et"], data.get("fetch_status"))


if __name__ == "__main__":
    main()
