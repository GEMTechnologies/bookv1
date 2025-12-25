import os
import sys
from src.auto_notifier import AutoNotifier, load_notification_config

def test_notification():
    # Use Section 1 as test
    section_file = "output/Section_1_Introduction_to_Political_and_Security_Context.md"
    section_num = "1"
    section_title = "Introduction to Political and Security Context"
    
    if not os.path.exists(section_file):
        print(f"❌ Test file not found: {section_file}")
        return

    config = load_notification_config()
    if not config:
        print("❌ No notification config found!")
        return
        
    print(f"Loaded config for: {config.get('email_to')}")
    notifier = AutoNotifier(config)
    results = notifier.notify_section_complete(section_file, section_num, section_title)
    print(f"\nFinal results: {results}")

if __name__ == "__main__":
    test_notification()
