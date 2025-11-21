import requests

class IDORTester:
    def __init__(self, base_url):
        self.base = base_url.rstrip("/") + "/rest/user/"

    def test_idor(self):
        print("[*] Testing IDOR...")
        for uid in range(1, 20):
            try:
                r = requests.get(self.base + str(uid), timeout=5)
                if "email" in r.text:
                    print("[!] IDOR Data Leak for ID:", uid)
            except:
                pass
