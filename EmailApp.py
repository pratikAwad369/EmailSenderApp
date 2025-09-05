import tkinter as tk
from tkinter import filedialog, messagebox
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import re

# -------------------- Stylish Email Sender --------------------
class EmailSender:
    def __init__(self, root):
        self.root = root
        self.root.title("Stylish Email Sender ✉️ - Task 5")
        self.root.geometry("600x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#E3F2FD")  # Light Blue background

        self.attachment_path = None

        self.setup_ui()

    def setup_ui(self):
        """Build the GUI with colors and styles"""

        # Header
        header = tk.Label(self.root, text="📧 Email Sender", font=("Arial", 20, "bold"), bg="#1565C0", fg="white", pady=10)
        header.pack(fill="x")

        # Sender Email
        tk.Label(self.root, text="Sender Email:", font=("Arial", 12, "bold"), bg="#E3F2FD", fg="#0D47A1").pack(anchor="w", padx=20, pady=5)
        self.sender_entry = tk.Entry(self.root, font=("Arial", 12), width=45, bd=2, relief="groove")
        self.sender_entry.pack(padx=20, pady=5)

        # Password
        tk.Label(self.root, text="Password:", font=("Arial", 12, "bold"), bg="#E3F2FD", fg="#0D47A1").pack(anchor="w", padx=20, pady=5)
        self.password_entry = tk.Entry(self.root, font=("Arial", 12), show="*", width=45, bd=2, relief="groove")
        self.password_entry.pack(padx=20, pady=5)

        # Recipients
        tk.Label(self.root, text="Recipient(s) Email:", font=("Arial", 12, "bold"), bg="#E3F2FD", fg="#0D47A1").pack(anchor="w", padx=20, pady=5)
        self.recipient_entry = tk.Entry(self.root, font=("Arial", 12), width=45, bd=2, relief="groove")
        self.recipient_entry.pack(padx=20, pady=5)

        # Subject
        tk.Label(self.root, text="Subject:", font=("Arial", 12, "bold"), bg="#E3F2FD", fg="#0D47A1").pack(anchor="w", padx=20, pady=5)
        self.subject_entry = tk.Entry(self.root, font=("Arial", 12), width=45, bd=2, relief="groove")
        self.subject_entry.pack(padx=20, pady=5)

        # Message
        tk.Label(self.root, text="Message:", font=("Arial", 12, "bold"), bg="#E3F2FD", fg="#0D47A1").pack(anchor="w", padx=20, pady=5)
        self.message_text = tk.Text(self.root, font=("Arial", 12), height=6, width=45, bd=2, relief="groove", bg="#FFFFFF")
        self.message_text.pack(padx=20, pady=5)

        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#E3F2FD")
        btn_frame.pack(pady=15)

        # Attach button
        self.attach_btn = tk.Button(btn_frame, text="📎 Attach File", font=("Arial", 12, "bold"), bg="#FFB74D", fg="black", width=15, relief="raised", command=self.attach_file)
        self.attach_btn.grid(row=0, column=0, padx=10)

        # Send button
        send_btn = tk.Button(btn_frame, text="🚀 Send Email", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", width=15, relief="raised", command=self.send_email)
        send_btn.grid(row=0, column=1, padx=10)

    def validate_email(self, email):
        """Simple regex validation for email"""
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern, email)

    def attach_file(self):
        """Choose a file to attach"""
        file_path = filedialog.askopenfilename()
        if file_path:
            self.attachment_path = file_path
            messagebox.showinfo("Attachment Added", f"Attached: {os.path.basename(file_path)}")

    def send_email(self):
        """Send email using SMTP"""
        sender = self.sender_entry.get().strip()
        password = self.password_entry.get().strip()
        recipients = [r.strip() for r in self.recipient_entry.get().split(",") if r.strip()]
        subject = self.subject_entry.get().strip()
        body = self.message_text.get("1.0", tk.END).strip()

        # Validation
        if not sender or not password or not recipients or not subject or not body:
            messagebox.showwarning("Input Error", "All fields are required!")
            return
        if not self.validate_email(sender):
            messagebox.showerror("Invalid Email", "Sender email is invalid")
            return
        for r in recipients:
            if not self.validate_email(r):
                messagebox.showerror("Invalid Email", f"Invalid recipient email: {r}")
                return

        try:
            # Setup the MIME
            msg = MIMEMultipart()
            msg['From'] = sender
            msg['To'] = ", ".join(recipients)
            msg['Subject'] = subject

            # Attach the body
            msg.attach(MIMEText(body, 'plain'))

            # Attach file if exists
            if self.attachment_path:
                with open(self.attachment_path, "rb") as attachment:
                    mime_base = MIMEBase('application', 'octet-stream')
                    mime_base.set_payload(attachment.read())
                    encoders.encode_base64(mime_base)
                    mime_base.add_header('Content-Disposition', f'attachment; filename={os.path.basename(self.attachment_path)}')
                    msg.attach(mime_base)

            # Connect to SMTP server (Gmail example)
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, recipients, msg.as_string())
            server.quit()

            messagebox.showinfo("✅ Success", "Email sent successfully!")
        except smtplib.SMTPAuthenticationError:
            messagebox.showerror("Login Failed", "Authentication error. Check email/password.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send email: {e}")

# -------------------- Run App --------------------
def main():
    root = tk.Tk()
    app = EmailSender(root)
    root.mainloop()

if __name__ == "__main__":
    main()
