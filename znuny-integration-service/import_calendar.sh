#!/bin/bash
# Import calendar to Znuny via command line
# Password: is

echo "Importing calendar to Znuny..."

# Set timezone in Znuny configuration
echo "is" | sudo -S -u znuny /opt/znuny-latest/bin/znuny.Console.pl Admin::Config::Update --setting-name TimeZone --value "Europe/Luxembourg"
echo "is" | sudo -S -u znuny /opt/znuny-latest/bin/znuny.Console.pl Admin::Config::Update --setting-name UserDefaultTimeZone --value "Europe/Luxembourg"

echo "✓ Timezone set to Europe/Luxembourg"

# Display manual import instructions
echo ""
echo "========================================"
echo "Calendar Import Instructions"
echo "========================================"
echo ""
echo "The ICS file is ready at: /tmp/calendar_import.ics"
echo ""
echo "To import via web interface:"
echo "1. Go to: http://localhost:8080/znuny/"
echo "2. Login with: root@localhost / is"
echo "3. Navigate to: Admin → Calendars"
echo "4. Click 'Add Calendar'"
echo "5. Name: Luxembourg Job Agent Calendar"
echo "6. Color: #3A87AD"
echo "7. Timezone: Europe/Luxembourg (already set as default)"
echo "8. Save and then import appointments from ICS file"
echo ""
echo "ICS file contains:"
echo "- Job Interview (Dec 10)"
echo "- Application Deadline (Dec 15)"
echo "- Weekly Job Search Review (recurring)"
echo ""
