from reportlab.pdfgen import canvas
import os

def create_pdf(path):
    c = canvas.Canvas(path)
    c.drawString(100, 750, "This is a sample corporate policy document.")
    c.drawString(100, 730, "Topic: Remote Work Policy")
    c.drawString(100, 710, "1. Employees are allowed to work remotely 2 days a week.")
    c.drawString(100, 690, "2. Core hours are 10 AM to 3 PM.")
    c.drawString(100, 670, "3. All meetings must be attended via video call.")
    c.save()

if __name__ == "__main__":
    if not os.path.exists("data"):
        os.makedirs("data")
    create_pdf("data/sample_policy.pdf")
    print("Created data/sample_policy.pdf")
