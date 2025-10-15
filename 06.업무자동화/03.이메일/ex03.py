import smtplib
from account import*
from email.message import EmailMessage

msg = EmailMessage()
msg['Subject']='이건 내 선물이다!!'
msg['From'] = EMAIL_ADDRESS
msg['To'] = 'sjuh0828@gmail.com'
msg.set_content('파일을 첨부합니다.')

with open('file.png','rb')as file:
    msg.add_attachment(file.read(), maintype='image', subtype='png',
                       filename=file.name)
# 구글 -MINE Type
with open('sample.xlsx','rb')as file:
    msg.add_attachment(file.read(), maintype='application', subtype='octet-stream',
                       filename=file.name)

with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, APP_PASSWORD)
    smtp.send_message(msg)
