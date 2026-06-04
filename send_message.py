import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


from_email = str("andrej.e.shepel@gmail.com")
password = str("Andrei1234$")

def send_email(subject: str, body: str, to_email: str, from_email: str, password):
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()
    server.login(from_email, password)

    server.sendmail(from_email, to_email, msg.as_string())
    server.quit
    print("Письмо отправленно!")




# try:
#         server = smtplib.SMTP(smtp_server, smtp_port)
#         server.starttls()
#         server.login(from_email, password)

#         server.sendmail(from_email, to_email, msg.as_string())
#         server.quit
#         print("Письмо отправленно!")
#     except Exception as error:
#         print(f'Ошибка при отправке: {error}')