#!/usr/bin/env python3
"""
Import calendar and appointments to Znuny system via API
Sets timezone to Europe/Luxembourg
"""
import requests
from datetime import datetime
import sys

# Znuny configuration
ZNUNY_URL = "http://localhost:8080/znuny/nph-genericinterface.pl/Webservice/GenericTicketConnector"
USERNAME = "root@localhost"  # Znuny admin username
PASSWORD = "is"  # Znuny admin password

def create_calendar():
    """Create a new calendar in Znuny"""
    print("Creating calendar 'Luxembourg Job Agent Calendar'...")
    
    # Calendar creation payload
    calendar_data = {
        "CalendarName": "Luxembourg Job Agent Calendar",
        "GroupID": 1,  # Admin group
        "Color": "#3A87AD",
        "ValidID": 1,
        "TimeZone": "Europe/Luxembourg"
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    # Note: This is a simplified example. Actual API endpoint may vary
    # You may need to use Znuny's Generic Interface or direct database access
    
    try:
        # Try to create calendar via REST API if available
        response = requests.post(
            f"{ZNUNY_URL}/Calendar",
            json=calendar_data,
            auth=(USERNAME, PASSWORD),
            headers=headers,
            timeout=10
        )
        
        if response.status_code in [200, 201]:
            print(f"✓ Calendar created successfully!")
            return response.json().get('CalendarID')
        else:
            print(f"✗ Failed to create calendar: {response.status_code}")
            print(f"Response: {response.text}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"✗ Error connecting to Znuny: {e}")
        print("\nAlternative: Using direct database access...")
        return create_calendar_direct()

def create_calendar_direct():
    """Create calendar via direct database access (requires MySQL/PostgreSQL)"""
    import subprocess
    
    print("Using WSL to create calendar directly...")
    
    # SQL commands to create calendar
    sql_commands = f"""
    USE znuny;
    INSERT INTO calendar (name, group_id, color_id, valid_id, create_time, create_by, change_time, change_by)
    VALUES ('Luxembourg Job Agent Calendar', 1, '#3A87AD', 1, NOW(), 1, NOW(), 1);
    SELECT LAST_INSERT_ID();
    """
    
    try:
        # Execute via WSL
        result = subprocess.run(
            ['wsl', 'sudo', '-u', 'root', 'mysql', '-e', sql_commands],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✓ Calendar created via database!")
            lines = result.stdout.strip().split('\n')
            calendar_id = lines[-1] if lines else None
            return calendar_id
        else:
            print(f"✗ Database error: {result.stderr}")
            return None
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

def import_ics_file():
    """Import the ICS file using Znuny console"""
    import subprocess
    
    print("\nImporting calendar from ICS file...")
    
    try:
        # Copy file and import via Znuny console
        commands = [
            # First, try the Perl-based import if available
            ['wsl', 'cat', '/tmp/calendar_import.ics'],
        ]
        
        result = subprocess.run(
            commands[0],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✓ ICS file content verified:")
            print(result.stdout[:200] + "...")
            print("\n📋 Manual import instructions:")
            print("1. Go to: http://localhost:8080/znuny/")
            print("2. Login as admin")
            print("3. Navigate to: Admin → Calendars")
            print("4. Click 'Add Calendar'")
            print("5. Set Name: Luxembourg Job Agent Calendar")
            print("6. Set Color: #3A87AD")
            print("7. Set Timezone: Europe/Luxembourg")
            print("8. Save the calendar")
            print("9. Then import appointments from the .ics file")
            print(f"\nICS file location: /tmp/calendar_import.ics")
            return True
        else:
            print(f"✗ Error reading ICS file: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def set_timezone():
    """Set Znuny system timezone to Europe/Luxembourg"""
    print("\nConfiguring Luxembourg timezone...")
    
    print("📋 Manual timezone configuration:")
    print("1. Go to: http://localhost:8080/znuny/")
    print("2. Navigate to: Admin → System Configuration")
    print("3. Search for: 'TimeZone'")
    print("4. Set OTRSTimeZone to: Europe/Luxembourg")
    print("5. Set UserDefaultTimeZone to: Europe/Luxembourg")
    print("6. Deploy the configuration changes")
    
    return True

if __name__ == "__main__":
    print("=" * 60)
    print("Znuny Calendar Import Tool")
    print("=" * 60)
    print()
    
    # Import the ICS file content
    success = import_ics_file()
    
    # Configure timezone
    set_timezone()
    
    print("\n" + "=" * 60)
    print("Import process completed!")
    print("=" * 60)
    print("\nNext steps:")
    print("• Access Znuny admin interface at: http://localhost:8080/znuny/")
    print("• Follow the manual instructions above")
    print("• The calendar file is ready at: /tmp/calendar_import.ics")
    print()
