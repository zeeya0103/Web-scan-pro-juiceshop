from reportlab.pdfgen import canvas
import os

def generate_document(findings):
    os.makedirs("reports", exist_ok=True)
    path = os.path.join("reports", "WebScanPro_Report.pdf")
    c = canvas.Canvas(path)
    c.drawString(100, 800, "WebScanPro - Juice Shop Vulnerability Report")

    y = 760
    for f in findings:
        c.drawString(50, y, "- " + f)
        y -= 20
    c.save()
    print("[+] PDF Report Generated at:", path)
