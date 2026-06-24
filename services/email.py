import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, BASE_URL

def send_approval_email(to_email, post_id, content, image_url):

    approve_link = f"{BASE_URL}/approve/{post_id}"
    decline_link = f"{BASE_URL}/decline/{post_id}"

    html = f"""
    <h2>LinkedIn Post Approval</h2>

    <img src="{image_url}" width="400"/>

    <p>{content}</p>

    <a href="{approve_link}">✅ Approve</a>
    <br><br>
    <a href="{decline_link}">❌ Decline</a>
    """

    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = to_email
    msg['Subject'] = "LinkedIn Post Approval Request"

    msg.attach(MIMEText(html, 'html'))

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    server.send_message(msg)
    server.quit()