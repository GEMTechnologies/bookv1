"""
Auto-Notifier - Send completed sections via email or cloud storage
"""
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import shutil
from pathlib import Path

class AutoNotifier:
    def __init__(self, config: dict = None):
        """
        Initialize auto-notifier.
        
        Config options:
        - email_enabled: bool
        - email_to: str (recipient email)
        - email_from: str (sender email)
        - email_password: str (app password)
        - email_smtp: str (SMTP server, default: smtp.gmail.com)
        - email_port: int (default: 587)
        - backup_enabled: bool
        - backup_path: str (path to backup directory)
        """
        self.config = config or {}
        self.email_enabled = self.config.get('email_enabled', False)
        self.backup_enabled = self.config.get('backup_enabled', False)
    
    def notify_section_complete(self, section_file: str, section_num: str, section_title: str):
        """
        Send notification when a section is completed.
        
        Args:
            section_file: Path to the completed section file
            section_num: Section number
            section_title: Section title
        """
        print(f"\n📧 Auto-notification for Section {section_num}...")
        
        success = []
        
        # --- Ensure all formats are exported before notification ---
        docx_file = section_file.replace('.md', '.docx')
        html_file = section_file.replace('.md', '.html')
        pdf_file = section_file.replace('.md', '.pdf')

        # DOCX export
        if not os.path.exists(docx_file):
            try:
                from src.docx_generator import auto_convert_to_docx
                auto_convert_to_docx(section_file)
            except Exception as e:
                print(f"   ❌ DOCX export failed: {e}")
                return ["export-failed"]

        # PDF/HTML export (professional)
        if not os.path.exists(pdf_file) or not os.path.exists(html_file):
            try:
                from src.export_manager import export_to_professional_pdf
                section_dir = os.path.dirname(section_file)
                pdf_path = export_to_professional_pdf(
                    output_dir=section_dir,
                    title=section_title,
                    author="ABRAHAM KUOL NYUON & ROBERT MAYOM DENG",
                    subtitle=f"Section {section_num}",
                    use_images=True,
                    use_diagrams=True
                )
                if pdf_path and os.path.exists(pdf_path):
                    pdf_file = pdf_path
                    html_check = pdf_path.replace('.pdf', '.html')
                    if os.path.exists(html_check):
                        html_file = html_check
                else:
                    print(f"   ❌ PDF/HTML export failed: No output file.")
                    return ["export-failed"]
            except Exception as e:
                print(f"   ❌ PDF/HTML export failed: {e}")
                return ["export-failed"]

        # Final check: all files must exist
        if not (os.path.exists(section_file) and os.path.exists(docx_file) and os.path.exists(html_file) and os.path.exists(pdf_file)):
            print(f"   ❌ Not all export formats exist. Aborting notification.")
            return ["export-failed"]

        # Email notification
        if self.email_enabled:
            if self._send_email(section_file, section_num, section_title):
                success.append("email")
                print(f"   ✅ Email sent to {self.config.get('email_to')}")
            else:
                print(f"   ❌ Email failed")

        # Backup to cloud/external drive
        if self.backup_enabled:
            if self._backup_file(section_file, section_num):
                success.append("backup")
                print(f"   ✅ Backed up to {self.config.get('backup_path')}")
            else:
                print(f"   ❌ Backup failed")

        if not success:
            print(f"   ⚠️  No notifications configured")

        return success
    
    def _send_email(self, section_file: str, section_num: str, section_title: str) -> bool:
        """Send email with section attached (MD, DOCX, HTML, PDF)."""
        try:
            # Get file size
            file_size = os.path.getsize(section_file) / 1024  # KB
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.config.get('email_from')
            msg['To'] = self.config.get('email_to')
            msg['Subject'] = f"✅ Section {section_num} Complete: {section_title}"
            
            # Email body
            with open(section_file, 'r', encoding='utf-8') as f:
                word_count = len(f.read().split())
            
            # Check for all file formats
            docx_file = section_file.replace('.md', '.docx')
            html_file = section_file.replace('.md', '.html')
            pdf_file = section_file.replace('.md', '.pdf')
            
            has_docx = os.path.exists(docx_file)
            has_html = False
            has_pdf = False
            
            # Generate PDF with all features if not exists
            if not os.path.exists(pdf_file):
                try:
                    print(f"   📚 Generating professional PDF...")
                    from src.export_manager import export_to_professional_pdf
                    
                    # Get section directory
                    section_dir = os.path.dirname(section_file)
                    
                    # Generate PDF with all features
                    pdf_path = export_to_professional_pdf(
                        output_dir=section_dir,
                        title=section_title,
                        author="ABRAHAM KUOL NYUON & ROBERT MAYOM DENG",
                        subtitle=f"Section {section_num}",
                        use_images=True,
                        use_diagrams=True
                    )
                    
                    if pdf_path and os.path.exists(pdf_path):
                        pdf_file = pdf_path
                        has_pdf = True
                        # HTML is generated as intermediate
                        html_check = pdf_path.replace('.pdf', '.html')
                        if os.path.exists(html_check):
                            html_file = html_check
                            has_html = True
                        print(f"   ✅ PDF generated: {os.path.basename(pdf_file)}")
                except Exception as e:
                    print(f"   ⚠️ PDF generation failed: {e}")
            else:
                has_pdf = os.path.exists(pdf_file)
                has_html = os.path.exists(html_file)
            
            body = f"""
Section {section_num} has been completed!

Title: {section_title}
Word Count: ~{word_count:,} words
File Size: {file_size:.1f} KB

Attached files:
- Markdown (.md) - for editing ✅
- Word Document (.docx) - professionally formatted{' ✅' if has_docx else ' ❌'}
- HTML (.html) - web preview{' ✅' if has_html else ' ❌'}
- PDF (.pdf) - final publication{' ✅' if has_pdf else ' ❌'}

The completed section is attached to this email.

---
Auto-generated by Textbook Generator
"""
            msg.attach(MIMEText(body, 'plain'))
            
            # Attach all available files
            attachments = [
                (section_file, 'application/octet-stream', 'MD'),
            ]
            
            if has_docx:
                attachments.append((docx_file, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'DOCX'))
            
            if has_html:
                attachments.append((html_file, 'text/html', 'HTML'))
            
            if has_pdf:
                attachments.append((pdf_file, 'application/pdf', 'PDF'))
            
            for file_path, mime_type, file_type in attachments:
                if os.path.exists(file_path):
                    with open(file_path, 'rb') as f:
                        part = MIMEBase(*mime_type.split('/'))
                        part.set_payload(f.read())
                    
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename= {os.path.basename(file_path)}'
                    )
                    msg.attach(part)
                    print(f"   📎 Attached {file_type}: {os.path.basename(file_path)}")
            
            # Send email
            smtp_server = self.config.get('email_smtp', 'smtp.gmail.com')
            smtp_port = self.config.get('email_port', 587)
            
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(
                self.config.get('email_from'),
                self.config.get('email_password')
            )
            server.send_message(msg)
            server.quit()
            
            return True
        
        except Exception as e:
            print(f"   ❌ Email error: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _backup_file(self, section_file: str, section_num: str) -> bool:
        """Backup file to specified location."""
        try:
            backup_path = self.config.get('backup_path')
            if not backup_path:
                return False
            
            # Create backup directory if it doesn't exist
            os.makedirs(backup_path, exist_ok=True)
            
            # Copy file
            dest_file = os.path.join(backup_path, os.path.basename(section_file))
            shutil.copy2(section_file, dest_file)
            
            return True
        
        except Exception as e:
            print(f"   Backup error: {e}")
            return False

def setup_notifications():
    """Interactive setup for notifications."""
    print("\n" + "="*70)
    print("📧 AUTO-NOTIFICATION SETUP")
    print("="*70)
    
    config = {}
    
    # Email setup
    print("\n1. Email Notifications")
    email_choice = input("   Enable email notifications? (y/n): ").strip().lower()
    
    if email_choice == 'y':
        config['email_enabled'] = True
        config['email_to'] = input("   Your email address: ").strip()
        config['email_from'] = input("   Sender email (Gmail recommended): ").strip()
        
        print("\n   ⚠️  For Gmail, use an App Password (not your regular password)")
        print("   Generate one at: https://myaccount.google.com/apppasswords")
        config['email_password'] = input("   App password: ").strip()
        
        # Optional: custom SMTP
        custom_smtp = input("   Use custom SMTP server? (y/n, default: Gmail): ").strip().lower()
        if custom_smtp == 'y':
            config['email_smtp'] = input("   SMTP server: ").strip()
            config['email_port'] = int(input("   SMTP port: ").strip())
    else:
        config['email_enabled'] = False
    
    # Backup setup
    print("\n2. Automatic Backup")
    backup_choice = input("   Enable automatic backup? (y/n): ").strip().lower()
    
    if backup_choice == 'y':
        config['backup_enabled'] = True
        print("\n   Examples:")
        print("   - External drive: /media/username/USB_DRIVE/textbooks")
        print("   - Cloud sync folder: ~/Dropbox/textbooks")
        print("   - Network drive: /mnt/nas/textbooks")
        
        config['backup_path'] = input("   Backup path: ").strip()
        
        # Expand ~ to home directory
        config['backup_path'] = os.path.expanduser(config['backup_path'])
    else:
        config['backup_enabled'] = False
    
    # Save config
    import json
    config_file = 'notification_config.json'
    with open(config_file, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"\n✅ Configuration saved to {config_file}")
    print("\nYou can edit this file later to change settings.")
    
    return config

def load_notification_config():
    """Load notification config from file."""
    import json
    config_file = 'notification_config.json'
    
    if os.path.exists(config_file):
        with open(config_file, 'r') as f:
            return json.load(f)
    
    return {}

if __name__ == "__main__":
    setup_notifications()
