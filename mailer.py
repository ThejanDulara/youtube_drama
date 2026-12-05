import smtplib
from email.mime.text import MIMEText

def send_report(host, port, user, password, to_email, subject, body):
    user = (user or "").strip().strip('"').strip("'")
    password = (password or "").strip().strip('"').strip("'").replace(" ", "")

    if isinstance(to_email, (list, tuple)):
        raw_recipients = to_email
    else:
        raw_recipients = (to_email or "").replace(";", ",").split(",")

    recipients = [
        addr.strip().strip('"').strip("'")
        for addr in raw_recipients
        if addr and addr.strip().strip('"').strip("'")
    ]
    if not recipients:
        raise ValueError("No valid recipient email addresses provided in REPORT_TO")

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = ", ".join(recipients)

    port = int(port)
    if port == 465:
        with smtplib.SMTP_SSL(host, port, timeout=30) as server:
            server.login(user, password)
            server.sendmail(user, recipients, msg.as_string())
    else:
        with smtplib.SMTP(host, port, timeout=30) as server:
            server.starttls()
            server.login(user, password)
            server.sendmail(user, recipients, msg.as_string())