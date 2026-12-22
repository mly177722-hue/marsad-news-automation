
import json
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

with open("news_sources.json", encoding="utf-8") as f:
    sources = json.load(f)["sources"]

headers = {"User-Agent": "MarsadNewsBot/1.0"}

for source in sources:
    print(f"\n--- {source['name']} ---")

    try:
        request = urllib.request.Request(
            source["url"], headers=headers
        )

        with urllib.request.urlopen(request, timeout=20) as response:
            xml_data = response.read()

        root = ET.fromstring(xml_data)
        items = root.findall(".//item")

        if not items:
            items = root.findall(".//{*}entry")

        for item in items[:5]:
            title = item.findtext("title") or ""
            link = item.findtext("link") or ""

            if not link:
                link_element = item.find("{*}link")
                if link_element is not None:
                    link = link_element.attrib.get("href", "")

            print("العنوان:", title.strip())
            print("الرابط:", link)

    except Exception as error:
        print("تعذر جلب الأخبار:", str(error))

print("\nاكتمل الفحص:", datetime.now(timezone.utc).isoformat())
