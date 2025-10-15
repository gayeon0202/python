import smtplib
from account import*

with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, APP_PASSWORD)

    subject ='test email'
    body='JUHUO SEO BABOO'
    msg = f'Subject:{subject}\n{body}'
    smtp.sendmail(EMAIL_ADDRESS, 'sjuh0828@gmail.com', msg)
