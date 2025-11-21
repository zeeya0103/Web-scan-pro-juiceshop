from crawler import run_crawler
from auth_test import AuthTester
from sql_test import SQLInjectionTester
from xss_test import XSSTester
from idor_test import IDORTester
from generate_docs import generate_document

def main():
    base = "http://juice-shop:3000"

    print("[+] WebScanPro for Juice Shop Started...\n")

    # Auth
    auth = AuthTester(base)
    auth.brute_force()
    auth.session_test()

    # Crawler
    links = run_crawler()
    print("[*] Pages Found:", len(links))

    # SQL Injection
    sql = SQLInjectionTester(base)
    sql.test_sql()

    # XSS
    xss = XSSTester(base)
    xss.test_xss()

    # IDOR
    idor = IDORTester(base)
    idor.test_idor()

    # Report
    findings = [
        "SQLi detected in search API (if any)",
        "XSS detected in product review API (if any)",
        "Authentication issues found (if any)",
        "IDOR vulnerability discovered (if any)"
    ]

    generate_document(findings)

if __name__ == "__main__":
    main()
