
from src.auto_notifier import AutoNotifier, load_notification_config
import os

print("🚀 Testing Email Notification System...")

# Create a dummy file to send
dummy_file = "output/email_test_attachment.txt"
with open(dummy_file, "w") as f:
    f.write("This is a test attachment from the book generator verification system.")

config = load_notification_config()
if config and config.get('email_enabled'):
    print(f"📧 Sending test email to {config.get('email_to')}...")
    notifier = AutoNotifier(config)
    success = notifier.notify_section_complete(dummy_file, "System Test", "Verification Run")
    if success:
        print("✅ SUCCESS: Email sent successfully!")
    else:
        print("❌ FAILURE: Email failed to send.")
else:
    print("⚠️ Email configuration disabled or missing.")
