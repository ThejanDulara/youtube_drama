import smtplib
from email.mime.text import MIMEText

def send_report(host, port, user, password, to_email, subject, body):
    user = (user or "").strip().strip('"').strip("'")
    password = (password or "").strip().strip('"').strip("'").replace(" ", "")

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = to_email

    port = int(port)
    if port == 465:
        with smtplib.SMTP_SSL(host, port, timeout=30) as server:
            server.login(user, password)
            server.sendmail(user, [to_email], msg.as_string())
    else:
        with smtplib.SMTP(host, port, timeout=30) as server:
            server.starttls()
            server.login(user, password)
            server.sendmail(user, [to_email], msg.as_string())