"""
Email Service
Sends AI Job Hunter reports
"""

import smtplib
from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()


class EmailService:


    def __init__(self):

        self.sender = os.getenv(
            "EMAIL_ADDRESS"
        )

        self.password = os.getenv(
            "EMAIL_PASSWORD"
        )

        self.receiver = os.getenv(
            "RECEIVER_EMAIL"
        )


    def send_report(self, file_path):

        message = EmailMessage()

        message["Subject"] = (
            "AI Job Hunter - Daily Job Report"
        )

        message["From"] = self.sender

        message["To"] = self.receiver


        message.set_content(
            """
            Hi,

            Your latest AI Job Hunter report is attached.

            Happy job hunting!

            """
        )


        with open(
            file_path,
            "rb"
        ) as file:

            data = file.read()


        message.add_attachment(
            data,
            maintype="application",
            subtype="xlsx",
            filename=Path(file_path).name
        )


        server = smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465
        )


        server.login(
            self.sender,
            self.password
        )


        server.send_message(
            message
        )


        server.quit()


        print(
            "Email sent successfully"
        )