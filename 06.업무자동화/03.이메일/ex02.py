import smtplib
from account import*
from email.message import EmailMessage

with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, APP_PASSWORD)

    msg = EmailMessage()
    msg['Subject']='이거 안보면 체함.'
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = 'sjuh0828@gmail.com'
    msg.set_content('앞으로 서주희가 해야할일 1. 케이스커플 2. 버건디 네일 3. 립 쇼핑 4. 호주여행 이것들을 안지킬 시 체함 주의')
    smtp.send_message(msg)

