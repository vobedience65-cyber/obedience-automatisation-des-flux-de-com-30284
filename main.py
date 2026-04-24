import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_sales_sequence(leads, template):
    smtp_server = "smtp.gmail.com"
    port = 587
    sender_email = "your_email@gmail.com"
    password = "your_app_password"

    try:
        server = smtplib.SMTP(smtp_server, port)
        server.starttls()
        server.login(sender_email, password)

        for lead in leads:
            message = MIMEMultipart()
            body = template.format(name=lead['name'], company=lead['company'])
            message.attach(MIMEText(body, 'plain'))
            message['From'] = sender_email
            message['To'] = lead['email']
            message['Subject'] = f"Question for {lead['name']}"
            
            server.send_message(message)
            print(f"Successfully sent to {lead['email']}")
        
        server.quit()
    except Exception as e:
        print(f"Error: {e}")

leads_data = [
    {"name": "Alice", "company": "TechCorp", "email": "alice@example.com"},
    {"name": "Bob", "company": "SoftInc", "email": "bob@example.com"}
]
template_text = "Hi {name}, I noticed {company} is expanding. Do you have 10 mins next week?"

send_sales_sequence(leads_data, template_text)