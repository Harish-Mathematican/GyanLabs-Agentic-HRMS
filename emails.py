"""
Gyan Labs - Enterprise Email Dispatcher & Notification Engine
============================================================
Supports TLS-encrypted SMTP delivery with responsive HTML templates,
attachment handling, and automated Mock fallback for local development.
"""

import smtplib
import ssl
from email.message import EmailMessage
from typing import List, Optional, Union
import mimetypes
import os
from dotenv import load_dotenv

load_dotenv()


class EmailSender:
    def __init__(
        self,
        smtp_server: str = "smtp.gmail.com",
        port: int = 587,
        username: Optional[str] = None,
        password: Optional[str] = None,
        use_tls: bool = True,
        mock_mode: bool = False
    ):
        self.smtp_server = smtp_server
        self.port = port
        self.username = username or os.getenv("GYAN_EMAIL") or os.getenv("CB_EMAIL")
        self.password = password or os.getenv("GYAN_EMAIL_PWD") or os.getenv("CB_EMAIL_PWD")
        self.use_tls = use_tls
        # If no credentials provided, automatically operate in Mock Mode to enable seamless testing
        self.mock_mode = mock_mode or not (self.username and self.password and "<your" not in self.username)

    def generate_branded_html(self, title: str, headline: str, message_body: str, action_url: Optional[str] = None, action_text: Optional[str] = None) -> str:
        """
        Creates a clean, responsive HTML email template styled with Gyan Labs branding.
        """
        button_html = ""
        if action_url and action_text:
            button_html = f"""
            <div style="text-align: center; margin: 25px 0;">
                <a href="{action_url}" style="background-color: #2563eb; color: #ffffff; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold; display: inline-block;">{action_text}</a>
            </div>
            """

        html_template = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
</head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f4f6f9; margin: 0; padding: 20px; color: #1e293b;">
    <table align="center" width="100%" max-width="600px" style="max-width: 600px; background-color: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); border: 1px solid #e2e8f0; margin: auto;">
        <tr>
            <td style="background-color: #0f172a; padding: 24px 30px; text-align: left;">
                <h1 style="color: #ffffff; margin: 0; font-size: 20px; font-weight: 700; letter-spacing: 0.5px;">GYAN LABS <span style="color: #38bdf8; font-size: 14px; font-weight: 400;">| AI Systems & HR-Assist</span></h1>
            </td>
        </tr>
        <tr>
            <td style="padding: 30px;">
                <h2 style="color: #0f172a; margin-top: 0; font-size: 18px;">{headline}</h2>
                <div style="font-size: 14px; line-height: 1.6; color: #334155;">
                    {message_body}
                </div>
                {button_html}
                <hr style="border: 0; border-top: 1px solid #e2e8f0; margin: 30px 0 20px 0;">
                <p style="font-size: 12px; color: #64748b; margin: 0;">
                    This is an automated notification from <strong>Gyan Labs Agentic HRMS</strong>.<br>
                    HashGyan Technologies Private Limited &bull; AI Innovation Hub
                </p>
            </td>
        </tr>
    </table>
</body>
</html>"""
        return html_template

    def send_email(
        self,
        subject: str,
        body: str,
        to_emails: Union[List[str], str],
        from_email: Optional[str] = None,
        html: bool = False,
        attachments: Optional[List[str]] = None,
    ) -> str:
        """
        Dispatches an email. Operates in Mock mode if SMTP credentials are not configured.
        """
        recipients = [to_emails] if isinstance(to_emails, str) else to_emails
        sender = from_email or self.username or "notifications@gyanlabs.ai"

        if self.mock_mode:
            print("\n[MOCK EMAIL DISPATCHER] (No live SMTP configured - logging output)")
            print(f"  To: {', '.join(recipients)}")
            print(f"  From: {sender}")
            print(f"  Subject: {subject}")
            print(f"  HTML Format: {html}")
            print(f"  Body Snippet: {body[:150]}...")
            if attachments:
                print(f"  Attachments: {attachments}")
            print("[MOCK EMAIL DISPATCHER] -> Simulated delivery successful.\n")
            return f"Email simulated successfully to {', '.join(recipients)} (Mock Mode)."

        # Live SMTP delivery
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = sender
        msg["To"] = ", ".join(recipients)
        msg.set_content(body, subtype="html" if html else "plain")

        if attachments:
            for file_path in attachments:
                if not os.path.isfile(file_path):
                    raise FileNotFoundError(f"Attachment file not found: {file_path}")

                mime_type, _ = mimetypes.guess_type(file_path)
                mime_type = mime_type or "application/octet-stream"
                maintype, subtype = mime_type.split("/", 1)

                with open(file_path, "rb") as f:
                    file_data = f.read()
                    filename = os.path.basename(file_path)
                    msg.add_attachment(file_data, maintype=maintype, subtype=subtype, filename=filename)

        context = ssl.create_default_context()

        if self.use_tls:
            with smtplib.SMTP(self.smtp_server, self.port) as server:
                server.starttls(context=context)
                server.login(self.username, self.password)
                server.send_message(msg)
        else:
            with smtplib.SMTP_SSL(self.smtp_server, self.port, context=context) as server:
                server.login(self.username, self.password)
                server.send_message(msg)

        return f"Email dispatched successfully to {', '.join(recipients)}."


if __name__ == "__main__":
    emailer = EmailSender()
    emailer.send_email(
        subject="Welcome to Gyan Labs",
        body=emailer.generate_branded_html(
            title="Welcome to Gyan Labs",
            headline="Welcome to the Team!",
            message_body="<p>We are thrilled to have you join Gyan Labs.</p>"
        ),
        to_emails=["newhire@gyanlabs.ai"],
        html=True
    )
