import smtplib
from email.mime.text import MIMEText
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, ALERT_EMAIL

def send_email(message):

    msg = MIMEText(message)
    msg["Subject"] = "SentinelFIM Alert"
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = ALERT_EMAIL

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        server.sendmail(EMAIL_ADDRESS, ALERT_EMAIL, msg.as_string())
        server.quit()

    except Exception:
        pass