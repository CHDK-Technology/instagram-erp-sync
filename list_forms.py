"""
list_forms.py
One-off utility: dumps every Meta Page's Lead Ad forms (id + name + status)
so you can build FORM_ID_TO_PRODUCT in lead_mapper.py.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
GRAPH = "v25.0"

def main():
    if not ACCESS_TOKEN:
        raise EnvironmentError("Missing ACCESS_TOKEN")

    resp = requests.get(
        f"https://graph.facebook.com/{GRAPH}/me/accounts",
        params={"access_token": ACCESS_TOKEN, "fields": "name,id,access_token", "limit": 100},
        timeout=30,
    )
    raw = resp.json()
    print("RAW /me/accounts RESPONSE:", raw)
    pages = raw.get("data", [])

    print(f"Found {len(pages)} page(s).")
    for p in pages:
        ptoken = p.get("access_token")
        if not ptoken:
            continue
        forms = requests.get(
            f"https://graph.facebook.com/{GRAPH}/{p['id']}/leadgen_forms",
            params={"access_token": ptoken, "fields": "id,name,status", "limit": 100},
            timeout=30,
        ).json().get("data", [])
        print(f"\nPage: {p['name']} ({p['id']})")
        for f in forms:
            print(f"  form_id={f['id']}  name={f['name']}  status={f.get('status')}")

if __name__ == "__main__":
    main()